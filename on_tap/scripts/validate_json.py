#!/usr/bin/env python3
"""Validate quiz and exam JSON files against the shared study-pack schema."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

VALID_COURSES = {"ce224", "nt538", "ce118", "ce124", "nt209"}
VALID_LEVELS = {"nhan_biet", "hieu_ap_dung", "van_dung"}
LETTER_REF_RE = re.compile(
    r"(?:đáp án|phương án|câu|lựa chọn|chọn)\s+[A-D]\b|\b[A-D]\s+(?:đúng|sai)\b",
    re.IGNORECASE,
)


def validate_question(q: dict, idx: int, seen_ids: set[str], json_dir: Path, errors: list[str], warnings: list[str]) -> None:
    prefix = f"Q[{idx}] ({q.get('id', 'missing_id')})"
    qid = q.get("id")
    if not isinstance(qid, str) or not qid.strip():
        errors.append(f"{prefix}: missing or empty 'id'")
    elif qid in seen_ids:
        errors.append(f"{prefix}: duplicate id '{qid}'")
    else:
        seen_ids.add(qid)

    level = q.get("level")
    if level not in VALID_LEVELS:
        errors.append(f"{prefix}: invalid level '{level}' (expected {sorted(VALID_LEVELS)})")

    for field in ("topic", "slide_ref", "question", "explanation"):
        val = q.get(field)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{prefix}: missing or empty '{field}'")

    options = q.get("options")
    if not isinstance(options, list) or len(options) != 4:
        errors.append(f"{prefix}: 'options' must be a list of 4 strings")
    else:
        for oi, opt in enumerate(options):
            if not isinstance(opt, str) or not opt.strip():
                errors.append(f"{prefix}: option[{oi}] is empty")

    ans = q.get("answer_index")
    if not isinstance(ans, int) or isinstance(ans, bool) or not (0 <= ans <= 3):
        errors.append(f"{prefix}: 'answer_index' must be int in 0..3")

    expl = q.get("explanation", "")
    if isinstance(expl, str) and LETTER_REF_RE.search(expl):
        warnings.append(f"{prefix}: explanation may reference option letter A/B/C/D: {expl[:100]}")

    img = q.get("image")
    if img is not None:
        if not isinstance(img, str) or not img.strip():
            errors.append(f"{prefix}: invalid 'image' value")
        else:
            img_path = (json_dir / img).resolve()
            if not img_path.exists():
                errors.append(f"{prefix}: image not found at {img_path}")

    wrong_expl = q.get("wrong_explanations")
    if wrong_expl is not None:
        if not isinstance(wrong_expl, dict):
            errors.append(f"{prefix}: 'wrong_explanations' must be a dict mapping wrong index '0'..'3' -> string")
        elif isinstance(ans, int) and 0 <= ans <= 3:
            expected_keys = {str(i) for i in range(4) if i != ans}
            actual_keys = {str(k) for k in wrong_expl.keys()}
            if actual_keys != expected_keys:
                errors.append(
                    f"{prefix}: 'wrong_explanations' keys {sorted(actual_keys)} != expected {sorted(expected_keys)}"
                )
            for k, v in wrong_expl.items():
                if not isinstance(v, str) or not v.strip():
                    errors.append(f"{prefix}: 'wrong_explanations[{k}]' must be a non-empty string")
                elif LETTER_REF_RE.search(v):
                    warnings.append(
                        f"{prefix}: wrong_explanations[{k}] may reference option letter A/B/C/D: {v[:80]}"
                    )


def validate_essay(e: dict, idx: int, seen_ids: set[str], json_dir: Path, errors: list[str]) -> float:
    prefix = f"Essay[{idx}] ({e.get('id', 'missing_id')})"
    eid = e.get("id")
    if not isinstance(eid, str) or not eid.strip():
        errors.append(f"{prefix}: missing or empty 'id'")
    elif eid in seen_ids:
        errors.append(f"{prefix}: duplicate id '{eid}'")
    else:
        seen_ids.add(eid)

    pts = e.get("points")
    if not isinstance(pts, (int, float)) or pts <= 0:
        errors.append(f"{prefix}: invalid 'points'={pts}")
        pts = 0.0

    for field in ("topic", "prompt"):
        if not isinstance(e.get(field), str) or not e.get(field).strip():
            errors.append(f"{prefix}: missing or empty '{field}'")

    steps = e.get("solution_steps")
    if not isinstance(steps, list) or not steps:
        errors.append(f"{prefix}: 'solution_steps' must be a non-empty list")

    rubric = e.get("rubric")
    if not isinstance(rubric, list) or not rubric:
        errors.append(f"{prefix}: 'rubric' must be a non-empty list")
    else:
        r_sum = 0.0
        for ri, r in enumerate(rubric):
            if not isinstance(r, dict) or not r.get("criterion") or not isinstance(r.get("points"), (int, float)):
                errors.append(f"{prefix}: rubric[{ri}] invalid")
            else:
                r_sum += float(r["points"])
        if abs(r_sum - float(pts)) > 1e-6:
            errors.append(f"{prefix}: rubric sum ({r_sum}) != essay points ({pts})")

    img = e.get("image")
    if img is not None:
        img_path = (json_dir / img).resolve()
        if not img_path.exists():
            errors.append(f"{prefix}: image not found at {img_path}")

    return float(pts)


def validate_file(path: Path) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    if not path.exists():
        print(f"✖ File not found: {path}")
        return 1

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"✖ Invalid JSON in {path}: {exc}")
        return 1

    meta = data.get("meta")
    if not isinstance(meta, dict):
        print(f"✖ Missing 'meta' object in {path}")
        return 1

    if meta.get("course") not in VALID_COURSES:
        errors.append(f"meta.course invalid: {meta.get('course')}")
    if not meta.get("title"):
        errors.append("meta.title missing")

    json_dir = path.parent
    seen_ids: set[str] = set()

    if "multiple_choice" in data:
        mode = "exam"
        if "essay" not in data:
            errors.append("exam JSON missing 'essay' list")
        disc = str(meta.get("disclaimer", ""))
        if ("AI biên soạn" not in disc) and ("giảng viên" not in disc):
            errors.append("meta.disclaimer must state 'Đề luyện tập do AI biên soạn' or 'Đề tham khảo gốc từ giảng viên'")
        questions = data.get("multiple_choice", [])
        essays = data.get("essay", [])
        if not isinstance(questions, list) or not questions:
            errors.append("multiple_choice must be non-empty list")
        for i, q in enumerate(questions):
            validate_question(q, i, seen_ids, json_dir, errors, warnings)
        essay_pts_total = 0.0
        for i, e in enumerate(essays):
            essay_pts_total += validate_essay(e, i, seen_ids, json_dir, errors)
        expected_ep = meta.get("essay_points")
        if isinstance(expected_ep, (int, float)) and abs(essay_pts_total - float(expected_ep)) > 1e-6:
            errors.append(f"sum of essay points ({essay_pts_total}) != meta.essay_points ({expected_ep})")
    else:
        mode = "quiz"
        questions = data.get("questions", [])
        if not isinstance(questions, list) or not questions:
            errors.append("questions must be non-empty list")
        for i, q in enumerate(questions):
            validate_question(q, i, seen_ids, json_dir, errors, warnings)
        if meta.get("total_questions") != len(questions):
            errors.append(f"meta.total_questions ({meta.get('total_questions')}) != actual ({len(questions)})")

    ans_dist = Counter(q.get("answer_index") for q in questions if isinstance(q, dict))
    lvl_dist = Counter(q.get("level") for q in questions if isinstance(q, dict))

    # Check longest-option bias
    longest_correct = 0
    for q in questions:
        opts = q.get("options") if isinstance(q, dict) else None
        ai = q.get("answer_index") if isinstance(q, dict) else None
        if isinstance(opts, list) and len(opts) == 4 and isinstance(ai, int) and 0 <= ai <= 3:
            lens = [len(str(o)) for o in opts]
            if lens[ai] == max(lens) and lens.count(max(lens)) == 1:
                longest_correct += 1
    if questions and longest_correct / len(questions) > 0.45:
        warnings.append(f"longest-option bias: {longest_correct}/{len(questions)} correct answers are strictly longest")

    # Summary output
    status = "✔ PASS" if not errors else "✖ FAIL"
    print(f"{status} [{mode}] {path} | questions={len(questions)} | ans={dict(sorted((k, v) for k, v in ans_dist.items() if k is not None))} | levels={dict(lvl_dist)}")
    for w in warnings:
        print(f"  ⚠ {w}")
    for err in errors:
        print(f"  ✖ {err}")
    return 1 if errors else 0


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: validate_json.py <file1.json> [file2.json ...]")
        return 2
    rc = 0
    for arg in sys.argv[1:]:
        rc |= validate_file(Path(arg))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())

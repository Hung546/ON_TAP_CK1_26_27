#!/usr/bin/env python3
"""Build offline interactive HTML pages for quizzes, practice exams, and the course index."""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
TEMPLATE_DIR = SCRIPT_DIR / "templates"

COURSE_LABELS = {
    "ce224": "CE224 — Thiết kế hệ thống nhúng",
    "nt538": "NT538 — Giải thuật xử lý song song và phân bố",
    "ce118": "CE118 — Thiết kế luận lý số",
    "ce124": "CE124 — Các thiết bị và mạch điện tử",
    "nt209": "NT209 — Lập trình hệ thống",
}


def safe_json_for_script(obj: object) -> str:
    """Serialize JSON safely for inline <script> injection."""
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def build_quiz(input_path: Path, output_path: Path) -> None:
    data = json.loads(input_path.read_text(encoding="utf-8"))
    tmpl = (TEMPLATE_DIR / "quiz.html").read_text(encoding="utf-8")
    meta = data["meta"]
    title = f"{meta.get('course', '').upper()} — {meta.get('title', 'Trắc nghiệm')}"
    storage_key = f"ck1_quiz_{meta.get('course', 'x')}_{meta.get('chapter_id', input_path.stem)}"
    rendered = (
        tmpl.replace("__PAGE_TITLE__", html.escape(title))
        .replace("__QUIZ_DATA__", safe_json_for_script(data))
        .replace("__STORAGE_KEY__", html.escape(storage_key))
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    print(f"✔ Built quiz HTML: {output_path} ({len(data.get('questions', []))} questions)")


def build_exam(input_path: Path, output_path: Path) -> None:
    data = json.loads(input_path.read_text(encoding="utf-8"))
    tmpl = (TEMPLATE_DIR / "exam.html").read_text(encoding="utf-8")
    meta = data["meta"]
    title = f"{meta.get('course', '').upper()} — {meta.get('title', 'Đề luyện thi')}"
    storage_key = f"ck1_exam_{meta.get('course', 'x')}_{meta.get('exam_id', input_path.stem)}"
    rendered = (
        tmpl.replace("__PAGE_TITLE__", html.escape(title))
        .replace("__EXAM_DATA__", safe_json_for_script(data))
        .replace("__STORAGE_KEY__", html.escape(storage_key))
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    print(
        f"✔ Built exam HTML: {output_path} "
        f"({len(data.get('multiple_choice', []))} MC + {len(data.get('essay', []))} essay)"
    )


def build_index(root_dir: Path) -> None:
    tmpl = (TEMPLATE_DIR / "index.html").read_text(encoding="utf-8")
    sections_html: list[str] = []

    for code, label in COURSE_LABELS.items():
        cdir = root_dir / code
        if not cdir.exists():
            continue

        def collect_links(subdir: str, pattern: str) -> str:
            d = cdir / subdir
            if not d.exists():
                return "<li class='muted'>Chưa có dữ liệu</li>"
            files = sorted(d.glob(pattern))
            if not files:
                return "<li class='muted'>Chưa có dữ liệu</li>"
            items = []
            for f in files:
                rel = f.relative_to(root_dir).as_posix()
                custom_labels = {
                    "de_a_goc": "★ Đề A gốc (của thầy)",
                    "de_b_goc": "★ Đề B gốc (của thầy)",
                    "de_luyen_01": "Đề luyện 01 (mô phỏng)",
                    "de_luyen_02": "Đề luyện 02 (mô phỏng)",
                    "de_luyen_03": "Đề luyện 03 (mô phỏng)",
                    "de_luyen_04": "Đề luyện 04 (mô phỏng)",
                    "00_nhap_mon_ce118": "★ 00. Nhập môn (cho người mới)",
                    "05_bai_tap_tong_hop_tu_a_den_z": "★ 05. Bài tổng hợp A→Z (cả 4 chương)",
                    "06_bai_tap_gajski_c1": "📘 Bài tập Gajski — Chương 1 (Ch.6)",
                    "07_bai_tap_gajski_c2": "📘 Bài tập Gajski — Chương 2 (Ch.7)",
                    "08_bai_tap_gajski_c3": "📘 Bài tập Gajski — Chương 3 (Ch.8)",
                    "09_bai_tap_gajski_c4": "📘 Bài tập Gajski — Chương 4 (Ch.9)",
                    "10_giao_an_on_tap_ck1": "🎯 10. Giáo án ôn tập CK1 (theo cô dặn)",
                }
                name = custom_labels.get(f.stem, f.stem.replace("_", " ").title())
                items.append(f"<li><a href='{html.escape(rel)}'>{html.escape(name)}</a> <span class='ext'>{html.escape(f.suffix)}</span></li>")
            return "\n".join(items)

        algo_block = ""
        if code == "nt538":
            algo_block = f"""
            <div class="group">
              <h3>Thuật toán (4 mục/file)</h3>
              <ul>{collect_links('thuat_toan', '*.html')}</ul>
            </div>"""

        theory_block = ""
        if code != "nt538":
            theory_block = f"""
            <div class="group">
              <h3>Lý thuyết</h3>
              <ul>{collect_links('ly_thuyet', '*.html')}</ul>
            </div>"""

        quiz_block = ""
        if code != "nt538":
            quiz_block = f"""
            <div class="group">
              <h3>Trắc nghiệm theo chương</h3>
              <ul>{collect_links('trac_nghiem', '*.html')}</ul>
            </div>"""

        exam_block = ""
        if code not in ("ce118", "nt209", "nt538"):
            exam_block = f"""
            <div class="group">
              <h3>Đề luyện thi</h3>
              <ul>{collect_links('de_thi', '*.html')}</ul>
            </div>"""

        nguon_link = ""
        header_actions = []
        if code == "ce224":
            if (cdir / "tom_tat_nhanh.html").exists():
                header_actions.append("<a class='badge-link' href='ce224/tom_tat_nhanh.html'>▶ Slide tóm tắt nhanh</a>")
            if (cdir / "THAY_DOI_SO_VOI_BAN_CU.html").exists():
                header_actions.append("<a class='badge-link' href='ce224/THAY_DOI_SO_VOI_BAN_CU.html'>📋 Thay đổi so với bản cũ</a>")
        if (cdir / "nguon.html").exists():
            header_actions.append(f"<a class='badge-link' href='{code}/nguon.html'>Nguồn & rà soát</a>")
        elif (cdir / "nguon.md").exists():
            header_actions.append(f"<a class='badge-link' href='{code}/nguon.md'>nguon.md</a>")
        nguon_link = " ".join(header_actions)

        sections_html.append(f"""
        <section class="course-card">
          <div class="course-header">
            <h2>{html.escape(label)}</h2>
            <div style="display:flex;gap:8px;flex-wrap:wrap;">{nguon_link}</div>
          </div>
          <div class="groups">
            {theory_block}
            {algo_block}
            {quiz_block}
            {exam_block}
          </div>
        </section>""")

    output_path = root_dir / "index.html"
    rendered = tmpl.replace("__SECTIONS__", "\n".join(sections_html) or "<p>Chưa có môn nào.</p>")
    output_path.write_text(rendered, encoding="utf-8")
    print(f"✔ Built index HTML: {output_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build interactive offline HTML study materials.")
    parser.add_argument("--mode", choices=["quiz", "exam", "index"], required=True)
    parser.add_argument("--input", type=Path, help="Input JSON file (for quiz/exam)")
    parser.add_argument("--output", type=Path, help="Output HTML file (for quiz/exam)")
    parser.add_argument("--root", type=Path, default=Path("CK1/on_tap"), help="on_tap root directory (for index)")
    args = parser.parse_args()

    if args.mode == "quiz":
        if not args.input or not args.output:
            parser.error("--input and --output are required for mode=quiz")
        build_quiz(args.input, args.output)
    elif args.mode == "exam":
        if not args.input or not args.output:
            parser.error("--input and --output are required for mode=exam")
        build_exam(args.input, args.output)
    else:
        build_index(args.root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

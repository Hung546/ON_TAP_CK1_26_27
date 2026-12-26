#!/usr/bin/env python3
"""Convert all Markdown (.md) study files in on_tap/ to styled HTML pages (zero third-party deps)."""

from __future__ import annotations

import html
import re
import unicodedata
from pathlib import Path

ROOT = Path("/home/hung/UIT/CK1/on_tap")

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <script>
    (function(){{
      var t = localStorage.getItem('ck1_theme') || 'dark';
      document.documentElement.setAttribute('data-theme', t);
    }})();
  </script>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body, {{delimiters: [{{left: '$$', right: '$$', display: true}}, {{left: '$', right: '$', display: false}}, {{left: '\\\\(', right: '\\\\)', display: false}}, {{left: '\\\\[', right: '\\\\]', display: true}}], throwOnError: false}});"></script>
  <style>
    :root {{
      --bg: #f6f8fb;
      --card: #ffffff;
      --topbar-bg: rgba(255, 255, 255, 0.94);
      --text: #1f2937;
      --h1-fg: #0f172a;
      --h2-fg: #1e3a8a;
      --h3-fg: #1f2937;
      --h4-fg: #334155;
      --bq-fg: #1e293b;
      --muted: #5b6472;
      --border: #dfe5ee;
      --accent: #1d4ed8;
      --accent-soft: #eff6ff;
      --code-bg: #0f172a;
      --code-fg: #e2e8f0;
      --inline-code-bg: #eef2f7;
      --th-bg: #f1f5f9;
      --stripe-bg: #fafbfd;
    }}
    html[data-theme="dark"] {{
      --bg: #0f172a;
      --card: #1e293b;
      --topbar-bg: rgba(15, 23, 42, 0.94);
      --text: #e2e8f0;
      --h1-fg: #f8fafc;
      --h2-fg: #93c5fd;
      --h3-fg: #e2e8f0;
      --h4-fg: #cbd5e1;
      --bq-fg: #cbd5e1;
      --muted: #94a3b8;
      --border: #334155;
      --accent: #60a5fa;
      --accent-soft: rgba(59, 130, 246, 0.14);
      --code-bg: #0b1220;
      --code-fg: #e2e8f0;
      --inline-code-bg: #0b1220;
      --th-bg: #263449;
      --stripe-bg: rgba(15, 23, 42, 0.35);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: system-ui, "Noto Sans", "Segoe UI", Roboto, "DejaVu Sans", "Liberation Sans", Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.65;
      transition: background 0.15s, color 0.15s;
    }}
    .topbar {{
      position: sticky;
      top: 0;
      z-index: 10;
      background: var(--topbar-bg);
      backdrop-filter: blur(6px);
      border-bottom: 1px solid var(--border);
      padding: 10px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      font-size: 0.92rem;
    }}
    .topbar a {{
      color: var(--accent);
      text-decoration: none;
      font-weight: 500;
    }}
    .topbar a:hover {{ text-decoration: underline; }}
    .topbar .right {{ display: flex; gap: 12px; align-items: center; color: var(--muted); flex-wrap: wrap; }}
    .theme-btn {{
      border: 1px solid var(--border);
      background: var(--card);
      color: var(--text);
      padding: 6px 13px;
      border-radius: 10px;
      cursor: pointer;
      font-size: 0.84rem;
      font-weight: 600;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: border-color 0.15s, background 0.15s, color 0.15s;
    }}
    .theme-btn:hover {{ border-color: var(--accent); color: var(--accent); text-decoration: none; }}
    .action-btn {{
      border: 1px solid var(--accent);
      background: var(--accent-soft);
      color: var(--accent);
      padding: 6px 13px;
      border-radius: 10px;
      cursor: pointer;
      font-size: 0.84rem;
      font-weight: 700;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: filter 0.15s, transform 0.1s;
    }}
    .action-btn:hover {{ filter: brightness(1.12); text-decoration: none; }}
    .lightbox {{
      display: none;
      position: fixed;
      inset: 0;
      z-index: 9999;
      background: rgba(2, 6, 23, 0.88);
      backdrop-filter: blur(4px);
      align-items: center;
      justify-content: center;
      padding: 20px;
      cursor: zoom-out;
    }}
    .lightbox.open {{ display: flex; }}
    .lightbox img {{
      max-width: 95vw;
      max-height: 90vh;
      background: #f8fafc;
      padding: 10px;
      border-radius: 12px;
      box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6);
      cursor: default;
    }}
    .lightbox-close {{
      position: fixed;
      top: 16px;
      right: 20px;
      background: rgba(30, 41, 59, 0.92);
      color: #f8fafc;
      border: 1px solid #475569;
      width: 40px;
      height: 40px;
      border-radius: 10px;
      font-size: 1.25rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .lightbox-close:hover {{ border-color: #60a5fa; color: #60a5fa; }}
    main {{
      max-width: 940px;
      margin: 24px auto 56px;
      padding: 28px 34px;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      box-shadow: 0 2px 10px rgba(15, 23, 42, 0.08);
    }}
    h1 {{
      font-size: 1.75rem;
      margin-top: 0;
      padding-bottom: 10px;
      border-bottom: 2px solid var(--border);
      color: var(--h1-fg);
    }}
    h2 {{
      font-size: 1.32rem;
      margin-top: 2rem;
      padding-bottom: 6px;
      border-bottom: 1px solid var(--border);
      color: var(--h2-fg);
    }}
    h3 {{ font-size: 1.1rem; margin-top: 1.4rem; color: var(--h3-fg); }}
    h4 {{ font-size: 1rem; margin-top: 1.1rem; color: var(--h4-fg); }}
    h1, h2, h3, h4, h5, h6 {{ scroll-margin-top: 76px; }}
    .jump-highlight {{
      animation: jumpGlow 3.2s ease-out forwards;
      border-radius: 8px;
      padding-left: 10px !important;
      padding-right: 10px !important;
      margin-left: -10px;
      margin-right: -10px;
    }}
    .jump-highlight-block {{
      animation: jumpBlockGlow 3.2s ease-out forwards;
      border-radius: 6px;
    }}
    @keyframes jumpGlow {{
      0%   {{ background-color: rgba(250, 204, 21, 0.38); box-shadow: 0 0 0 2px rgba(250, 204, 21, 0.75); }}
      22%  {{ background-color: rgba(250, 204, 21, 0.28); box-shadow: 0 0 0 2px rgba(250, 204, 21, 0.55); }}
      100% {{ background-color: transparent; box-shadow: none; }}
    }}
    @keyframes jumpBlockGlow {{
      0%   {{ background-color: rgba(59, 130, 246, 0.20); }}
      25%  {{ background-color: rgba(59, 130, 246, 0.14); }}
      100% {{ background-color: transparent; }}
    }}
    a {{ color: var(--accent); }}
    hr {{ border: 0; border-top: 1px solid var(--border); margin: 24px 0; }}
    blockquote {{
      margin: 14px 0;
      padding: 10px 16px;
      background: var(--accent-soft);
      border-left: 4px solid var(--accent);
      border-radius: 0 8px 8px 0;
      color: var(--bq-fg);
    }}
    blockquote p {{ margin: 4px 0; }}
    code {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 0.88em;
      background: var(--inline-code-bg);
      padding: 1px 5px;
      border-radius: 4px;
    }}
    pre {{
      background: var(--code-bg);
      color: var(--code-fg);
      padding: 14px 16px;
      border-radius: 8px;
      overflow-x: auto;
      font-size: 0.86rem;
      line-height: 1.5;
      border: 1px solid var(--border);
    }}
    pre code {{
      background: none;
      color: inherit;
      padding: 0;
      font-size: inherit;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 16px 0;
      font-size: 0.92rem;
      display: block;
      overflow-x: auto;
    }}
    th, td {{
      border: 1px solid var(--border);
      padding: 8px 11px;
      vertical-align: top;
    }}
    th {{
      background: var(--th-bg);
      font-weight: 600;
      color: var(--h1-fg);
    }}
    tr:nth-child(even) td {{ background: var(--stripe-bg); }}
    ul, ol {{ padding-left: 24px; }}
    li {{ margin: 4px 0; }}
    figure {{
      margin: 18px auto;
      text-align: center;
    }}
    figure img {{
      max-width: 100%;
      height: auto;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #f8fafc;
      padding: 6px;
      cursor: zoom-in;
      transition: transform 0.15s, box-shadow 0.15s;
    }}
    figure img:hover {{
      box-shadow: 0 4px 16px rgba(59, 130, 246, 0.25);
    }}
    html[data-theme="dark"] figure img {{
      filter: brightness(0.90);
    }}
    figcaption {{
      margin-top: 6px;
      font-size: 0.85rem;
      color: var(--muted);
      font-style: italic;
    }}
    .katex-display {{ overflow-x: auto; overflow-y: hidden; padding: 4px 0; }}
    @media (max-width: 640px) {{
      main {{ margin: 10px; padding: 18px; }}
    }}
  </style>
</head>
<body>
  <nav class="topbar">
    <a href="{index_rel}">← Trang tổng hợp môn học</a>
    <div class="right">
      {extra_link}
      <button id="themeToggle" class="theme-btn" type="button">☀ Sáng</button>
    </div>
  </nav>
  <main>
{body}
  </main>
  <div id="lightbox" class="lightbox" role="dialog" aria-modal="true">
    <button id="lightboxClose" class="lightbox-close" type="button" title="Đóng (Esc)">✕</button>
    <img id="lightboxImg" src="" alt="" />
  </div>
  <script>
    (function(){{
      var btn = document.getElementById('themeToggle');
      function sync(){{ btn.textContent = document.documentElement.getAttribute('data-theme') === 'dark' ? '☀ Sáng' : '🌙 Tối'; }}
      sync();
      btn.addEventListener('click', function(){{
        var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-theme', next);
        localStorage.setItem('ck1_theme', next);
        sync();
      }});
      var lb = document.getElementById('lightbox');
      var lbImg = document.getElementById('lightboxImg');
      var lbClose = document.getElementById('lightboxClose');
      document.querySelectorAll('main figure img').forEach(function(img){{
        img.title = 'Bấm để phóng to';
        img.addEventListener('click', function(){{
          lbImg.src = img.src;
          lbImg.alt = img.alt || '';
          lb.classList.add('open');
        }});
      }});
      function closeLb(){{ lb.classList.remove('open'); }}
      lbClose.addEventListener('click', closeLb);
      lb.addEventListener('click', function(e){{ if (e.target === lb) closeLb(); }});
      document.addEventListener('keydown', function(e){{ if (e.key === 'Escape') closeLb(); }});
      function highlightHash(){{
        var rawHash = window.location.hash;
        if (!rawHash || rawHash.length < 2) return;
        var id = decodeURIComponent(rawHash.slice(1));
        var el = document.getElementById(id);
        if (!el) return;
        document.querySelectorAll('.jump-highlight, .jump-highlight-block').forEach(function(n){{
          n.classList.remove('jump-highlight', 'jump-highlight-block');
        }});
        // Smooth scroll to heading leaving breathing room below sticky bar
        setTimeout(function(){{
          el.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
          void el.offsetWidth;
          el.classList.add('jump-highlight');
          var stopTag = /^H[1-6]$/.test(el.tagName) ? Number(el.tagName[1]) : 99;
          var sib = el.nextElementSibling;
          var count = 0;
          while (sib && count < 4) {{
            if (/^H[1-6]$/.test(sib.tagName) && Number(sib.tagName[1]) <= stopTag) break;
            sib.classList.add('jump-highlight-block');
            sib = sib.nextElementSibling;
            count++;
          }}
        }}, 60);
      }}
      window.addEventListener('hashchange', highlightHash);
      if (window.location.hash) highlightHash();
    }})();
  </script>
</body>
</html>
"""


def rewrite_href(url: str) -> str:
    """Rewrite relative .md links to .html while preserving external URLs and anchors."""
    if url.startswith(("http://", "https://", "mailto:", "file://", "#")):
        return url
    if "#" in url:
        path, anchor = url.split("#", 1)
        if path.endswith(".md"):
            return path[:-3] + ".html#" + anchor
        return url
    if url.endswith(".md"):
        return url[:-3] + ".html"
    return url


def render_inline(text: str) -> str:
    placeholders: list[str] = []

    def stash(raw_html: str) -> str:
        idx = len(placeholders)
        placeholders.append(raw_html)
        return f"\x00PH{idx}\x00"

    # 0. Safe inline line breaks <br> / <br/>
    text = re.sub(r"<br\s*/?>", lambda m: stash("<br />"), text, flags=re.IGNORECASE)

    # 1. Inline code
    text = re.sub(r"`([^`]+)`", lambda m: stash(f"<code>{html.escape(m.group(1))}</code>"), text)

    # 2. Display math inside single line $$...$$
    text = re.sub(r"\$\$(.+?)\$\$", lambda m: stash(f"$${html.escape(m.group(1))}$$"), text)

    # 3. Inline math $...$ (avoid matching prices like $100)
    text = re.sub(
        r"(?<!\\)\$(?!\s)([^$\n]+?)(?<!\s)\$",
        lambda m: stash(f"${html.escape(m.group(1))}$"),
        text,
    )

    # 4. Inline images ![alt](src)
    text = re.sub(
        r"!\[([^\]]*)\]\(([^)]+)\)",
        lambda m: stash(
            f'<figure><img src="{html.escape(m.group(2))}" alt="{html.escape(m.group(1))}" loading="lazy" />'
            + (f"<figcaption>{html.escape(m.group(1))}</figcaption>" if m.group(1).strip() else "")
            + "</figure>"
        ),
        text,
    )

    # 5. Links [text](url)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: stash(
            f'<a href="{html.escape(rewrite_href(m.group(2)))}">{render_inline(m.group(1))}</a>'
        ),
        text,
    )

    # Escape remaining HTML
    text = html.escape(text)

    # Bold / italic / strike
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^\*\n]+?)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)

    # Restore placeholders
    for idx, val in enumerate(placeholders):
        text = text.replace(f"\x00PH{idx}\x00", val)
    return text


def is_table_sep(line: str) -> bool:
    s = line.strip()
    if "|" not in s:
        return False
    cells = [c.strip() for c in s.strip("|").split("|")]
    non_empty = [c for c in cells if c != ""]
    return bool(non_empty) and all(re.fullmatch(r":?-{1,}:?", c) for c in non_empty)


def split_table_row(line: str) -> list[str]:
    """Split a Markdown table row on unescaped '|' outside inline code and $...$ math."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells: list[str] = []
    cur: list[str] = []
    in_code = False
    in_math = False
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] in ("|", "$", "`"):
            if s[i + 1] == "|":
                cur.append("|")
            else:
                cur.append(ch + s[i + 1])
            i += 2
            continue
        if ch == "`" and not in_math:
            in_code = not in_code
            cur.append(ch)
        elif ch == "$" and not in_code:
            in_math = not in_math
            cur.append(ch)
        elif ch == "|" and not in_code and not in_math:
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append("".join(cur).strip())
    return cells


def parse_alignments(sep_line: str) -> list[str]:
    aligns = []
    for c in split_table_row(sep_line):
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    return aligns


def line_indent(line: str) -> int:
    return len(line.expandtabs(4)) - len(line.expandtabs(4).lstrip(" "))


def parse_list(lines: list[str], start: int) -> tuple[str, int]:
    """Recursively parse nested ordered/unordered Markdown lists (with task checkboxes)."""
    n = len(lines)
    base_indent = line_indent(lines[start])
    is_ol = bool(re.match(r"^\s*\d+\.\s+", lines[start]))
    tag = "ol" if is_ol else "ul"
    items_html: list[str] = []
    i = start

    while i < n:
        cur = lines[i]
        if not cur.strip():
            # Look ahead: continue list only if next non-empty line is another item at >= base_indent
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n and re.match(r"^\s*([-*+]|\d+\.)\s+", lines[j]) and line_indent(lines[j]) == base_indent:
                cur_is_ol = bool(re.match(r"^\s*\d+\.\s+", lines[j]))
                if cur_is_ol == is_ol:
                    i = j
                    continue
            break

        # Stop if a block element (table, heading, fence, hr, blockquote) starts
        if (
            cur.lstrip().startswith(("#", "```", "$$"))
            or re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", cur.strip())
            or ("|" in cur and i + 1 < n and is_table_sep(lines[i + 1]))
        ):
            break

        m_li = re.match(r"^\s*([-*+]|\d+\.)\s+(.*)$", cur)
        if not m_li:
            break
        ind = line_indent(cur)
        if ind < base_indent:
            break
        if ind > base_indent:
            # Handled as nested list of previous item
            break
        cur_is_ol = m_li.group(1)[0].isdigit()
        if cur_is_ol != is_ol:
            break

        item_text = m_li.group(2)
        # Task list checkbox
        m_chk = re.match(r"^\[([ xX])\]\s+(.*)$", item_text)
        if m_chk:
            checked = " checked" if m_chk.group(1).lower() == "x" else ""
            item_html = f'<input type="checkbox"{checked} disabled style="margin-right:6px;vertical-align:middle;" />' + render_inline(m_chk.group(2))
        else:
            item_html = render_inline(item_text)

        i += 1
        nested_parts: list[str] = []
        while i < n:
            nxt = lines[i]
            if not nxt.strip():
                break
            # Stop immediately if next line starts a table, heading, fence, hr
            if (
                nxt.lstrip().startswith(("#", "```", "$$"))
                or re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", nxt.strip())
                or ("|" in nxt and i + 1 < n and is_table_sep(lines[i + 1]))
            ):
                break
            m_nxt_li = re.match(r"^\s*([-*+]|\d+\.)\s+", nxt)
            nxt_ind = line_indent(nxt)
            if m_nxt_li:
                if nxt_ind > base_indent:
                    sub_html, i = parse_list(lines, i)
                    nested_parts.append(sub_html)
                    continue
                else:
                    break
            elif nxt.lstrip().startswith(">") and nxt_ind > base_indent:
                bq_lines = []
                while i < n and lines[i].lstrip().startswith(">") and line_indent(lines[i]) >= nxt_ind:
                    bq_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                nested_parts.append(f"<blockquote>{md_to_html(chr(10).join(bq_lines))}</blockquote>")
                continue
            elif nxt_ind > base_indent:
                item_html += " " + render_inline(nxt.strip())
                i += 1
            else:
                break

        items_html.append("<li>" + item_html + ("".join(nested_parts)) + "</li>")

    return f"<{tag}>{''.join(items_html)}</{tag}>", i


def slugify(text: str) -> str:
    t = re.sub(r"[`*_]", "", text)
    t = re.sub(r"\(.*?\)", "", t)
    t = t.replace("đ", "d").replace("Đ", "D")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode("ascii")
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return t or "sec"


def md_to_html(md_text: str, _seen_ids: dict[str, int] | None = None) -> str:
    lines = md_text.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)
    seen_ids = _seen_ids if _seen_ids is not None else {}

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # skip closing ```
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{html.escape(chr(10).join(code_lines))}</code></pre>")
            continue

        # Multi-line display math $$ ... $$
        if stripped == "$$" or (stripped.startswith("$$") and not stripped.endswith("$$")):
            math_lines = [line]
            i += 1
            while i < n:
                math_lines.append(lines[i])
                if lines[i].strip().endswith("$$"):
                    i += 1
                    break
                i += 1
            out.append(f"<p>{html.escape(chr(10).join(math_lines))}</p>")
            continue

        # Horizontal rule
        if re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", stripped):
            out.append("<hr />")
            i += 1
            continue

        # Heading with deterministic unique anchor id
        m_h = re.match(r"^(#{1,6})\s+(.+)$", stripped)
        if m_h:
            lvl = len(m_h.group(1))
            raw_title = m_h.group(2).strip()
            base_id = slugify(raw_title)
            cnt = seen_ids.get(base_id, 0)
            seen_ids[base_id] = cnt + 1
            hid = base_id if cnt == 0 else f"{base_id}-{cnt + 1}"
            out.append(f'<h{lvl} id="{hid}">{render_inline(raw_title)}</h{lvl}>')
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            bq_lines = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append(f"<blockquote>{md_to_html(chr(10).join(bq_lines), seen_ids)}</blockquote>")
            continue

        # Table
        if "|" in line and i + 1 < n and is_table_sep(lines[i + 1]):
            headers = split_table_row(line)
            aligns = parse_alignments(lines[i + 1])
            i += 2
            rows = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            t = ["<table><thead><tr>"]
            for idx, h in enumerate(headers):
                al = aligns[idx] if idx < len(aligns) else "left"
                t.append(f'<th style="text-align:{al}">{render_inline(h)}</th>')
            t.append("</tr></thead><tbody>")
            for r in rows:
                t.append("<tr>")
                for idx in range(len(headers)):
                    val = r[idx] if idx < len(r) else ""
                    al = aligns[idx] if idx < len(aligns) else "left"
                    t.append(f'<td style="text-align:{al}">{render_inline(val)}</td>')
                t.append("</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            continue

        # Standalone image line
        if re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", stripped):
            out.append(render_inline(stripped))
            i += 1
            continue

        # Unordered or ordered list (recursive nested list support)
        if re.match(r"^\s*([-*+]|\d+\.)\s+", line):
            list_html, i = parse_list(lines, i)
            out.append(list_html)
            continue

        # Paragraph
        p_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith(("#", ">", "```", "$$"))
                or re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", nxt)
                or re.match(r"^\s*([-*+]|\d+\.)\s+", lines[i])
                or ("|" in lines[i] and i + 1 < n and is_table_sep(lines[i + 1]))
            ):
                break
            p_lines.append(nxt)
            i += 1
        out.append(f"<p>{render_inline(' '.join(p_lines))}</p>")

    return "\n".join(out)


def extract_title(md_text: str, fallback: str) -> str:
    for line in md_text.splitlines():
        m = re.match(r"^#\s+(.+)$", line.strip())
        if m:
            return re.sub(r"[`*_]", "", m.group(1)).strip()
    return fallback


def convert_all() -> None:
    targets = sorted(
        list(ROOT.glob("*/ly_thuyet/*.md"))
        + list(ROOT.glob("*/thuat_toan/*.md"))
        + list(ROOT.glob("*/nguon.md"))
        + list(ROOT.glob("*/THAY_DOI_SO_VOI_BAN_CU.md"))
    )
    for md_path in targets:
        text = md_path.read_text(encoding="utf-8")
        title = extract_title(text, md_path.stem.replace("_", " ").title())
        body = md_to_html(text)
        rel = md_path.relative_to(ROOT)
        depth = len(rel.parts) - 1
        index_rel = ("../" * depth) + "index.html"
        extra_link = ""
        if rel.parts[0] == "ce224" and rel.parts[1] == "ly_thuyet":
            extra_link = '<a class="action-btn" href="../tom_tat_nhanh.html">▶ Tóm tắt nhanh</a>'
        html_out = HTML_TEMPLATE.format(
            title=html.escape(title),
            index_rel=index_rel,
            extra_link=extra_link,
            breadcrumb=html.escape(rel.as_posix()),
            raw_md=html.escape(md_path.name),
            body=body,
        )
        out_path = md_path.with_suffix(".html")
        out_path.write_text(html_out, encoding="utf-8")
    print(f"✔ Converted {len(targets)} Markdown files to styled HTML.")


if __name__ == "__main__":
    convert_all()

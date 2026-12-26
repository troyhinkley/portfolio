#!/usr/bin/env python3
"""Verify exact word counts and reduction percentages in content/snippets/active-voice-audit.md."""
from __future__ import annotations

import re
import sys
from pathlib import Path

AUDIT_PATH = Path(__file__).resolve().parent.parent / "content" / "snippets" / "active-voice-audit.md"


def count_prose_words(block: str) -> int:
    cleaned = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", block, flags=re.M)
    cleaned = re.sub(r"<!--.*?-->", "", cleaned, flags=re.S)
    cleaned = cleaned.replace("**", "").replace("`", "").strip().strip('"')
    return len(cleaned.split())


def main() -> int:
    text = AUDIT_PATH.read_text(encoding="utf-8")
    sections = re.split(r"(?=^#### \d+\.)", text, flags=re.M)[1:]
    if len(sections) != 8:
        print(f"Expected 8 rewrite sections, found {len(sections)}", file=sys.stderr)
        return 1

    errors: list[str] = []
    computed: dict[int, tuple[int, int, int]] = {}

    for idx, sec in enumerate(sections, start=1):
        m_q = re.search(r'!!! quote "([^"]+)"\n((?:    .*\n|\n)+?)(?=<!-- vale on -->|!!! success)', sec)
        m_s = re.search(r'!!! success "([^"]+)"\n((?:    .*\n|\n)+?)(?=</div>)', sec)
        if not m_q or not m_s:
            errors.append(f"Excerpt {idx}: failed to parse quote/success admonitions")
            continue
        q_hdr, q_body = m_q.group(1), m_q.group(2)
        s_hdr, s_body = m_s.group(1), m_s.group(2)
        qw = count_prose_words(q_body)
        sw = count_prose_words(s_body)
        red = round(100 * (qw - sw) / qw)
        computed[idx] = (qw, sw, red)

        m_qh = re.search(r"\((\d+)\s+words\)", q_hdr)
        if not m_qh or int(m_qh.group(1)) != qw:
            errors.append(f"Excerpt {idx} quote header claims {m_qh.group(1) if m_qh else 'NONE'}, actual={qw}")

        m_sh = re.search(r"\((\d+)\s+words,\s+(\d+)%\s+reduction", s_hdr)
        if not m_sh or int(m_sh.group(1)) != sw or int(m_sh.group(2)) != red:
            errors.append(
                f"Excerpt {idx} rewrite header claims ({m_sh.group(1) if m_sh else 'NONE'}w, {m_sh.group(2) if m_sh else 'NONE'}%), actual=({sw}w, {red}%)"
            )

    for idx, (qw, sw, red) in computed.items():
        row_re = rf"^\|\s*\*\*{idx}\*\*\s*\|[^|]+\|[^|]+\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*\*\*(\d+)%\*\*\s*\|"
        m_row = re.search(row_re, text, flags=re.M)
        if not m_row:
            errors.append(f"Summary table missing row {idx}")
            continue
        t_o, t_r, t_p = map(int, m_row.groups())
        if (t_o, t_r, t_p) != (qw, sw, red):
            errors.append(f"Summary table row {idx} claims ({t_o}->{t_r}, {t_p}%), actual=({qw}->{sw}, {red}%)")

    if errors:
        print("WORD COUNT PARITY FAILURES:", file=sys.stderr)
        for e in errors:
            print(" -", e, file=sys.stderr)
        return 1

    tot_o = sum(v[0] for v in computed.values())
    tot_r = sum(v[1] for v in computed.values())
    tot_p = round(100 * (tot_o - tot_r) / tot_o)
    print(f"Verified 8/8 rewrite word counts: {tot_o} -> {tot_r} words ({tot_p}% overall reduction).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

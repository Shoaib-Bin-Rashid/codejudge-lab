#!/usr/bin/env python3
"""Generate standalone interactive dark-mode HTML benchmark matrix from results/summary.json."""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUMMARY_PATH = ROOT / "results" / "summary.json"
OUT_PATH = ROOT / "docs" / "benchmark-matrix.html"


def build_html(data: dict) -> str:
    tasks: dict[str, dict] = {}
    for row in data["results"]:
        tid = row["task_id"]
        entry = tasks.setdefault(tid, {"task_id": tid, "language": row["language"], "variants": {}})
        entry["variants"][row["variant"]] = row

    rows_html: list[str] = []
    for tid in sorted(tasks):
        t = tasks[tid]
        lang = t["language"]
        ref = t["variants"]["reference"]
        alt = t["variants"]["valid_alt"]
        flw = t["variants"]["flawed_subtle"]
        ok = ref["invariant_ok"] and alt["invariant_ok"] and flw["invariant_ok"]
        total_ms = ref["duration_ms"] + alt["duration_ms"] + flw["duration_ms"]

        rows_html.append(
            f'<tr data-lang="{html.escape(lang)}">'
            f'<td class="mono">{html.escape(tid)}</td>'
            f'<td><span class="pill lang-{html.escape(lang)}">{html.escape(lang)}</span></td>'
            f'<td><span class="badge pass">PASS {ref["passed_tests"]}/{ref["passed_tests"] + ref["failed_tests"]}</span></td>'
            f'<td><span class="badge pass">PASS {alt["passed_tests"]}/{alt["passed_tests"] + alt["failed_tests"]}</span></td>'
            f'<td><span class="badge caught">CAUGHT ({flw["failed_tests"]}F / {flw["passed_tests"]}P)</span></td>'
            f'<td class="num">{total_ms:.0f} ms</td>'
            f'<td><span class="badge {"pass" if ok else "fail"}">{"AS EXPECTED" if ok else "VIOLATION"}</span></td>'
            f"</tr>"
        )

    total_tasks = data["total_tasks"]
    total_tests = data["total_reference_tests"]
    inv_passed = data["invariants_passed"]
    total_runs = data["total_runs"]
    gen_utc = html.escape(data["generated_utc"])
    py_n = sum(1 for t in tasks.values() if t["language"] == "python")
    cpp_n = sum(1 for t in tasks.values() if t["language"] == "cpp")
    ts_n = sum(1 for t in tasks.values() if t["language"] == "typescript")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>CodeJudge-Lab - Task Matrix</title>
<style>
  :root {{
    --bg: #0a0d12; --card: #121722; --border: #232c3d; --ink: #e8edf5; --muted: #93a1b8;
    --emerald: #10b981; --amber: #f59e0b; --rose: #f43f5e; --sky: #38bdf8; --violet: #a78bfa;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; background: var(--bg); color: var(--ink); line-height: 1.5; padding: 32px 20px; }}
  .wrap {{ max-width: 1120px; margin: 0 auto; }}
  h1 {{ margin: 0 0 8px; font-size: 28px; letter-spacing: -0.02em; }}
  .sub {{ color: var(--muted); margin: 0 0 24px; font-size: 14px; }}
  .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; margin-bottom: 24px; }}
  .kpi {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px 20px; }}
  .kpi .label {{ color: var(--muted); font-size: 12px; text-transform: uppercase; letter-spacing: 0.06em; }}
  .kpi .val {{ font-size: 28px; font-weight: 700; margin-top: 6px; font-variant-numeric: tabular-nums; color: var(--emerald); }}
  .filters {{ display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 16px; }}
  button {{ background: var(--card); color: var(--ink); border: 1px solid var(--border); border-radius: 8px; padding: 8px 14px; cursor: pointer; font-size: 13px; font-weight: 500; }}
  button.active {{ border-color: var(--emerald); color: var(--emerald); background: rgba(16,185,129,0.12); }}
  .table-wrap {{ overflow-x: auto; background: var(--card); border: 1px solid var(--border); border-radius: 12px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
  th, td {{ padding: 12px 14px; text-align: left; border-bottom: 1px solid var(--border); white-space: nowrap; }}
  th {{ color: var(--muted); font-weight: 600; font-size: 12px; text-transform: uppercase; letter-spacing: 0.05em; }}
  tr:last-child td {{ border-bottom: none; }}
  .mono {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12.5px; }}
  .num {{ font-variant-numeric: tabular-nums; color: var(--muted); }}
  .badge, .pill {{ display: inline-block; padding: 3px 8px; border-radius: 6px; font-size: 11.5px; font-weight: 600; font-variant-numeric: tabular-nums; }}
  .pass {{ background: rgba(16,185,129,0.15); color: var(--emerald); }}
  .caught {{ background: rgba(245,158,11,0.15); color: var(--amber); }}
  .fail {{ background: rgba(244,63,94,0.15); color: var(--rose); }}
  .lang-python {{ background: rgba(56,189,248,0.15); color: var(--sky); }}
  .lang-cpp {{ background: rgba(167,139,250,0.15); color: var(--violet); }}
  .lang-typescript {{ background: rgba(16,185,129,0.15); color: var(--emerald); }}
  .foot {{ margin-top: 20px; color: var(--muted); font-size: 12px; }}
</style>
</head>
<body>
<div class="wrap">
  <h1>CodeJudge-Lab - Task Matrix</h1>
  <p class="sub">Control runs of the author-written solutions for each task: the reference and the valid alternative must pass every test, the deliberately flawed solution must fail at least one. Tasks and solutions are synthetic. No model solve rate and no human review are reported here.</p>
  <div class="kpis">
    <div class="kpi"><div class="label">Tasks</div><div class="val">{total_tasks}</div></div>
    <div class="kpi"><div class="label">Tests (reference suite)</div><div class="val">{total_tests}</div></div>
    <div class="kpi"><div class="label">Runs as expected</div><div class="val">{inv_passed}/{total_runs}</div></div>
    <div class="kpi"><div class="label">Candidate Solutions</div><div class="val">{total_tasks * 2}</div></div>
  </div>
  <div class="filters">
    <button class="active" onclick="filterLang('all', this)">All ({total_tasks})</button>
    <button onclick="filterLang('python', this)">Python ({py_n})</button>
    <button onclick="filterLang('cpp', this)">C++17 ({cpp_n})</button>
    <button onclick="filterLang('typescript', this)">TypeScript ({ts_n})</button>
  </div>
  <div class="table-wrap">
    <table>
      <thead>
        <tr>
          <th>Task ID</th><th>Language</th><th>Reference</th><th>Valid alternative</th><th>Flawed solution</th><th>Time (3 runs)</th><th>Status</th>
        </tr>
      </thead>
      <tbody>
        {"".join(rows_html)}
      </tbody>
    </table>
  </div>
  <p class="foot">Generated from <code>results/summary.json</code> ({gen_utc})</p>
</div>
<script>
function filterLang(lang, btn) {{
  document.querySelectorAll('.filters button').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('tbody tr').forEach(tr => {{
    tr.style.display = (lang === 'all' || tr.dataset.lang === lang) ? '' : 'none';
  }});
}}
</script>
</body>
</html>
"""


def main() -> int:
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(build_html(data), encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({OUT_PATH.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

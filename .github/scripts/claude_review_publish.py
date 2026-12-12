"""把 Claude 審核的結構化輸出整理成 PR 審核意見，並決定最終判定。

由 `.github/workflows/claude-pr-review.yml` 的 publish job 在 base 分支的 checkout 上執行。
判定以問題清單與測試結果為準，不只看模型給的 verdict：
有 blocker / major 問題或測試沒過，一律 request_changes。

輸入（環境變數）：
- STRUCTURED_OUTPUT：claude-code-action 的 structured_output（JSON 字串，可能為空）。
- REVIEW_RESULT：review job 的結果（success / failure / cancelled / skipped）。
- TESTS_RESULT：test job 的結果。
- HEAD_SHA：審核的 commit。
- REVIEW_BODY_PATH：審核意見 Markdown 的輸出路徑。
- GITHUB_OUTPUT：GitHub Actions 的 step output 檔。

輸出：REVIEW_BODY_PATH 寫入審核意見；GITHUB_OUTPUT 寫入 verdict=approve|request_changes|error。
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

BLOCKING_SEVERITIES = {"blocker", "major"}
SEVERITY_ORDER = {"blocker": 0, "major": 1, "minor": 2}


def write_outputs(verdict: str, body: str) -> None:
    Path(os.environ["REVIEW_BODY_PATH"]).write_text(body, encoding="utf-8")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
        fh.write(f"verdict={verdict}\n")


def parse_review(raw: str) -> dict | None:
    """驗證結構化輸出；格式不符時回傳 None。"""
    try:
        review = json.loads(raw)
    except (TypeError, ValueError):
        return None
    if not isinstance(review, dict):
        return None
    if review.get("verdict") not in {"approve", "request_changes"}:
        return None
    if not isinstance(review.get("summary"), str) or not isinstance(review.get("issues"), list):
        return None
    for issue in review["issues"]:
        if not isinstance(issue, dict) or issue.get("severity") not in SEVERITY_ORDER:
            return None
        for key in ("file", "problem", "suggestion"):
            if not isinstance(issue.get(key), str):
                return None
        if not isinstance(issue.get("line"), int):
            return None
    return review


def render(review: dict, verdict: str, head_sha: str, tests_result: str) -> str:
    title = "✅ 審核通過" if verdict == "approve" else "❌ 需要修改"
    lines = [f"## Claude 自動審核：{title}", "", review["summary"].strip(), ""]
    if review["issues"]:
        lines += ["### 問題清單", ""]
        for issue in sorted(review["issues"], key=lambda i: SEVERITY_ORDER[i["severity"]]):
            where = issue["file"] + (f":{issue['line']}" if issue["line"] else "")
            lines.append(f"- **[{issue['severity']}]** `{where}`：{issue['problem'].strip()}")
            if issue["suggestion"].strip():
                lines.append(f"  - 建議：{issue['suggestion'].strip()}")
        lines.append("")
    if tests_result != "success":
        lines += [f"> 測試沒有通過（{tests_result}），測試通過前不會合併。", ""]
    lines.append(
        f"<sub>審核 commit `{head_sha[:7]}`，測試結果：{tests_result}。"
        "blocker 或 major 會擋下合併；推新 commit 後會自動重新審核。</sub>"
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    env = os.environ
    review = parse_review(env.get("STRUCTURED_OUTPUT", ""))
    if review is None:
        write_outputs(
            "error",
            "## Claude 自動審核：⚠️ 審核沒有完成\n\n"
            f"審核步驟沒有產出有效結果（review job：{env.get('REVIEW_RESULT', '未知')}），"
            "這個 PR 不會自動合併。可重新執行 workflow，或由維護者人工審核。\n",
        )
        return 0

    tests_result = env.get("TESTS_RESULT", "unknown")
    verdict = review["verdict"]
    if any(i["severity"] in BLOCKING_SEVERITIES for i in review["issues"]):
        verdict = "request_changes"
    if tests_result != "success":
        verdict = "request_changes"

    write_outputs(verdict, render(review, verdict, env.get("HEAD_SHA", ""), tests_result))
    return 0


if __name__ == "__main__":
    sys.exit(main())

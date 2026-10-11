#!/usr/bin/env python3
"""xshelp_mirror — xshelp 全站索引的本機鏡像與 references 名稱索引。

  python -B scripts/xshelp_mirror.py fetch   # rest?a= 全量 → sources/xshelp/entries.json（不進 repo）
  python -B scripts/xshelp_mirror.py index   # 鏡像 → skills/xs/references/xshelp-index.md

零第三方相依（stdlib only）。索引只收名稱、別名與分組，不含官方說明內容。
"""
from __future__ import annotations

import html
import json
import re
import sys
import urllib.parse
import urllib.request
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIRROR_FILE = ROOT / "sources" / "xshelp" / "entries.json"
INDEX_FILE = ROOT / "skills" / "xs" / "references" / "xshelp-index.md"
REST_ALL = "https://xshelp.xq.com.tw/XSHelp/rest?a="  # 空字串＝全量；a–z 窮舉會漏
PAGE_URL = "https://xshelp.xq.com.tw/XSHelp/?HelpName={name}&group={group}"
FATHER_ORDER = ("流程控制", "宣告", "常數", "忽略字", "內建函數", "系統函數",
                "報價欄位", "資料欄位", "選股欄位", "屬性欄位")
FIELD_FATHERS = FATHER_ORDER[6:]  # 報價／資料／選股／屬性欄位
KEEP = ("id", "name", "Description", "CategoryName", "father", "desc", "fulldesc", "ename", "abbrev")
MIN_ENTRIES = 1600  # 低於此門檻視為上游異常（斷線／截斷／schema 改版），拒絕覆寫鏡像與索引

_META_RE = re.compile(r"<meta\b[^>]*>", re.IGNORECASE)
_OG_RE = re.compile(r'property\s*=\s*"og:description"', re.IGNORECASE)
_CONTENT_RE = re.compile(r'content\s*=\s*"([^"]*)"', re.IGNORECASE)
_GROUP_HEAD_RE = re.compile(r"^### (\S+) ")
ALIAS_HEAD = "## 別名對照"
_ALIAS_LINE_RE = re.compile(r"^- `([^`]+)` → `([^`]+)`（([^）]+)）$")


def parse_entries(raw: str) -> list[dict[str, object]]:
    """rest?a= 的 JSON 陣列 → 只留需要的欄位。"""
    return [{k: e.get(k) for k in KEEP} for e in json.loads(raw)]


def validate_payload(entries: list[dict[str, object]]) -> None:
    """驗證 rest?a= 回應是否為完整全量清單，非上游斷線／截斷／schema 改版的殘缺資料。

    未過 → ValueError（呼叫端不得寫入鏡像或索引，保留既有檔案）。
    """
    if len(entries) < MIN_ENTRIES:
        raise ValueError(f"entries 只有 {len(entries)} 筆，低於 MIN_ENTRIES={MIN_ENTRIES}，疑似上游異常")
    seen_ids: set[object] = set()
    seen_fathers: set[str] = set()
    for i, e in enumerate(entries):
        for field in ("name", "Description", "CategoryName", "father"):
            value = e.get(field)
            if not isinstance(value, str) or not value:
                raise ValueError(f"entries[{i}] 的 {field!r} 非空字串: {value!r}")
        entry_id = e.get("id")
        if entry_id in seen_ids:
            raise ValueError(f"entries[{i}] 的 id 重複: {entry_id!r}")
        seen_ids.add(entry_id)
        seen_fathers.add(str(e["father"]))
    missing = [f for f in FATHER_ORDER if f not in seen_fathers]
    if missing:
        raise ValueError(f"缺少下列大類（可能是 schema 改版）: {missing}")


def og_description(page: str) -> str:
    """條目頁內文由 JS 渲染；原始 HTML 只有 og:description 有文字。"""
    for tag in _META_RE.findall(page):
        if _OG_RE.search(tag):
            found = _CONTENT_RE.search(tag)
            return html.unescape(found.group(1)).strip() if found else ""
    return ""


def _father_key(father: str) -> tuple[int, str]:
    return (FATHER_ORDER.index(father), "") if father in FATHER_ORDER else (len(FATHER_ORDER), father)


def _check_inline(kind: str, text: str, banned: tuple[str, ...]) -> None:
    """索引以行為單位解析：含 banned 字元或任何換行（CR、U+2028 等 splitlines 會切的字元）一律拒絕。"""
    for bad in banned:
        if bad in text:
            raise ValueError(f"{kind} contains {bad!r}: {text!r}")
    if text.splitlines() != [text]:
        raise ValueError(f"{kind} contains a line break: {text!r}")


def _validate_entry(e: dict[str, object]) -> None:
    name = str(e["name"])
    _check_inline("entry name", name, ("·", "`"))
    for field in ("Description", "CategoryName"):
        value = str(e[field])
        if any(ch.isspace() for ch in value):
            raise ValueError(f"{field} contains whitespace for entry {name!r}: {value!r}")


def entry_aliases(e: dict[str, object]) -> list[str]:
    """欄位條目登記的別名：`ename` ＋ `abbrev`，兩者都以 `;` 分隔。

    `abbrev` 在欄位大類是別名（報價欄位的 `q_` 變數名、`c;close`、`OpenInterest;OI` 等），
    在函數等其他大類是說明文字，不算別名。XS 名稱不分大小寫，與本名或已收別名大小寫相同者略過。
    """
    seen = {str(e["name"]).lower()}
    candidates = str(e.get("ename") or "").split(";")
    abbrev = e.get("abbrev")
    if isinstance(abbrev, str) and e.get("father") in FIELD_FATHERS:
        candidates += abbrev.split(";")
    aliases: list[str] = []
    for raw in candidates:
        alias = raw.strip()
        if not alias or alias.lower() in seen:
            continue
        seen.add(alias.lower())
        _check_inline(f"alias of {e['name']!r}", alias, ("`",))
        aliases.append(alias)
    return aliases


def build_index(entries: list[dict[str, object]], fetched: str) -> str:
    """產生 references 名稱索引（決定性：相同輸入 → 逐位元相同輸出）。"""
    tree: dict[str, dict[tuple[str, str], list[str]]] = {}
    alias_codes: dict[tuple[str, str], set[str]] = {}
    for e in entries:
        _validate_entry(e)
        group = (str(e["Description"]), str(e["CategoryName"]))
        tree.setdefault(str(e["father"]), {}).setdefault(group, []).append(str(e["name"]))
        for alias in entry_aliases(e):
            alias_codes.setdefault((alias, str(e["name"])), set()).add(str(e["Description"]))
    lines = [
        "# xshelp 名稱索引",
        "",
        (
            f"> 由 xshelp 官方站索引 API 產生（{fetched}，共 {len(entries)} 筆，另收 {len(alias_codes)} 組別名對照），"
            "只收名稱、別名與分組，不含官方說明內容。"
        ),
        "> **用法：用搜尋找名稱，不要整份讀入。** 名稱與別名都不在本檔＝xshelp 查無，不得使用。",
        (
            f"> 檔末「{ALIAS_HEAD[3:]}」格式為 `別名` → `本名`（分組代碼），只收欄位條目：英文名、中文短名、舊名"
            "與報價欄位的 `q_` 變數名。函數呼叫只認名稱段，欄位名字串才查別名，且先依欄位函數限定大類"
            "（例如 `GetField` 讀資料／選股欄位、`GetSymbolInfo` 讀屬性欄位）；一個別名對到多個本名時，寫程式改用本名。"
            "完整查找規則見 skill 的 SKILL.md「F3 Fallback」步驟 1。"
        ),
        (
            "> 確認存在後，語法與說明用 `https://xshelp.xq.com.tw/XSHelp/rest?a=<名稱>` 取回 JSON"
            "（**中文名稱需先 URL-encode**，未編碼查無結果）；`name` 完全相符者可能不只一筆"
            "（同名分屬多個分組），依分組代碼（`Description`）比對目前所需的大類挑出正確那筆，"
            "讀 `desc`（語法）與 `fulldesc`（說明）；"
        ),
        "> 給使用者的連結用 `https://xshelp.xq.com.tw/XSHelp/?HelpName=<名稱>&group=<分組代碼>`（中文名需 URL-encode）。",
        "> 重生：`python -B scripts/xshelp_mirror.py fetch` 後 `python -B scripts/xshelp_mirror.py index`。",
    ]
    for father in sorted(tree, key=_father_key):
        groups = tree[father]
        lines += ["", f"## {father}（{sum(len(n) for n in groups.values())}）"]
        for (code, cname) in sorted(groups):
            names = sorted(groups[(code, cname)], key=lambda s: (s.lower(), s))
            lines += ["", f"### {code} {cname}（{len(names)}）", "", " · ".join(f"`{n}`" for n in names)]
    lines += ["", ALIAS_HEAD, ""]
    for alias, name in sorted(alias_codes, key=lambda k: (k[0].lower(), k[0], k[1])):
        lines.append(f"- `{alias}` → `{name}`（{'、'.join(sorted(alias_codes[(alias, name)]))}）")
    return "\n".join(lines) + "\n"


def parse_index(text: str) -> dict[str, dict[str, list[str]]]:
    """build_index 的反向：{大類: {分組代碼: [名稱…]}}。"""
    tree: dict[str, dict[str, list[str]]] = {}
    father = code = ""
    for line in text.splitlines():
        if line == ALIAS_HEAD:
            break
        if line.startswith("## "):
            father = line[3:].rsplit("（", 1)[0]
            tree[father] = {}
        elif line.startswith("### "):
            head = _GROUP_HEAD_RE.match(line)
            code = head.group(1) if head else ""
            tree[father][code] = []
        elif line.startswith("`") and father and code:
            tree[father][code] += [n.strip("`") for n in line.split(" · ")]
    return tree


def parse_aliases(text: str) -> list[tuple[str, str, list[str]]]:
    """索引檔末別名段 → [(別名, 本名, [分組代碼…])]，順序同檔案。"""
    in_section = False
    result: list[tuple[str, str, list[str]]] = []
    for line in text.splitlines():
        if line == ALIAS_HEAD:
            in_section = True
        elif in_section and (found := _ALIAS_LINE_RE.match(line)):
            result.append((found.group(1), found.group(2), found.group(3).split("、")))
    return result


def _get(url: str) -> str:
    with urllib.request.urlopen(url, timeout=60) as resp:
        return resp.read().decode("utf-8")


def _entry_key(e: dict[str, object]) -> tuple[str, str]:
    """條目的穩定鍵：名稱＋分組代碼。xshelp 會整批重編 id，id 不能當鍵。"""
    return (str(e.get("name")), str(e.get("Description")))


def check_no_shrink(old_entries: list[dict[str, object]], new_entries: list[dict[str, object]]) -> None:
    """拒絕用「筆數變少」或「遺漏既有條目」的新資料覆寫鏡像（防止部分截斷的回應悄悄覆寫）。

    未過 → ValueError；呼叫端保留既有鏡像。呼叫端須提供明確覆蓋（`--allow-shrink`）
    才能繞過，供官方確實刪除條目時使用。
    """
    if len(new_entries) < len(old_entries):
        raise ValueError(
            f"新資料 {len(new_entries)} 筆少於既有鏡像 {len(old_entries)} 筆，拒絕覆寫"
            "（若為官方刪除，加 --allow-shrink）"
        )
    missing = {_entry_key(e) for e in old_entries} - {_entry_key(e) for e in new_entries}
    if missing:
        raise ValueError(
            f"新資料遺漏既有鏡像的條目（名稱, 分組）：{sorted(missing)}，拒絕覆寫"
            "（若為官方刪除，加 --allow-shrink）"
        )


def fetch(today: str, *, allow_shrink: bool = False) -> int:
    """抓全量索引存成鏡像；全文為空的條目補抓條目頁 og:description。"""
    raw = _get(REST_ALL)
    check_mirror_schema(json.loads(raw))  # 投影前檢查：parse_entries 會把缺的欄位補成 None，之後就看不出來
    entries = parse_entries(raw)
    validate_payload(entries)  # 寫入前、補抓 og:description 前先驗證，異常時不浪費請求也不覆寫鏡像
    if not allow_shrink and MIRROR_FILE.exists():
        check_no_shrink(json.loads(MIRROR_FILE.read_text(encoding="utf-8"))["entries"], entries)
    for e in entries:
        if not (e.get("desc") or e.get("fulldesc")):
            url = PAGE_URL.format(name=urllib.parse.quote(str(e["name"])), group=e["Description"])
            e["og_description"] = og_description(_get(url))
    MIRROR_FILE.parent.mkdir(parents=True, exist_ok=True)
    MIRROR_FILE.write_text(
        json.dumps({"fetched": today, "source": REST_ALL, "entries": entries}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )
    return len(entries)


def check_round_trip(entries: list[dict[str, object]], text: str) -> None:
    """解析回來的（大類, 分組, 名稱）與（別名, 本名, 分組）必須與來源逐項相同，否則 ValueError。"""
    expected_names = sorted((str(e["father"]), str(e["Description"]), str(e["name"])) for e in entries)
    parsed_names = sorted((f, code, n) for f, groups in parse_index(text).items() for code, ns in groups.items() for n in ns)
    if parsed_names != expected_names:
        diff = sorted(set(expected_names) ^ set(parsed_names))[:5]
        raise ValueError(f"名稱段解析不一致（{len(parsed_names)} vs 來源 {len(expected_names)}）：{diff}")
    codes_by_alias: dict[tuple[str, str], set[str]] = {}
    for e in entries:
        for a in entry_aliases(e):
            codes_by_alias.setdefault((a, str(e["name"])), set()).add(str(e["Description"]))
    expected_aliases = {(a, n, tuple(sorted(codes))) for (a, n), codes in codes_by_alias.items()}
    parsed_aliases = [(a, n, tuple(sorted(codes))) for a, n, codes in parse_aliases(text)]
    if len(parsed_aliases) != len(expected_aliases) or set(parsed_aliases) != expected_aliases:
        diff = sorted(expected_aliases ^ set(parsed_aliases))[:5]
        raise ValueError(f"別名對照解析不一致（{len(parsed_aliases)} vs 來源 {len(expected_aliases)}）：{diff}")


def check_mirror_schema(entries: Sequence[object]) -> None:
    """每筆都要有 KEEP 的全部欄位；缺欄位（舊版鏡像或上游 schema 改版）會讓別名被靜默清空。"""
    for i, e in enumerate(entries):
        if not isinstance(e, dict):
            # 呼叫端統一以 ValueError 處理上游資料異常（印出「未覆寫」並保留舊檔），故不用 TypeError
            raise ValueError(f"entries[{i}] 不是物件: {type(e).__name__}")  # noqa: TRY004
        missing = [k for k in KEEP if k not in e]
        if missing:
            raise ValueError(f"entries[{i}] 缺欄位 {missing}（舊版鏡像請先執行 fetch；fetch 遇到則為上游 schema 改版）")
        for k in ("ename", "abbrev"):
            if e[k] is not None and not isinstance(e[k], str):
                raise ValueError(f"entries[{i}] 的 {k} 應為字串或 null: {e[k]!r}")


def write_index() -> int:
    mirror = json.loads(MIRROR_FILE.read_text(encoding="utf-8"))
    check_mirror_schema(mirror["entries"])  # 先驗結構：validate_payload 會對每筆呼叫 .get
    validate_payload(mirror["entries"])  # 驗證通過才覆寫既有索引，異常時保留舊檔
    text = build_index(mirror["entries"], mirror["fetched"])
    check_round_trip(mirror["entries"], text)
    INDEX_FILE.write_text(text, encoding="utf-8")
    return len(mirror["entries"])


_USAGE = "用法：python -B scripts/xshelp_mirror.py fetch [--allow-shrink]|index"


def main(argv: list[str]) -> int:
    args = argv[1:]
    if args and args[0] == "fetch" and args[1:] in ([], ["--allow-shrink"]):
        try:
            allow_shrink = args[1:] == ["--allow-shrink"]
            count = fetch(datetime.now(UTC).date().isoformat(), allow_shrink=allow_shrink)
            print(f"鏡像 {count} 筆 → {MIRROR_FILE}")
        except ValueError as err:
            print(f"fetch 失敗，未覆寫鏡像：{err}", file=sys.stderr)
            return 1
        return 0
    if args == ["index"]:
        try:
            print(f"索引 {write_index()} 筆 → {INDEX_FILE}")
        except ValueError as err:
            print(f"index 失敗，未覆寫索引：{err}", file=sys.stderr)
            return 1
        return 0
    print(_USAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

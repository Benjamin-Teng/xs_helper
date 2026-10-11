#!/usr/bin/env python3
"""xshelp_mirror 純函數測試（不連網）。"""
from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import xs_lint
import xshelp_mirror as m

_ASCII_IDENT = re.compile(r"^[A-Za-z_]\w*$")

FIXTURE = [
    {"id": 3, "name": "Plot", "Description": "GENERALFUNC", "CategoryName": "一般函數",
     "father": "內建函數", "desc": "DESC_SENTINEL_語法", "fulldesc": "FULLDESC_SENTINEL_說明", "ename": None,
     "categoryid": 1},
    {"id": 1, "name": "average", "Description": "PRICEGETFUNC", "CategoryName": "價格取得",
     "father": "系統函數", "desc": "", "fulldesc": "", "abbrev": "取平均（說明文字，不是別名）"},
    {"id": 2, "name": "成交價", "Description": "QPRICE", "CategoryName": "價格",
     "father": "報價欄位", "desc": "d", "fulldesc": "f", "ename": "Last;成交價;現價", "abbrev": "q_Last"},
    {"id": 6, "name": "成交價", "Description": "TPRICE", "CategoryName": "價格",
     "father": "資料欄位", "desc": "d", "fulldesc": "f", "ename": "Last"},
    {"id": 4, "name": "Bool", "Description": "DECLARATION", "CategoryName": "宣告",
     "father": "宣告", "desc": None, "fulldesc": None},
    {"id": 5, "name": "Zeta", "Description": "NEWGROUP", "CategoryName": "新分組",
     "father": "未知大類", "desc": "", "fulldesc": ""},
]


class TestParseEntries(unittest.TestCase):
    def test_keeps_only_known_fields(self) -> None:
        entries = m.parse_entries(json.dumps(FIXTURE, ensure_ascii=False))
        self.assertEqual(len(entries), 6)
        self.assertEqual(
            set(entries[0]),
            {"id", "name", "Description", "CategoryName", "father", "desc", "fulldesc", "ename", "abbrev"},
        )


class TestOgDescription(unittest.TestCase):
    def test_property_before_content(self) -> None:
        html = '<meta property="og:description" content="此文字為&quot;保留&quot;" />'
        self.assertEqual(m.og_description(html), '此文字為"保留"')

    def test_content_before_property(self) -> None:
        html = '<meta content=" 摘要 " property="og:description">'
        self.assertEqual(m.og_description(html), "摘要")

    def test_missing_returns_empty(self) -> None:
        self.assertEqual(m.og_description("<html></html>"), "")


class TestBuildIndex(unittest.TestCase):
    def setUp(self) -> None:
        self.entries = m.parse_entries(json.dumps(FIXTURE, ensure_ascii=False))
        self.text = m.build_index(self.entries, "2026-09-24")

    def test_header_has_count_date_and_usage(self) -> None:
        self.assertIn("2026-09-24", self.text)
        self.assertIn("共 6 筆", self.text)
        self.assertIn("rest?a=<名稱>", self.text)

    def test_header_warns_url_encode_and_group_code_selection(self) -> None:
        self.assertIn("URL-encode", self.text)
        self.assertIn("分組代碼", self.text)

    def test_no_description_content_leaks(self) -> None:
        for leaked in ("DESC_SENTINEL", "FULLDESC_SENTINEL"):
            self.assertNotIn(leaked, self.text)

    def test_fathers_follow_fixed_order_then_unknown(self) -> None:
        heads = [line for line in self.text.splitlines() if line.startswith("## ")]
        self.assertEqual(heads, ["## 宣告（1）", "## 內建函數（1）", "## 系統函數（1）",
                                 "## 報價欄位（1）", "## 資料欄位（1）", "## 未知大類（1）", m.ALIAS_HEAD])

    def test_deterministic(self) -> None:
        self.assertEqual(self.text, m.build_index(list(reversed(self.entries)), "2026-09-24"))

    def test_round_trip(self) -> None:
        parsed = m.parse_index(self.text)
        self.assertEqual(parsed["報價欄位"], {"QPRICE": ["成交價"]})
        self.assertEqual(parsed["系統函數"], {"PRICEGETFUNC": ["average"]})
        self.assertEqual(sum(len(n) for g in parsed.values() for n in g.values()), 6)
        self.assertNotIn(m.ALIAS_HEAD[3:], parsed)

    def test_alias_section_lists_ename_and_quote_variable(self) -> None:
        self.assertIn("- `Last` → `成交價`（QPRICE、TPRICE）", self.text)
        self.assertIn("- `現價` → `成交價`（QPRICE）", self.text)
        self.assertIn("- `q_Last` → `成交價`（QPRICE）", self.text)

    def test_alias_section_skips_own_name_and_non_field_abbrev(self) -> None:
        aliases = {a for a, _, _ in m.parse_aliases(self.text)}
        self.assertEqual(aliases, {"Last", "現價", "q_Last"})

    def test_header_counts_aliases_and_states_lookup_rule(self) -> None:
        self.assertIn("另收 3 組別名對照", self.text)
        self.assertIn("名稱與別名都不在本檔＝xshelp 查無", self.text)
        self.assertIn("函數呼叫只認名稱段，欄位名字串才查別名", self.text)
        self.assertIn("一個別名對到多個本名時，寫程式改用本名", self.text)

    def test_quote_abbrev_split_on_semicolon(self) -> None:
        entry: dict[str, object] = {"name": "賣出量", "father": "報價欄位", "ename": None,
                                    "abbrev": "q_BestAskSize;q_AskSize"}
        self.assertEqual(m.entry_aliases(entry), ["q_BestAskSize", "q_AskSize"])

    def test_field_abbrev_is_alias_and_case_insensitive_duplicates_dropped(self) -> None:
        entry: dict[str, object] = {"name": "收盤價", "father": "資料欄位", "ename": "Close", "abbrev": "c;close"}
        self.assertEqual(m.entry_aliases(entry), ["Close", "c"])

    def test_non_field_abbrev_is_description_not_alias(self) -> None:
        entry: dict[str, object] = {"name": "BarFreq", "father": "內建函數", "ename": None,
                                    "abbrev": "取得目前執行的K棒的頻率"}
        self.assertEqual(m.entry_aliases(entry), [])

    def test_round_trip_check_passes_on_built_index(self) -> None:
        m.check_round_trip(self.entries, self.text)  # 不應丟例外

    def test_round_trip_check_catches_dropped_aliases(self) -> None:
        truncated = self.text.split(m.ALIAS_HEAD)[0] + m.ALIAS_HEAD + "\n"
        with self.assertRaises(ValueError):
            m.check_round_trip(self.entries, truncated)

    def test_round_trip_check_catches_corrupted_name(self) -> None:
        with self.assertRaises(ValueError):
            m.check_round_trip(self.entries, self.text.replace("`Plot`", "`Pl0t`"))

    def test_round_trip_check_catches_corrupted_alias_groups(self) -> None:
        tampered = self.text.replace("（QPRICE、TPRICE）", "（WRONG）")
        self.assertNotEqual(tampered, self.text)
        with self.assertRaises(ValueError):
            m.check_round_trip(self.entries, tampered)

    def test_alias_round_trip(self) -> None:
        self.assertEqual(
            m.parse_aliases(self.text),
            [("Last", "成交價", ["QPRICE", "TPRICE"]), ("q_Last", "成交價", ["QPRICE"]),
             ("現價", "成交價", ["QPRICE"])],
        )

    def test_alias_with_backtick_raises(self) -> None:
        bad = json.loads(json.dumps(FIXTURE, ensure_ascii=False))
        bad[2]["ename"] = "La`st"
        entries = m.parse_entries(json.dumps(bad, ensure_ascii=False))
        with self.assertRaises(ValueError):
            m.build_index(entries, "2026-09-24")

    def test_name_with_backtick_raises(self) -> None:
        bad = json.loads(json.dumps(FIXTURE, ensure_ascii=False))
        bad[0]["name"] = "P`lot"
        entries = m.parse_entries(json.dumps(bad, ensure_ascii=False))
        with self.assertRaises(ValueError):
            m.build_index(entries, "2026-09-24")

    def test_line_breaks_in_name_or_alias_raise(self) -> None:
        for index, field in ((0, "name"), (2, "ename")):
            for brk in ("\n", "\r", " ", "\x85"):
                with self.subTest(field=field, brk=repr(brk)):
                    bad = json.loads(json.dumps(FIXTURE, ensure_ascii=False))
                    bad[index][field] = f"good{brk}bad"
                    entries = m.parse_entries(json.dumps(bad, ensure_ascii=False))
                    with self.assertRaises(ValueError):
                        m.build_index(entries, "2026-09-24")


class TestShippedIndex(unittest.TestCase):
    """隨 skill 散佈的索引檔：可解析、筆數一致、含已知名稱、不含說明內容、大小受控。"""

    @classmethod
    def setUpClass(cls) -> None:
        cls.text = m.INDEX_FILE.read_text(encoding="utf-8")
        cls.tree = m.parse_index(cls.text)

    def test_count_in_header_matches_names(self) -> None:
        total = sum(len(n) for g in self.tree.values() for n in g.values())
        self.assertIn(f"共 {total} 筆", self.text)
        self.assertGreaterEqual(total, 1600)

    def test_contains_known_names_by_father(self) -> None:
        flat = {f: {n for g in grp.values() for n in g} for f, grp in self.tree.items()}
        self.assertIn("Plot", flat["內建函數"])
        self.assertIn("Bool", flat["宣告"])
        self.assertIn("SDT_Sum", flat["內建函數"])
        self.assertIn("QPRICE", {code for code in self.tree["報價欄位"]})

    def test_contains_known_aliases(self) -> None:
        pairs = {(a, n) for a, n, _ in m.parse_aliases(self.text)}
        self.assertIn(("最新股本", "股本(億)"), pairs)
        self.assertIn(("Close", "收盤價"), pairs)
        self.assertIn(("預收款項", "合約負債"), pairs)
        self.assertIn(("OI", "未平倉"), pairs)  # 資料欄位的 abbrev 也是別名
        self.assertIn(("CB餘額張數", "CB剩餘張數"), pairs)
        self.assertTrue(any(a.startswith("q_") for a, _ in pairs))
        self.assertFalse([a for a, _ in pairs if ";" in a])

    def test_alias_colliding_with_function_name_is_covered_by_position_rule(self) -> None:
        # 實際碰撞：AvgPrice 是系統函數，也是欄位「均價」的別名；表頭須依位置區分。
        names = {n for f in ("系統函數",) for g in self.tree[f].values() for n in g}
        pairs = {(a, n) for a, n, _ in m.parse_aliases(self.text)}
        self.assertIn("AvgPrice", names)
        self.assertIn(("AvgPrice", "均價"), pairs)
        self.assertIn("函數呼叫只認名稱段，欄位名字串才查別名", self.text)

    def test_cross_family_collision_is_covered_by_family_filter_rule(self) -> None:
        # 實際碰撞：「發行張數」是屬性欄位本名，也是選股欄位「發行張數(萬張)」的別名。
        self.assertIn("發行張數", {n for g in self.tree["屬性欄位"].values() for n in g})
        self.assertIn(("發行張數", "發行張數(萬張)", ["FBASIC"]), m.parse_aliases(self.text))
        self.assertIn("先依欄位函數限定大類", self.text)

    def test_alias_with_multiple_names_in_same_group_is_covered_by_use_canonical_rule(self) -> None:
        # 實際碰撞：同一別名在同一分組對到兩個本名，分組無法消歧；表頭須要求改用本名。
        targets = [(n, codes) for a, n, codes in m.parse_aliases(self.text) if a == "Factor_Momentum Factor"]
        self.assertEqual(len(targets), 2)
        self.assertEqual({c for _, codes in targets for c in codes}, {"FFINANCE"})
        self.assertIn("一個別名對到多個本名時，寫程式改用本名", self.text)

    def test_round_trip_matches_mirror_when_available(self) -> None:
        if not m.MIRROR_FILE.exists():
            self.skipTest("本機沒有 xshelp 鏡像（sources/ 不進 repo）")
        mirror = json.loads(m.MIRROR_FILE.read_text(encoding="utf-8"))
        self.assertEqual(self.text, m.build_index(mirror["entries"], mirror["fetched"]))

    def test_size_is_bounded(self) -> None:
        # v0.7.1 加入別名段後約 104 KB；超過上限代表上游大量新增，先看內容再調。
        self.assertLess(len(self.text.encode("utf-8")), 120_000)

    def test_no_markup_from_descriptions(self) -> None:
        self.assertNotIn("<br", self.text)
        self.assertNotIn("fulldesc\":", self.text)


def _make_valid_payload(n: int = m.MIN_ENTRIES) -> list[dict[str, object]]:
    """>=n 筆合成資料，涵蓋每個 FATHER_ORDER 大類，id 唯一。"""
    fathers = m.FATHER_ORDER
    return [
        {
            "id": i,
            "name": f"Name{i}",
            "Description": "GROUPCODE",
            "CategoryName": "分組",
            "father": fathers[i % len(fathers)],
            "desc": "",
            "fulldesc": "",
            "ename": None,
            "abbrev": None,
        }
        for i in range(n)
    ]


class TestValidatePayload(unittest.TestCase):
    def test_valid_payload_passes(self) -> None:
        m.validate_payload(_make_valid_payload())  # 不應丟例外

    def test_empty_list_raises(self) -> None:
        with self.assertRaises(ValueError):
            m.validate_payload([])

    def test_missing_name_raises(self) -> None:
        entries = _make_valid_payload()
        entries[0] = dict(entries[0])
        del entries[0]["name"]
        with self.assertRaises(ValueError):
            m.validate_payload(entries)

    def test_empty_name_raises(self) -> None:
        entries = _make_valid_payload()
        entries[0] = dict(entries[0])
        entries[0]["name"] = ""
        with self.assertRaises(ValueError):
            m.validate_payload(entries)

    def test_duplicate_id_raises(self) -> None:
        entries = _make_valid_payload()
        entries[1] = dict(entries[1])
        entries[1]["id"] = entries[0]["id"]
        with self.assertRaises(ValueError):
            m.validate_payload(entries)

    def test_below_min_entries_raises(self) -> None:
        with self.assertRaises(ValueError):
            m.validate_payload(_make_valid_payload(m.MIN_ENTRIES - 1))

    def test_missing_father_category_raises(self) -> None:
        remaining = m.FATHER_ORDER[1:]  # 缺 FATHER_ORDER[0] 這個大類
        n = m.MIN_ENTRIES + len(remaining)
        entries: list[dict[str, object]] = [
            {
                "id": i,
                "name": f"Name{i}",
                "Description": "GROUPCODE",
                "CategoryName": "分組",
                "father": remaining[i % len(remaining)],
            }
            for i in range(n)
        ]
        with self.assertRaises(ValueError):
            m.validate_payload(entries)


class TestFetchSchemaValidation(unittest.TestCase):
    def test_fetch_rejects_upstream_payload_without_alias_fields(self) -> None:
        raw = _make_valid_payload()
        for e in raw:
            del e["ename"], e["abbrev"]
        mirror_mock = mock.MagicMock()
        mirror_mock.exists.return_value = False  # 只驗 schema 檢查，不走防縮水
        with (
            mock.patch.object(m, "_get", return_value=json.dumps(raw, ensure_ascii=False)),
            mock.patch.object(m, "MIRROR_FILE", mirror_mock),
            self.assertRaises(ValueError),
        ):
            m.fetch("2026-10-12")
        mirror_mock.write_text.assert_not_called()

    def test_fetch_rejects_alias_field_type_drift(self) -> None:
        for bad in (["AliasZero"], {"a": 1}, 3):
            with self.subTest(bad=bad):
                raw = _make_valid_payload()
                raw[0]["ename"] = bad
                mirror_mock = mock.MagicMock()
                mirror_mock.exists.return_value = False
                with (
                    mock.patch.object(m, "_get", return_value=json.dumps(raw, ensure_ascii=False)),
                    mock.patch.object(m, "MIRROR_FILE", mirror_mock),
                    self.assertRaises(ValueError),
                ):
                    m.fetch("2026-10-12")
                mirror_mock.write_text.assert_not_called()

    def test_schema_rejects_non_object_entry(self) -> None:
        with self.assertRaises(ValueError):
            m.check_mirror_schema(["not-an-object"])


class TestWriteIndexValidation(unittest.TestCase):
    def test_write_index_rejects_non_object_entries_with_value_error(self) -> None:
        for bad in (["x"], "x", 3):
            with self.subTest(bad=bad):
                entries: list[object] = list(_make_valid_payload())
                entries[0] = bad
                mirror_mock = mock.MagicMock()
                mirror_mock.read_text.return_value = json.dumps(
                    {"fetched": "2026-09-24", "source": "x", "entries": entries}, ensure_ascii=False
                )
                index_mock = mock.MagicMock()
                with (
                    mock.patch.object(m, "MIRROR_FILE", mirror_mock),
                    mock.patch.object(m, "INDEX_FILE", index_mock),
                    self.assertRaises(ValueError),
                ):
                    m.write_index()
                index_mock.write_text.assert_not_called()

    def test_write_index_rejects_old_mirror_without_alias_fields(self) -> None:
        entries = _make_valid_payload()
        for e in entries:
            del e["ename"], e["abbrev"]
        mirror_mock = mock.MagicMock()
        mirror_mock.read_text.return_value = json.dumps(
            {"fetched": "2026-09-24", "source": "x", "entries": entries}, ensure_ascii=False
        )
        index_mock = mock.MagicMock()
        with (
            mock.patch.object(m, "MIRROR_FILE", mirror_mock),
            mock.patch.object(m, "INDEX_FILE", index_mock),
            self.assertRaises(ValueError),
        ):
            m.write_index()
        index_mock.write_text.assert_not_called()

    def test_write_index_does_not_touch_index_file_when_round_trip_fails(self) -> None:
        entries = _make_valid_payload()
        entries[0]["ename"] = "AliasZero"
        mirror_mock = mock.MagicMock()
        mirror_mock.read_text.return_value = json.dumps(
            {"fetched": "2026-09-24", "source": "x", "entries": entries}, ensure_ascii=False
        )
        index_mock = mock.MagicMock()
        real_build = m.build_index
        with (
            mock.patch.object(m, "MIRROR_FILE", mirror_mock),
            mock.patch.object(m, "INDEX_FILE", index_mock),
            mock.patch.object(m, "build_index", lambda e, f: real_build(e, f).split(m.ALIAS_HEAD)[0]),
            self.assertRaises(ValueError),
        ):
            m.write_index()
        index_mock.write_text.assert_not_called()

    def test_write_index_does_not_touch_index_file_when_mirror_invalid(self) -> None:
        mirror_mock = mock.MagicMock()
        mirror_mock.read_text.return_value = json.dumps(
            {"fetched": "2026-09-24", "source": "x", "entries": []}, ensure_ascii=False
        )
        index_mock = mock.MagicMock()
        with (
            mock.patch.object(m, "MIRROR_FILE", mirror_mock),
            mock.patch.object(m, "INDEX_FILE", index_mock),
            self.assertRaises(ValueError),
        ):
            m.write_index()
        index_mock.write_text.assert_not_called()


def _entry(name: str, code: str = "G", entry_id: int = 0) -> dict[str, object]:
    return {"id": entry_id, "name": name, "Description": code}


class TestCheckNoShrink(unittest.TestCase):
    """以「名稱＋分組代碼」比對；xshelp 會整批重編 id（2026-10 實測），id 不是穩定鍵。"""

    def setUp(self) -> None:
        self.OLD = [_entry("A"), _entry("B"), _entry("C")]

    def test_fewer_entries_raises(self) -> None:
        with self.assertRaises(ValueError):
            m.check_no_shrink(self.OLD, [_entry("A"), _entry("B")])

    def test_same_count_but_missing_old_entry_raises(self) -> None:
        with self.assertRaises(ValueError):
            m.check_no_shrink(self.OLD, [_entry("A"), _entry("B"), _entry("D")])

    def test_same_name_in_other_group_does_not_count(self) -> None:
        with self.assertRaises(ValueError):
            m.check_no_shrink(self.OLD, [_entry("A"), _entry("B"), _entry("C", "OTHER")])

    def test_superset_passes(self) -> None:
        m.check_no_shrink(self.OLD, [*self.OLD, _entry("D")])  # 不應丟例外

    def test_renumbered_ids_pass(self) -> None:
        renumbered = [_entry(str(e["name"]), entry_id=9000 + i) for i, e in enumerate(self.OLD)]
        m.check_no_shrink(self.OLD, renumbered)  # 不應丟例外


class TestLintCoversIndexedFunctions(unittest.TestCase):
    def test_every_ascii_function_name_is_known_to_lint(self) -> None:
        tree = m.parse_index(m.INDEX_FILE.read_text(encoding="utf-8"))
        names = {n for f in ("內建函數", "系統函數") for g in tree.get(f, {}).values() for n in g}
        missing = sorted(n for n in names if _ASCII_IDENT.match(n) and n.lower() not in xs_lint.KNOWN_TOKENS)
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()

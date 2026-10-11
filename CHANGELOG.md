# Changelog

本檔記錄 `xs-helper` plugin 對外可見的版本變動，格式參考 [Keep a Changelog](https://keepachangelog.com/)，版本遵循 [Semantic Versioning](https://semver.org/)。

開發迭代期（無 tag）以 commit SHA 作版本；自 v0.1.0 起正式起 semver。

## [Unreleased]

## [0.7.1] - 2026-10-12

### Fixed

- **xshelp 名稱索引補收官方別名**：xshelp 欄位條目另外登記了別名（`ename`：英文名、中文短名或舊名）。英文名有 GetField 說明原文佐證，中文短名與舊名是 XQ 官方預設腳本（XScript_Preset）在用的寫法。先前索引只收本名，F3 的「不在索引即查無」會把 `GetField("Close")`、`GetField("最新股本")` 這類寫法判成不存在。索引檔末新增「別名對照」段（1120 組，含報價欄位的 `q_` 變數名），F3 改為依出現位置查找（函數呼叫只認名稱段；欄位名字串先依欄位函數限定大類，再查本名與別名；一個別名對到多個本名時寫程式改用本名），名稱與別名都查不到才算查無；`fields.md` 補上別名用法。
- **`StandardDev` 第三參數**：樣本是 `2`（xshelp 原文「母體標準差(1)或樣本標準差(2)」），先前誤寫為 `0`。
- **跨頻率函數支援的頻率**：`xf_*` 也支援 `AD`/`AW`/`AM`（依 xshelp）；`xfMin_*` 的 `2`、`3` 分鐘在 XScript_Preset 原始碼註解與 xshelp 說明之間不一致，改為並列兩種說法、以實機為準。
- **資料欄位不適用於選股腳本**：GetField 說明原文為「資料欄位，支援指標腳本、警示腳本以及交易腳本」「選股欄位，支援選股腳本」。`fields.md` 先前寫資料欄位「各腳本通用」，`script-types.md` 與選股範例也寫選股可用資料欄位，均已改正。
- **`SetTotalBar` 是資料讀取範圍，不是回看深度**：`script-types.md` 與選股範例註解先前寫成「回看資料筆數」；回看深度由 `SetBackBar` 設定。
- **`xshelp_mirror.py fetch` 的防縮水檢查改以「名稱＋分組」比對**：xshelp 會整批重編條目 id，先前以 id 比對會誤擋內容完全相同的新資料。`index` 遇到缺別名欄位的舊版鏡像會拒絕覆寫並提示先 `fetch`，寫檔前也會逐項驗證索引能完整還原名稱、分組與別名。
- **XQ 編譯器相容性實編回饋**（[#3](https://github.com/Benjamin-Teng/xs_helper/pull/3)）：補充部分版本的 `LinearReg` 七參數呼叫，以及
  輸出變數避用獨立 `slope`／`angle` 名稱的經驗；明確標示此非 xshelp 官方定義，
  且「交由 XQ 保護」僅適用於使用者明確要求時。

## [0.7.0] - 2026-09-24

### Added

- **xshelp 名稱索引 `references/xshelp-index.md`**：1621 個名稱、10 大類 54 分組，只含名稱與分組（不含逐條說明），供 F3 fallback 與欄位清單查詢。
- **`scripts/xshelp_mirror.py`**：`fetch` 子指令把 xshelp 官方站全站鏡像到本機 `sources/xshelp/`（不進 repo）；`index` 子指令由鏡像產生上述索引，結果決定性（同輸入必同輸出）。
- **F3 fallback 改走索引 API**：先查 `references/xshelp-index.md`，再以 `rest?a=<名稱>` 查官方站；中文名稱需 URL-encode，同名跨多分組時依分組代碼挑選正確條目。
- **`fields.md` 報價／資料／選股欄位完整名稱清單**改由 xshelp 名稱索引提供來源，取代先前「來源待定位」的標註。
- **reference 由 10 份增為 11 份**（新增 `xshelp-index.md`）。

### Fixed

- **`xs_lint.py` 補齊 15 個先前漏收的 xshelp 系統函數名稱**，並新增測試以索引為準守住白名單一致性，避免未來再度漏收。
- **先前以 a–z 窮舉查詢 xshelp 會漏收 28 筆**：改用空字串全量查詢一次取得完整名稱清單。

## [0.6.0] - 2026-09-24

### Added

- **`Plot`／`OutputField` 命名參數與多載**：`checkbox:=`、`order:=`、`axis:=`（部分待查證）補齊官方語法；`PlotN` 多載寫法與「數列參照」形式，並文件化 `Plot`/`PlotN` 的等價關係。
- **控制流程官方寫法**：`while`／`repeat…until`／`Once`／`switch`（含 `case N to M` 及巢狀 `switch`）改附 xshelp 一手來源逐字校對，並補上各腳本類型的適用範圍分布註記。
- **`Rank` 語法與屬性**：新增官方語法與屬性存取範例。
- **`inputkind:=Dict/DateRange/SymbolPrice/quickedit`**：四種 inputkind 補齊語法、參數與範例。
- **型別家族語意**：依 xshelp 條目補完型別家族（如 `TrueFalseSimple`）的語意說明。
- **依 xshelp 函數目錄補收 42 個先前漏收的內建函數**，含新發現的第 9 個分類 `SDTFUNC`（`SDT_Sum`/`SDT_Sum_L` 等）；`xs_lint.py` `KNOWN_TOKENS` 同步收錄，604 → 644 個 token。
- **新增 reference 內容測試關卡**：`references/` 內每個 XS 程式碼區塊都會經 `xs_lint` 檢查，確保文件本身不含未知呼叫或結構錯誤。

### Fixed

- **`checkbox` 先前誤寫為 `Plot` 的位置參數**：xshelp 原文為具名參數 `checkbox:=`。
- **`daterange` 先前誤寫為「日期範圍」**：xshelp 原文為單一日期（date），非範圍。
- **`OutputField` 簽名改為 xshelp 原文的完整多載**，取代先前只收錄的單一形式。

### Known unverified（待查證，已在文件中標註）

- `axis:=` 的實際編碼值。
- `SDT_*_L` 後綴的精確語意。
- `SymbolPrice` 作為數列使用時的可用性與預設值。

## [0.5.1] - 2026-09-24

### Fixed

- **`xs_lint` 把宣告名稱誤報為未知函數**（[#2](https://github.com/Benjamin-Teng/xs_helper/issues/2)）：`var: x(0)`、`input: p(5, "標籤")` 等宣告的名稱不再被當成函數呼叫；宣告初始值與 `inputkind:=Dict(...)` 裡的真實呼叫仍照常檢查。對官方 XScript_Preset 全量 1419 支腳本，誤報由 3814 個降為 0，且無新增警示；突變注入的拼錯呼叫全數抓到。
- **`xs_lint` 未寫完的宣告造成 O(n²) 掃描**：改為線性，16000 行約 0.01 秒。

### Added

- **GitHub Pages 新增「這份 skill 下了多少功夫」統計**：從開專案起累計的研讀語料、驗證掃描、消除誤報、評測、審查等數字，資料放在 `docs/effort-stats.json`，每次更新以追加增量的方式疊加（測試會檢查累計值＝增量加總）。
- **`AGENTS.md`**：給 Codex 等 agent 與貢獻者的專案指引，列出實測零寫入的驗證指令（唯讀沙箱的 review 也能實際跑測試）；README 新增「開發」段落指向它。

## [0.5.0] - 2026-09-23

### Added

- **GitHub Pages 新增 Shioaji Pro 安裝卡**：在 Codex 安裝卡之後說明「AI Agent 面板技能區貼上 `Benjamin-Teng/xs_helper` 後按安裝」。
- **`language.md` 新增 §9 關鍵字與保留字總表**：窮舉 xshelp「關鍵字」大分類 4 個 group 共 110 個名稱（忽略字 14、常數 8、流程控制 37、宣告 51），含 4 個保留字 `Bool` `Int` `Float` `Double`；§2 補命名限制（源自 PR #1，改為附一手來源的保守寫法，編譯器行為待查證）。
- **`xs_lint` 補收可呼叫的 xshelp 關鍵字**：`Dict` `DateRange` `SymbolPrice`（`inputkind:=` 的選項產生函數），避免誤報為未知 token；`checkbox` 等命名參數不會以呼叫形式出現，刻意不收；保留字 `Bool` `Int` `Float` `Double` 自白名單移除，呼叫形式改為警示。

### Fixed

- **`Bool` `Int` `Float` `Double` 誤列為「原生型別」**：xshelp 標為保留字（「目前並沒有任何作用」），已移出型別表並加註警示。
- **`TrueFalseSimpleVar` 更正為 `TrueFalseSimple`**：前者僅見於 vscode-xs grammar，xshelp 查無此名。

### Changed

- **頁面「目前最新版本」改為即時抓 GitHub Releases**（`releases/latest`），發版後不必再改 `index.html`；抓不到時保留「見 Releases」連結。

## [0.4.0] - 2026-08-26

### Fixed

- **第三方技能安裝器讀不到 reference**：Shioaji Pro 之類的 agent 產品安裝 GitHub skill 時，只用 Agent Skills 規範的固定目錄名 `references/` 建索引（實測其技能紀錄 `references: []`，agent 端顯示「可用參考文件：無」）。`skills/xs/reference/`（單數）改名為 **`references/`**，SKILL.md 連結同步更新。
- **範例攤平**：`references/examples/*.md` 改為 `references/example-*.md`，避免只索引單層的安裝器漏掉巢狀檔案。
- **frontmatter `description` 改單行純量**：原 `>-` block scalar 會被逐行硬切的解析器存成字面值 `">-"`，導致自動觸發描述消失。
- **marketplace entry 補 `version`**：部分安裝器只讀 marketplace entry 的版本，不讀 `plugin.json`；`.claude-plugin/marketplace.json` 補上 `version`，與兩份 manifest 同步為 `0.4.0`。

### Changed

- 新增 AC7（skill 目錄佈局規範）與對應 stdlib 測試；SPEC、架構圖、README 路徑同步更新。

## [0.3.0] - 2026-08-04

### Added

- **Codex 原生 plugin 支援**：新增 `.codex-plugin/plugin.json`、`.agents/plugins/marketplace.json` 與 `$xs` skill UI metadata；Claude Code 與 Codex 共用同一份 `skills/xs/`。
- **Codex 安裝**：`codex plugin marketplace add Benjamin-Teng/xs_helper` → `codex plugin add xs-helper@xs-tools`。
- **VS Code／Codex IDE 對話式安裝**：IDE extension 目前不支援完整 plugin；在對話框輸入 `$skill-installer 請從 https://github.com/Benjamin-Teng/xs_helper/tree/main/skills/xs 安裝 xs skill` 即可安裝目前功能等價的獨立 skill。
- **Codex CLI 對話介面**：註冊 marketplace 後啟動 `codex`，輸入 `/plugins` 並從 `xs-tools` 安裝 `xs-helper`。

### Changed

- **Claude Code 安裝維持相容**：`/plugin marketplace add Benjamin-Teng/xs_helper` → `/plugin install xs-helper@xs-tools` → `/reload-plugins`，並以 `/xs` 手動觸發。
- F3 fallback 改為平台中立的網頁查詢指示；README、GitHub Pages、SPEC 與架構文件加入雙平台說明。

## [0.2.0] - 2026-06-02

### Removed

- **`.xs` 編輯驗證 Hook**（`PostToolUse: Write|Edit` → `xs_lint.py`）：移除自動觸發的 hook。
  原因：hook 以 `python` 執行腳本，但目標使用者（XQ 全球贏家交易者，多為 Windows、非開發者）機器上常無 Python 或 `python` 不在 PATH；hook 掛 `Write|Edit` 不限副檔名，導致這些使用者**每次存檔都跳 PostToolUse 錯誤**，傷害遠大於離線 lint 的邊際價值。
  `scripts/xs_lint.py`（604 token 啟發式檢查）保留為獨立腳本，供 benchmark 幻覺掃描與手動檢查使用，僅不再自動掛載。

## [0.1.1] - 2026-05-31

reference 校正與新手友善文件；新增對外量化報表（GitHub Pages）。

### Fixed

- **`fields.md` / `builtin-functions.md`** — 補正欄位/函數命名規則（經官方 xshelp 一手查證）：
  - 欄位/資訊函數家族（`GetField` / `GetSymbolField` / `GetSymbolInfo` / `GetQuote` + `*Date`/`Check*`/`IsSupport*` 變體）欄位名**中文或英文皆可**，立為全家族通則（先前 reference 僅示中文，易誤導偏好中文）。
  - 反例標注：`GetInfo` 只吃固定英文關鍵字、`GetSymbolGroup` 清單類型用中文名。
  - `CallFunction` 標 `⚠️ 版本相關`：自 **v6.20** 起函數可用中文名，且中文名函數須透過 `CallFunction` 呼叫；並立「版本分水嶺以 `vX.XX` 標注」之 reference 慣例。

### Added

- **量化助益報表**（`docs/index.html`，GitHub Pages）：以 skill-creator 評測流程跑 8 個真實 XS 任務（載 skill vs baseline），呈現通過率、幻覺防護、腳本類型標記等差距。
- **README 新手安裝指引** — 完全不會寫程式也能照著裝。

## [0.1.0] - 2026-05-31

首個正式發行版本，plugin 達可散佈狀態。

### Added

- **`/xs` Skill** — XS 專家模式：判定腳本類型 → 載入對應 reference → 產出 XS 程式碼或規範解說，含官方文件 F3 fallback 指示與硬邊界。
- **內建 XS Reference**（蒸餾自 XQ 官方範例庫與說明站）：
  - `language.md` — grammar 五類 token × Preset 真實語法校對，`intraBarPersist` 列一級概念。
  - `system-functions.md` — Preset 224 個 sysfnc × 官方 14 分類。
  - `builtin-functions.md` — xshelp 8 分類內建函數。
  - `fields.md` — 報價 `Q*` / 資料 `T*` / 選股 `F*` 三類欄位，× XQStrategy `GetField` 交叉驗證。
  - `script-types.md` + `examples/*.md` ×5 — 五類 `{@type:}` 腳本結構/觸發模型/邊界 + 各一份精選範例。
- **`.xs` 編輯驗證 Hook**（`PostToolUse: Write|Edit` → `xs_lint.py`）：對照 604 個 token（grammar 2023 快照 ∪ Preset 215 sysfnc ∪ xshelp 8 群組 bif）的啟發式檢查，對未收錄函數與明顯結構問題提出非阻斷式警示。
- **散佈基礎建設**：`.claude-plugin/marketplace.json`（marketplace `xs-tools`）、`plugin.json` 起 semver `0.1.0`、MIT LICENSE。

[Unreleased]: https://github.com/Benjamin-Teng/xs_helper/compare/v0.7.1...HEAD
[0.7.1]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.7.1
[0.7.0]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.7.0
[0.6.0]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.6.0
[0.5.1]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.5.1
[0.5.0]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.5.0
[0.4.0]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.4.0
[0.3.0]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.3.0
[0.2.0]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.2.0
[0.1.1]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.1.1
[0.1.0]: https://github.com/Benjamin-Teng/xs_helper/releases/tag/v0.1.0

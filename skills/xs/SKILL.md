---
name: xs
description: "XScript (XS) 專家模式 — 依 XQ 全球贏家自行開發的 XScript 語言規範，協助使用者撰寫或修改自動交易、函數、指標、選股、警示這五類 XS 腳本，並回答「某個 XS 函數 / 欄位 / 關鍵字怎麼用」。當對話出現以下任一情境時使用本 skill：提到 XS、XScript、XQ、全球贏家、.xs 檔；要寫選股條件 / 自動交易腳本 / 技術指標腳本 / 警示條件；問到 XS 的函數、欄位、關鍵字、語法；出現 SetPosition、GetField、Plot、ret=1、洗價、intraBarPersist、{@type:} 等 XS 專屬語彙。"
---

# XS 專家模式

> reference 已全數蒸餾完成（`language` / `builtin-functions` / `system-functions` / `fields` /
> `script-types` + `example-*` ×5）。**優先用內建 reference 作答**；僅 reference 未涵蓋的冷門
> 函數 / 欄位才走 F3 線上查證。任何情況都不得憑記憶杜撰不存在的 token。

依 XQ 全球贏家的 **XScript（XS）** 規範作答。XS 是券商專屬 DSL，**不得**用你對其他語言的直覺臆測函數名或欄位名——只用 reference 收錄、或經 F3 線上查證確認存在的 token。

## 工作流程

1. **判定腳本類型**（5 類，對應原始碼 `{@type:}` 標記）：

   | 類型 | `{@type:}` | 特徵 |
   |------|-----------|------|
   | 自動交易 | `autotrade` | 用 `SetPosition` 下單；需控管第一次洗價；`Alert()` 屬此類 |
   | 函數 | `function` / `function_bool` / `function_string` | 被呼叫才執行；回傳數值 / 布林 / 字串 |
   | 指標 | `indicator` | `Plot` 畫線 |
   | 選股 | `filter` | `ret=1` 表入選；`GetField("中文欄位")` |
   | 警示 | `sensor` | `ret=1` 表觸發（**非 `Alert()`**）；靠 XQ 警示設定去重 |

   類型不明確時**反問**，不要猜。選股情境再問目標市場（台股/陸股/港股/美股），影響可用欄位。

2. **載入對應 reference**（依需求只讀需要的檔，避免一次全載）：
   - [language.md](references/language.md) — 關鍵字、流程控制、運算子、內建變數
   - [builtin-functions.md](references/builtin-functions.md) — 內建函數（bif）
   - [system-functions.md](references/system-functions.md) — 系統函數（sysfnc）
   - [fields.md](references/fields.md) — 報價 / 資料 / 選股 三類欄位
   - [script-types.md](references/script-types.md) — 5 類結構與可用 / 禁用函數邊界
   - [example-auto-trade.md](references/example-auto-trade.md) / [example-function.md](references/example-function.md) / [example-indicator.md](references/example-indicator.md) / [example-screening.md](references/example-screening.md) / [example-alert.md](references/example-alert.md) — 每類型一份精選範例
   - [xshelp-index.md](references/xshelp-index.md) — xshelp 全站名稱索引（只收名稱、別名與分組）；用搜尋確認某名稱是否存在，不要整份讀入

3. **產出**：
   - **腳本生成**：可直接貼回 XQ Script Editor 的 XS 程式碼，開頭帶正確 `{@type:}`，附簡短說明用到哪些函數 / 欄位。
   - **規範問答**：函數 / 欄位的官方定義（簽名、參數、回傳）＋ 一個最小可用範例。

## F3 Fallback（冷門查詢）

reference 未涵蓋的函數 / 欄位，依序三步：

1. 在 [xshelp-index.md](references/xshelp-index.md) 搜尋該名稱（不分大小寫，例如官方範例 `GetSymbolInfo("exchange")`、索引寫 `Exchange`），確認是否存在與所屬分組代碼。**依出現位置決定查哪一段**：
   - 函數呼叫、關鍵字、宣告（例如 `AvgPrice(...)`）：只認名稱段的條目。
   - 欄位名字串與 `q_` 變數：先依呼叫的函數限定欄位大類——`GetField`／`GetSymbolField` 等讀資料欄位（`T*`）與選股欄位（`F*`），`GetQuote` 與 `q_` 讀報價欄位（`Q*`），`GetSymbolInfo` 讀屬性欄位（`SYMBOLINFO`）；報價、資料、選股欄位可用於哪些腳本類型，依 [fields.md](references/fields.md) 第 1 點的腳本邊界表再篩一次。再在剩下的大類內先找名稱段的本名、後找檔末「別名對照」段。別名只收欄位條目，是英文名、中文短名或舊名，例如 `GetField("AvgPrice")` 是欄位 `均價`、`GetField("最新股本")` 是 `股本(億)`；`GetField("發行張數")` 是選股欄位 `發行張數(萬張)` 的別名，`GetSymbolInfo("發行張數")` 才是屬性欄位本名。`q_` 開頭的別名直接寫成變數（例如 `q_Last`）；`GetQuote` 的字串參數用報價欄位本名。命中別名時，後續步驟改用它對應的本名。
   - 一個別名對到多個本名時：寫新程式一律改用本名；解讀既有程式時先依腳本類型縮小到可用的欄位大類，仍有多個候選就列出各候選本名與單位差異，說明無法從程式判定是哪一個。

   **名稱與別名都查不到，才算查無、不得使用**。
2. 用目前環境可用的網頁查詢或瀏覽工具取 `https://xshelp.xq.com.tw/XSHelp/rest?a=<本名>` 的 JSON；**中文名稱必須 URL-encode**，未編碼直接送出中文字會查無結果。`name` 與查詢名稱**完全相符**的可能不只一筆（同名可分屬多個分組，例如「內盤量」同時是報價欄位／資料欄位／選股欄位），此時依步驟 1 索引中查到的分組代碼、或目前腳本類型（`Q*`=報價欄位、`T*`=資料欄位、`F*`=選股欄位）比對 `Description` 欄位，挑出對應那一筆，讀 `desc`（語法）與 `fulldesc`（說明）。條目頁內文由 JS 渲染，直接抓 HTML 通常只剩摘要，故用 `rest?a=` 而非頁面 HTML。
3. 回覆標明「此為線上查詢結果」，並附條目頁連結 `https://xshelp.xq.com.tw/XSHelp/?HelpName=<本名>&group=<分組代碼>`（中文名需 URL-encode）。

查無此函數 → 明確告知「查無，可能版本差異或拼寫」，**不杜撰**。

## XQ 編譯器相容性（實編回饋）

> 此節**不是 xshelp 官方定義**，只記錄部分 XQ 版本的實編行為；官方函數語意仍以
> reference 與 F3 查證為準。

- 呼叫 `LinearReg` 時，使用完整七參數形式：

<!-- markdownlint-disable MD013 -->
```xs
{@type:indicator}
input: Length(20);
variable: status(0), outSlopeValue(0), outAngleValue(0), outIntercept(0), outPrediction(0);
status = LinearReg(Close, Length, 0, outSlopeValue, outAngleValue, outIntercept, outPrediction);
```
<!-- markdownlint-enable MD013 -->

- 輸出變數避免獨立命名為 `slope` 或 `angle`。部分編譯器會將它們解析為保留
  token，連鎖出現「不支援 slope 語法」、「Angle 需要 2 個參數」與 `LinearReg`
  參數數量錯誤；可使用 `bigLrSlopeValue`、`bigLrAngleValue` 等具體名稱。此現象
  不代表所有 XQ 版本或官方 XS 規範。
- 只有使用者明確要求「交由 XQ 保護」時，才省略額外的頻率、input 合法性、暖機、
  OHLC、除零及 `LinearReg` status `if` 防護；這不是一般預設規則。

## 硬邊界（不得逾越）

- 不執行 / 回測 XS；只生成與解說。
- 不臆測不存在的函數 / 欄位。
- 不連 XQ 帳號、不下單、不取即時報價。

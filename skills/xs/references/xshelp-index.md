# xshelp 名稱索引

> 由 xshelp 官方站索引 API 產生（2026-10-11，共 1621 筆，另收 1120 組別名對照），只收名稱、別名與分組，不含官方說明內容。
> **用法：用搜尋找名稱，不要整份讀入。** 名稱與別名都不在本檔＝xshelp 查無，不得使用。
> 檔末「別名對照」格式為 `別名` → `本名`（分組代碼），只收欄位條目：英文名、中文短名、舊名與報價欄位的 `q_` 變數名。函數呼叫只認名稱段，欄位名字串才查別名，且先依欄位函數限定大類（例如 `GetField` 讀資料／選股欄位、`GetSymbolInfo` 讀屬性欄位）；一個別名對到多個本名時，寫程式改用本名。完整查找規則見 skill 的 SKILL.md「F3 Fallback」步驟 1。
> 確認存在後，語法與說明用 `https://xshelp.xq.com.tw/XSHelp/rest?a=<名稱>` 取回 JSON（**中文名稱需先 URL-encode**，未編碼查無結果）；`name` 完全相符者可能不只一筆（同名分屬多個分組），依分組代碼（`Description`）比對目前所需的大類挑出正確那筆，讀 `desc`（語法）與 `fulldesc`（說明）；
> 給使用者的連結用 `https://xshelp.xq.com.tw/XSHelp/?HelpName=<名稱>&group=<分組代碼>`（中文名需 URL-encode）。
> 重生：`python -B scripts/xshelp_mirror.py fetch` 後 `python -B scripts/xshelp_mirror.py index`。

## 流程控制（37）

### CONTROLFLOW 流程控制（37）

`Above` · `And` · `Begin` · `Below` · `break` · `case` · `Cross` · `Cross Above` · `Cross Below` · `Cross Over` · `Cross Under` · `Crosses` · `Crosses Above` · `Crosses Below` · `Crosses Over` · `Crosses Under` · `default` · `DownTo` · `Else` · `End` · `False` · `For` · `If` · `Not` · `once` · `Or` · `Over` · `repeat` · `return` · `switch` · `Then` · `To` · `True` · `Under` · `until` · `While` · `Xor`

## 宣告（51）

### DECLARATION 宣告（51）

`Adjusted` · `Array` · `Arrays` · `Asc` · `axis` · `Bool` · `checkbox` · `daterange` · `Default` · `Desc` · `dict` · `Double` · `Float` · `Group` · `Input` · `inputkind` · `Inputs` · `Int` · `IntraBarPersist` · `Numeric` · `NumericArray` · `NumericArrayRef` · `NumericRef` · `NumericSeries` · `NumericSimple` · `order` · `param` · `quickedit` · `Rank` · `Ret` · `RetMsg` · `RetSound` · `RetVal` · `String` · `StringArray` · `StringArrayRef` · `StringRef` · `StringSeries` · `StringSimple` · `SymbolGroup` · `symbolprice` · `TrueFalse` · `TrueFalseArray` · `TrueFalseArrayRef` · `TrueFalseRef` · `TrueFalseSeries` · `TrueFalseSimple` · `Var` · `Variable` · `Variables` · `Vars`

## 常數（8）

### CONSTANT 常數（8）

`Friday` · `Monday` · `PI` · `Saturday` · `Sunday` · `Thursday` · `Tuesday` · `Wednesday`

## 忽略字（14）

### SKIPWORD 忽略字（14）

`A` · `An` · `At` · `Based` · `By` · `Does` · `From` · `Is` · `Of` · `On` · `Place` · `Than` · `The` · `Was`

## 內建函數（220）

### ARRAYFUNC 陣列函數（9）

`Array_Compare` · `Array_Copy` · `Array_GetMaxIndex` · `Array_GetType` · `Array_SetMaxIndex` · `Array_SetValRange` · `Array_Sort` · `Array_Sort2d` · `Array_Sum`

### DATEFUNC 日期函數（16）

`CurrentDate` · `DateAdd` · `DateDiff` · `DateToJulian` · `DateToString` · `DateValue` · `DayOfMonth` · `DayOfWeek` · `EncodeDate` · `FormatDate` · `JulianToDate` · `Month` · `StringToDate` · `WeekOfMonth` · `WeekOfYear` · `Year`

### FIELDFUNC 欄位函數（17）

`CheckField` · `CheckSymbolField` · `GetField` · `GetFieldDate` · `GetfieldFiscalQ` · `GetfieldFiscalY` · `GetFieldPublishDate` · `GetQuote` · `GetSymbolField` · `GetSymbolFieldDate` · `GetSymbolFieldTime` · `GetSymbolInfo` · `IsSupportField` · `IsSupportSymbolField` · `Symbol` · `SymbolName` · `UserID`

### GENERALFUNC 一般函數（47）

`BarAdjusted` · `BarFreq` · `BarInterval` · `CallFunction` · `CurrentBar` · `DataAlign` · `ExecOffset` · `File` · `GetBackBar` · `GetBarBack` · `GetBarOffset` · `GetFieldStartOffset` · `GetFirstBarDate` · `GetInfo` · `GetSymbolFieldStartOffset` · `GetSymbolGroup` · `GetTBMode` · `GetTotalBar` · `GroupSize` · `IsFirstCall` · `IsLastBar` · `IsSessionFirstBar` · `IsSessionLastBar` · `MaxBarsBack` · `NoPlot` · `OutputField` · `Playsound` · `Plot` · `PlotFill` · `PlotK` · `PlotLine` · `Print` · `RaiseRunTimeError` · `SetAlign` · `SetBackBar` · `SetBarBack` · `SetBarFreq` · `SetBarMode` · `SetFirstBarDate` · `SetInputName` · `SetOutputName` · `SetPlotLabel` · `SetRemoveOutlier` · `SetTBMode` · `SetTotalBar` · `SymbolExchange` · `SymbolType`

### NUMBERFUNC 數學函數（37）

`AbsValue` · `ArcCosine` · `ArcSine` · `ArcTangent` · `AvgList` · `Ceiling` · `Combination` · `Cos` · `Cosine` · `CoTangent` · `ExpValue` · `Factorial` · `Floor` · `FracPortion` · `IntPortion` · `Log` · `MaxList` · `MaxList2` · `MinList` · `MinList2` · `Mod` · `Neg` · `NthMaxList` · `NthMinList` · `Permutation` · `Pos` · `Power` · `Random` · `Round` · `Sign` · `Sin` · `Sine` · `Square` · `SquareRoot` · `SumList` · `Tan` · `Tangent`

### SDTFUNC SDT函數（38）

`SDT_Average` · `SDT_Average_L` · `SDT_GetKeys` · `SDT_GetKeys_L` · `SDT_GetString` · `SDT_GetString_L` · `SDT_GetValue` · `SDT_GetValue_L` · `SDT_HasKey` · `SDT_HasKey_L` · `SDT_Max` · `SDT_Max_L` · `SDT_Median` · `SDT_Median_L` · `SDT_Min` · `SDT_Min_L` · `SDT_RemoveAll` · `SDT_RemoveAll_L` · `SDT_RemoveKey` · `SDT_RemoveKey_L` · `SDT_SetColumnName` · `SDT_SetColumnName_L` · `SDT_SetString` · `SDT_SetString_L` · `SDT_SetStringIf` · `SDT_SetStringIf_L` · `SDT_SetValue` · `SDT_SetValue_L` · `SDT_SetValueIf` · `SDT_SetValueIf_L` · `SDT_Sort` · `SDT_Sort_L` · `SDT_SortKey` · `SDT_SortKey_L` · `SDT_SortString` · `SDT_SortString_L` · `SDT_Sum` · `SDT_Sum_L`

### STRINGFUNC 字串函數（15）

`InStr` · `LeftStr` · `LowerStr` · `MidStr` · `NumToStr` · `RightStr` · `StrCompare` · `StrEndWith` · `StrLen` · `StrSplit` · `StrStartWith` · `StrToNum` · `StrTrim` · `Text` · `UpperStr`

### TIMEFUNC 時間函數（13）

`CurrentTime` · `CurrentTimeMS` · `EncodeTime` · `FormatTime` · `Hour` · `MilliSecond` · `Minute` · `Second` · `StringToTime` · `TimeAdd` · `TimeDiff` · `TimeToString` · `TimeValue`

### TRANSACTIONFUNC 交易函數（28）

`AddSpread` · `Alert` · `Buy` · `CancelAllOrders` · `Cover` · `DefaultBuyPrice` · `DefaultSellPrice` · `Filled` · `FilledAtBroker` · `FilledAvgPrice` · `FilledEntryDate` · `FilledEntryTime` · `FilledEntryTimeMS` · `FilledRecordBS` · `FilledRecordCount` · `FilledRecordDate` · `FilledRecordIsRealtime` · `FilledRecordPrice` · `FilledRecordQty` · `FilledRecordTime` · `FilledRecordTimeMS` · `IsListedSymbol` · `IsMarketPrice` · `Market` · `Position` · `Sell` · `SetPosition` · `Short`

## 系統函數（267）

### ARRAYSYSFUNC Array函數（4）

`ArrayLinearRegSlope` · `ArrayMASeries` · `ArraySeries` · `ArrayXDaySeries`

### DATERELFUNC 日期相關（10）

`angleprice` · `BarsLast` · `DaysToExpiration` · `DownTrend` · `formatMQY` · `GetLastTradeDate` · `LastDayOfMonth` · `NDaysAngle` · `NthDayofMonth` · `UpTrend`

### FREQUENCYFUNC 跨頻率（29）

`xf_CrossOver` · `xf_CrossUnder` · `xf_DirectionMovement` · `xf_EMA` · `xf_GetBoolean` · `xf_GetCurrentBar` · `xf_GetDTValue` · `xf_GetValue` · `xf_MACD` · `xf_PercentR` · `xf_RSI` · `xf_Stochastic` · `xf_WeightedClose` · `xf_XAverage` · `xfMin_CrossOver` · `xfMin_CrossUnder` · `xfMin_DirectionMovement` · `xfMin_EMA` · `xfMin_GetBoolean` · `xfMin_GetCurrentBar` · `xfMin_GetDTValue` · `xfMin_GetValue` · `xfMin_MACD` · `xfmin_MTM` · `xfMin_PercentR` · `xfMin_RSI` · `xfMin_Stochastic` · `xfMin_WeightedClose` · `xfMin_XAverage`

### FUTUREFUNC 期權相關（12）

`blackscholesmodel` · `BSDelta` · `BSGamma` · `BSPrice` · `BSTheta` · `BSVega` · `DaysToExpirationTF` · `HVolatility` · `IsXLOrder` · `IsXOrder` · `IVolatility` · `NORMSDIST`

### LOGICFUNC 邏輯判斷（13）

`AverageIF` · `CountIf` · `CountIfARow` · `CrossOver` · `CrossUnder` · `DateTime` · `Filter` · `GetBarOffsetForYears` · `IFF` · `SummationIf` · `TrueAll` · `TrueAny` · `TrueCount`

### PRICECULFUNC 價格計算（13）

`Average` · `AvgDeviation` · `DwLimit` · `EMA` · `Range` · `RateOfChange` · `SimpleHighestBar` · `SimpleLowestBar` · `Summation` · `TrueRange` · `UpLimit` · `WMA` · `XAverage`

### PRICEGETFUNC 價格取得（33）

`AvgPrice` · `CloseD` · `CloseH` · `CloseM` · `CloseQ` · `CloseW` · `CloseY` · `FastHighest` · `FastLowest` · `HighD` · `Highest` · `HighH` · `HighM` · `HighQ` · `HighW` · `HighY` · `LowD` · `Lowest` · `LowH` · `LowM` · `LowQ` · `LowW` · `LowY` · `OpenD` · `OpenH` · `OpenM` · `OpenQ` · `OpenW` · `OpenY` · `TrueHigh` · `TrueLow` · `TypicalPrice` · `WeightedClose`

### PRICERELFUNC 價格關係（25）

`Extremes` · `ExtremesArray` · `FastHighestBar` · `FastLowestBar` · `HighDays` · `HighestArray` · `HighestBar` · `LowDays` · `LowestArray` · `LowestBar` · `MoM` · `NthExtremes` · `NthExtremesArray` · `NthHighest` · `NthHighestArray` · `NthHighestBar` · `NthLowest` · `NthLowestArray` · `NthLowestBar` · `OHLCPeriodsAgo` · `QoQ` · `ReadTicks` · `SimpleHighest` · `SimpleLowest` · `YoY`

### QUANTFACTOR 量化因子（51）

`10日內破低次數` · `10日內跌幅超過5%天數` · `120日賣出動能(Kiosotto)` · `150日買進動能(Kiosotto)` · `20日內破低次數` · `52週動能` · `52週動能_最高價` · `Andean Oscillator多頭(20)` · `Andean Oscillator空頭(120)` · `ATR_10日` · `calmar_ratio_250d` · `dd_ma_250d` · `Empty_line指標_20d` · `OBV MACD_OSC柱狀體` · `P_CFV` · `QMJ_safe` · `ROA_P` · `ROA_PB` · `ROE_P` · `ROE_PB` · `ROS_P` · `StochRSI_K` · `Wave Smoother` · `YZVolatility(14)` · `中單5日買賣超金額` · `主力10日內買超天數` · `主力20日籌碼區間買超賣超比` · `人氣指標AR_250` · `企業價值EV` · `借券賣出餘額張數` · `價量動能_20日` · `外資10日內賣超天數` · `外資10日買張佔股本比` · `大單20日買賣超金額` · `小單20日買賣超金額` · `最高價均價幅度` · `本益比5日變異` · `法人10日內賣超天數` · `流動性因子(成交值)` · `海龜20日潛在波動性` · `特大單5日買賣超金額` · `築底指標(ZDZB)` · `綜十10日內買超天數` · `股價毛利比_3` · `股價營利比_12` · `股價營收比_3` · `自由現金流量_P` · `自自20日內買超天數` · `自自20日籌碼區間買超賣超比` · `跌破5年線` · `高低動能_5日`

### STATSFUNC 統計分析（6）

`CoefficientR` · `Correlation` · `Covariance` · `RSquare` · `StandardDev` · `VariancePS`

### TECHINDEXFUNC 技術指標（53）

`ACC` · `ADI` · `ADO` · `AR` · `ATR` · `Bias` · `BiasDiff` · `BollingerBand` · `BollingerBandWidth` · `BR` · `CCI` · `CommodityChannel` · `D_Value` · `DIF` · `DirectionMovement` · `DMO` · `DPO` · `EMP` · `ERC` · `HL_Osc` · `K_Value` · `KeltnerLB` · `KeltnerMA` · `KeltnerUB` · `KO成交量擺盪指標` · `KST確認指標` · `MA_Osc` · `MACD` · `MAM` · `MI` · `MO` · `Momentum` · `MTM` · `MTM_MA` · `PercentB` · `PercentR` · `PSY` · `Q指標` · `RC` · `RSI` · `RSV` · `SAR` · `Stochastic` · `TechScore` · `TRIX` · `TurnOverRate` · `VA` · `VAO` · `VHF` · `VPT` · `VR` · `VVA` · `WAD`

### TRANSACTIONRELFUNC 交易相關（2）

`calcvwapdistribution` · `EnterMarketCloseTime`

### TRENDFUNC 趨勢分析（12）

`Angle` · `LinearReg` · `LinearRegAngle` · `LinearRegSlope` · `SwingHigh` · `SwingHighBar` · `SwingLow` · `SwingLowBar` · `TimeSeriesForecast` · `TSELSindex` · `TSEMFI` · `UpShadow`

### VOLUMERELFUNC 量能相關（4）

`DiffBidAskVolumeLxL` · `DiffBidAskVolumeXL` · `DiffTradeVolumeAtAskBid` · `DiffUpDownVolume`

## 報價欄位（131）

### QBASIC 基本（4）

`最小交易股數` · `發行股數` · `總市值(億)` · `股本(億)`

### QFINANCE 財務（10）

`每股淨值` · `每股營收` · `每股盈餘` · `毛利率` · `營收年增率` · `營收月份` · `營收期增率` · `營益率` · `股東權益報酬率` · `財報期別`

### QFIVE 五檔統計（26）

`委比` · `委買` · `委買1` · `委買2` · `委買3` · `委買4` · `委買5` · `委買賣差` · `委賣` · `委賣1` · `委賣2` · `委賣3` · `委賣4` · `委賣5` · `總委買` · `總委賣` · `買進1` · `買進2` · `買進3` · `買進4` · `買進5` · `賣出1` · `賣出2` · `賣出3` · `賣出4` · `賣出5`

### QMARKET 市場統計（4）

`上漲家數` · `下跌家數` · `漲停家數` · `跌停家數`

### QOFTEN 常用（12）

`估計量` · `參考價` · `單量` · `成交` · `成交時間` · `昨量` · `最低(日)` · `最高(日)` · `總量(日)` · `買進` · `賣出` · `開盤(日)`

### QOPTION 期權（28）

`Delta` · `Gamma` · `RHO` · `Theta` · `Vega` · `價內外百分比` · `內含值` · `到期日` · `剩餘交易日` · `剩餘日` · `執行比例` · `履約價` · `損益兩平` · `時間價值` · `最後交易日` · `有效槓桿` · `標的價格` · `標的漲跌` · `標的漲跌幅` · `波動率` · `波動率差額` · `溢價率百分比` · `獲利率百分比` · `理論價` · `買賣權成交量比率` · `買賣權未平倉量比率` · `買進隱含波動率` · `賣出隱含波動率`

### QPRICE 價格（18）

`一年前收盤價` · `一月前收盤價` · `一週前收盤價` · `三月前收盤價` · `價差` · `內外盤` · `前一價` · `前三價` · `前二價` · `前四價` · `去年收盤價` · `均價` · `基差` · `振幅` · `漲停價` · `漲跌幅` · `買賣價差百分比` · `跌停價`

### QUOTE 報價欄位（6）

`撮合狀態` · `暫緩撮合狀態` · `試搓成交價` · `試搓成交日期` · `試搓成交時間` · `試搓成交量`

### QVOLUME 量能（23）

`內盤量` · `外盤量` · `委買均` · `委賣均` · `成交均量` · `成交比重` · `成交金額(元)` · `累委買筆` · `累委賣筆` · `累成交筆` · `累計委買` · `累計委賣` · `累計成交` · `累買成筆` · `累賣成筆` · `總成交次數` · `量比` · `開盤委買` · `開盤委賣` · `開盤買均` · `開盤買筆` · `開盤賣均` · `開盤賣筆`

## 資料欄位（363）

### TA 資料欄位（5）

`撮合群組` · `累計每股盈餘(發佈值)` · `累計淨利(發佈值)` · `買賣現沖` · `轉換價格`

### TBASIC 基本（9）

`投資建議評級` · `月營收` · `本益比` · `殖利率` · `發行張數(張)` · `總市值(元)` · `股本(億)` · `股本(元)` · `財報股本(億)`

### TCHIP 籌碼（156）

`CB剩餘張數` · `主力成本` · `主力持股` · `主力累計買賣超金額` · `主力買張` · `主力買賣超張數` · `主力買進金額` · `主力賣出金額` · `主力賣張` · `主動性交易比重` · `主動買力` · `主動賣力` · `借券張數` · `借券賣出張數` · `借券賣出還券張數` · `借券賣出餘額張數` · `借券餘額張數` · `內部人持股` · `內部人持股張數` · `內部人持股比例` · `內部人持股異動` · `分公司交易家數` · `分公司淨買超金額家數` · `分公司淨賣超金額家數` · `分公司買進家數` · `分公司賣出家數` · `券資比` · `吉尼係數` · `地緣券商買賣超張數` · `外資成本` · `外資持股` · `外資持股比例` · `外資買張` · `外資買賣超` · `外資買賣超張數` · `外資買賣超金額` · `外資買進金額` · `外資賣出金額` · `外資賣張` · `大戶持股人數` · `大戶持股張數` · `大戶持股比例` · `官股券商累計買賣超金額` · `官股券商買賣超張數` · `官股券商買進金額` · `官股券商賣出金額` · `實戶買張` · `實戶買賣超張數` · `實戶賣張` · `實質買盤比` · `實質賣盤比` · `市場總分點數` · `庫藏股實際買回張數` · `庫藏股申請家數` · `庫藏股申請總市值` · `庫藏股預計買回張數` · `投信成本` · `投信持股` · `投信持股比例` · `投信買張` · `投信買賣超` · `投信買賣超張數` · `投信買賣超金額` · `投信買進金額` · `投信賣出金額` · `投信賣張` · `控盤者成本線` · `控盤者買張` · `控盤者買賣超張數` · `控盤者賣張` · `收集派發指標` · `散戶持股人數` · `散戶持股張數` · `散戶持股比例` · `散戶買張` · `散戶買賣超張數` · `散戶賣張` · `新產能預計量產日期` · `機構持股` · `機構持股比重` · `法人持股` · `法人持股比例` · `法人買張` · `法人買賣超` · `法人買賣超張數` · `法人買賣超金額` · `法人買進比重` · `法人買進金額` · `法人賣出比重` · `法人賣出金額` · `法人賣張` · `現券償還張數` · `現增比率` · `現增金額` · `現股當沖張數` · `現股當沖買進金額` · `現股當沖賣出金額` · `現金償還張數` · `申報人數` · `申報家數` · `申報總市值` · `當日沖銷張數` · `綜合前十大券商累計買賣超金額` · `綜合前十大券商買賣超張數` · `綜合前十大券商買進金額` · `綜合前十大券商賣出金額` · `總持股人數` · `自營商成本` · `自營商持股` · `自營商持股比例` · `自營商自行買賣買張` · `自營商自行買賣買賣超` · `自營商自行買賣買賣超金額` · `自營商自行買賣買進金額` · `自營商自行買賣賣出金額` · `自營商自行買賣賣張` · `自營商買張` · `自營商買賣超` · `自營商買賣超張數` · `自營商買賣超金額` · `自營商買進金額` · `自營商賣出金額` · `自營商賣張` · `自營商避險買張` · `自營商避險買賣超` · `自營商避險買賣超金額` · `自營商避險買進金額` · `自營商避險賣出金額` · `自營商避險賣張` · `董監持股佔股本比例` · `董監質設比例` · `融券使用率` · `融券增減張數` · `融券買進張數` · `融券賣出張數` · `融券餘額張數` · `融資使用率` · `融資增減` · `融資增減張數` · `融資增減金額` · `融資維持率` · `融資買進張數` · `融資買進金額` · `融資賣出張數` · `融資賣出金額` · `融資餘額` · `融資餘額張數` · `融資餘額金額` · `買家數` · `買進公司家數` · `資券互抵張數` · `賣出公司家數` · `賣家數` · `還券張數` · `關聯券商買賣超張數` · `關鍵券商買賣超張數`

### TEVENT 事件（29）

`停止轉換結束日` · `停止轉換起始日` · `庫藏股結束日期` · `庫藏股開始日期` · `新股上市日` · `最後交易日` · `最後過戶日期` · `法說會日期` · `減資新股上市日` · `減資日期` · `減資最後過戶日` · `減資比例` · `現增價格` · `現增新股上市日` · `現增最後過戶日` · `現增繳款日期` · `股東會日期` · `處置結束日期` · `處置開始日期` · `融券最後回補日` · `除息值` · `除息年度` · `除息日期` · `除權值` · `除權年度` · `除權息值` · `除權息年度` · `除權息日期` · `除權日期`

### TMARKET 市場統計（18）

`TW50KD多空家數` · `TW50MTM多空家數` · `TW50上昇趨勢家數` · `TW50價格上漲家數` · `TW50創新低家數` · `TW50創新高家數` · `TW50均線多空家數` · `TW50大單成交次數` · `TW50大單買進金額` · `TW50大戶買賣力` · `TW50紅K家數` · `上漲家數` · `下跌家數` · `內盤家數` · `外盤家數` · `漲停家數` · `跌停家數` · `騰落指標`

### TOFTEN 常用（17）

`估計量` · `內盤量` · `參考價` · `均價` · `外盤量` · `成交量` · `成交金額(元)` · `收盤價` · `日期` · `時間` · `最低價` · `最高價` · `漲停價` · `買入價` · `賣出價` · `跌停價` · `開盤價`

### TOPTION 期權（61）

`Delta` · `Gamma` · `RHO` · `Theta` · `Vega` · `三大法人交易買口` · `三大法人交易買進金額` · `三大法人交易賣出金額` · `三大法人交易賣口` · `三大法人買方未平倉` · `三大法人買方未平倉金額` · `三大法人賣方未平倉` · `三大法人賣方未平倉金額` · `五大交易人未沖銷買口` · `五大交易人未沖銷賣口` · `五大法人未沖銷買口` · `五大法人未沖銷賣口` · `估計除息點數` · `內含值` · `十大交易人未沖銷買口` · `十大交易人未沖銷賣口` · `十大法人未沖銷買口` · `十大法人未沖銷賣口` · `原始保證金` · `外資交易買口` · `外資交易買進金額` · `外資交易賣出金額` · `外資交易賣口` · `外資買方未平倉口數` · `外資買方未平倉金額` · `外資賣方未平倉口數` · `外資賣方未平倉金額` · `投信交易買口` · `投信交易買進金額` · `投信交易賣出金額` · `投信交易賣口` · `投信買方未平倉口數` · `投信買方未平倉金額` · `投信賣方未平倉口數` · `投信賣方未平倉金額` · `時間價值` · `未平倉` · `波動性指數` · `波動率` · `理論價` · `維持保證金` · `自營商交易買口` · `自營商交易買進金額` · `自營商交易賣出金額` · `自營商交易賣口` · `自營商買方未平倉口數` · `自營商買方未平倉金額` · `自營商賣方未平倉口數` · `自營商賣方未平倉金額` · `買權成交量` · `買權未平倉量` · `買賣權成交量比率` · `買賣權未平倉量比率` · `賣權成交量` · `賣權未平倉量` · `隱含波動率`

### TPRICE 價格（4）

`內外盤` · `基差` · `強弱指標` · `投資建議目標價`

### TVOLUME 量能（64）

`GDP比例` · `上漲量` · `下跌量` · `內盤均量` · `內盤成交次數` · `外盤均量` · `外盤成交次數` · `委買均` · `委賣均` · `成交均量` · `新聞正向分數` · `新聞聲量分數` · `新聞負向分數` · `漲停委買數量` · `漲停委買筆數` · `漲停委賣數量` · `漲停委賣筆數` · `當日序號` · `盤中整股成交量` · `盤中零股成交量` · `盤後量` · `累委買筆` · `累委賣筆` · `累成交筆` · `累計委買` · `累計委賣` · `累計成交` · `累買成筆` · `累賣成筆` · `總成交次數` · `買進中單成交次數` · `買進中單量` · `買進中單金額` · `買進大單成交次數` · `買進大單量` · `買進大單金額` · `買進小單成交次數` · `買進小單量` · `買進小單金額` · `買進特大單成交次數` · `買進特大單量` · `買進特大單金額` · `資金流向` · `賣出中單成交次數` · `賣出中單量` · `賣出中單金額` · `賣出大單成交次數` · `賣出大單量` · `賣出大單金額` · `賣出小單成交次數` · `賣出小單量` · `賣出小單金額` · `賣出特大單成交次數` · `賣出特大單量` · `賣出特大單金額` · `跌停委買數量` · `跌停委買筆數` · `跌停委賣數量` · `跌停委賣筆數` · `量比` · `開盤委買` · `開盤委賣` · `開盤買筆` · `開盤賣筆`

## 選股欄位（492）

### FBASIC 基本（31）

`公司成立日期` · `公司掛牌日期` · `公司類別` · `公司風格` · `公積配股` · `員工人數` · `員工配股率` · `填息天數` · `填權天數` · `投資建議評級` · `新產能預計量產日期` · `月營收年增率` · `月營收月增率` · `現金股利` · `現金股利佔股利比重` · `現金股利殖利率` · `發行張數(張)` · `發行張數(萬張)` · `盈餘配股` · `累計營收` · `累計營收年增率` · `總市值(元)` · `總經理` · `股利合計` · `股本(億)` · `股本(元)` · `股票股利` · `股票股利佔股利比重` · `股票股利殖利率` · `董事長` · `財報股本(億)`

### FCHIP 籌碼（117）

`CB剩餘張數` · `ETF規模` · `主力平均買超成本` · `主力平均賣超成本` · `主力成本` · `主力持股` · `主力買張` · `主力賣張` · `借券張數` · `借券賣出張數` · `借券賣出還券張數` · `借券賣出餘額張數` · `借券餘額張數` · `內部人持股` · `內部人持股張數` · `內部人持股比例` · `內部人持股異動` · `公積及其他佔股本比重` · `分公司交易家數` · `分公司淨買超金額家數` · `分公司淨賣超金額家數` · `分公司買進家數` · `分公司賣出家數` · `券資比` · `吉尼係數` · `地緣券商買賣超張數` · `外資成本` · `外資持股` · `外資持股比例` · `外資買張` · `外資買賣超` · `外資賣張` · `大戶持股人數` · `大戶持股張數` · `大戶持股比例` · `官股券商買賣超張數` · `實戶買張` · `實戶買賣超張數` · `實戶賣張` · `實質買盤比` · `實質賣盤比` · `庫藏股實際買回張數` · `庫藏股預計買回張數` · `投信成本` · `投信持股` · `投信持股比例` · `投信買張` · `投信買賣超` · `投信賣張` · `控盤者成本線` · `控盤者買張` · `控盤者買賣超張數` · `控盤者賣張` · `散戶持股人數` · `散戶持股張數` · `散戶持股比例` · `散戶買張` · `散戶買賣超張數` · `散戶賣張` · `機構持股` · `機構持股比重` · `法人持股` · `法人持股比例` · `法人買張` · `法人賣張` · `現券償還張數` · `現股當沖張數` · `現股當沖買進金額` · `現股當沖賣出金額` · `現金償還張數` · `現金增資佔股本比重` · `當日沖銷張數` · `盈餘轉增資佔股本比重` · `籌碼鎖定率` · `綜合前十大券商買賣超張數` · `總持股人數` · `股票基金持有檔數` · `自營商成本` · `自營商持股` · `自營商持股比例` · `自營商自行買賣買張` · `自營商自行買賣買賣超` · `自營商自行買賣賣張` · `自營商買張` · `自營商買賣超` · `自營商賣張` · `自營商避險買張` · `自營商避險買賣超` · `自營商避險賣張` · `董監持股` · `董監持股佔股本比例` · `董監質設比例` · `融券使用率` · `融券增減張數` · `融券買進張數` · `融券賣出張數` · `融券餘額佔股本比例` · `融券餘額張數` · `融資使用率` · `融資增減張數` · `融資維持率` · `融資買進張數` · `融資賣出張數` · `融資限額張數` · `融資餘額佔股本比例` · `融資餘額張數` · `買家數` · `買進公司家數` · `資券互抵張數` · `賣出公司家數` · `賣家數` · `週轉率` · `還券張數` · `關聯券商買賣超張數` · `關鍵券商買賣超張數` · `集保張數` · `集保張數佔發行張數百分比`

### FEVENT 事件（35）

`下一次董監改選年` · `停止轉換結束日` · `停止轉換起始日` · `庫藏股結束日期` · `庫藏股開始日期` · `新股上市日` · `日期` · `最後交易日` · `最後過戶日期` · `法說會日期` · `減資新股上市日` · `減資日期` · `減資最後過戶日` · `減資比例` · `現增價格` · `現增新股上市日` · `現增最後過戶日` · `現增比率` · `現增繳款日期` · `現增金額` · `股利年度` · `股東會日期` · `董監事就任日期` · `處置結束日期` · `處置開始日期` · `融券最後回補日` · `除息值` · `除息年度` · `除息日期` · `除權值` · `除權年度` · `除權息值` · `除權息年度` · `除權息日期` · `除權日期`

### FFINANCE 財務（209）

`(存貨+應收帳款)／營收` · `10年年化報酬率` · `1年夏普指數` · `1年年化報酬率` · `3年年化報酬率` · `5年年化報酬率` · `EPS法說公佈值` · `EPS預估值` · `一年內到期長期負債` · `企業價值` · `企業價值營收比` · `來自營運之現金流量` · `借款依存度` · `停業部門損益` · `兌換損失` · `兌換盈益` · `其他應付款` · `其他應收款` · `其他收入` · `其他流動負債` · `其他流動資產` · `其他資產` · `利息保障倍數` · `利息支出` · `利息支出率` · `利息收入` · `加權平均股數` · `合約負債` · `員工平均營業額(千元)` · `因子_QMJ安全` · `因子_QMJ獲利` · `因子_一年動能` · `因子_偏態係數` · `因子_前一年獲利` · `因子_前三年獲利` · `因子_前兩年獲利` · `因子_半年動能因子` · `因子_實現損益偏態係數` · `因子_帳面市值比` · `因子_彩券型需求` · `因子_成交值流動性` · `因子_日週轉率流動性` · `因子_最高價動能` · `因子_月週轉率流動性` · `因子_淨營運資產` · `因子_潛在上檔報酬比` · `因子_特質波動度` · `因子_現金流量波動度` · `因子_股票發行量` · `因子_貝他值` · `因子分數_QMJ安全` · `因子分數_QMJ獲利` · `因子分數_一年動能` · `因子分數_偏態係數` · `因子分數_前一年獲利` · `因子分數_前三年獲利` · `因子分數_前兩年獲利` · `因子分數_半年動能因子` · `因子分數_實現損益偏態係數` · `因子分數_帳面市值比` · `因子分數_彩券型需求` · `因子分數_成交值流動性` · `因子分數_日週轉率流動性` · `因子分數_最高價動能` · `因子分數_月週轉率流動性` · `因子分數_淨營運資產` · `因子分數_潛在上檔報酬比` · `因子分數_特質波動度` · `因子分數_現金殖利率` · `因子分數_現金流量波動度` · `因子分數_股東權益報酬率` · `因子分數_股票發行量` · `因子分數_貝他值` · `固定資產` · `固定資產報酬率` · `固定資產成長率` · `固定資產週轉率(次)` · `外幣換算調整數` · `外銷比率` · `存貨` · `存貨及應收帳款／淨值` · `存貨營收比` · `存貨週轉率(次)` · `市值營收比` · `市研率` · `常續性利益(稅後)` · `平均售貨天數` · `平均收帳天數` · `年報酬率` · `庫藏股票帳面值` · `應付商業本票` · `應付帳款付現天數` · `應付帳款及票據` · `應收帳款及票據` · `應收帳款週轉次數` · `應收帳款週轉率(次)` · `或有負債比率` · `所得稅費用` · `投資活動之現金流量` · `投資跌價損失` · `投資跌價損失回轉` · `推銷費用` · `普通股股本` · `有息負債利率` · `有效稅率` · `未分配盈餘` · `未完工程及預付款` · `本期稅後淨利` · `杜邦型ROA` · `杜邦型ROE` · `每人營業利益` · `每股流動淨資產` · `每股淨值(元)` · `每股營業利益(元)` · `每股營業額(元)` · `每股現金流量` · `每股稅前淨利(元)` · `每股自由現金流量` · `法定盈餘公積` · `流動比率` · `流動負債` · `流動資產` · `淨值成長率` · `淨值自由現金流量比` · `淨值週轉率` · `淨營業週期` · `無形資產` · `營收成長率` · `營業利益` · `營業利益成長率` · `營業利益率` · `營業外收入及支出` · `營業外收入合計` · `營業成本` · `營業收入淨額` · `營業毛利` · `營業現金流量／營業利益` · `營業費用` · `營業費用率` · `營運資金` · `特別盈餘公積` · `特別股股本` · `現金再投資％` · `現金及約當現金` · `現金派息比率` · `現金流量允當％` · `現金流量比率` · `理財活動之現金流量` · `用人費用率` · `當期財報截止日` · `盈餘成長係數` · `盈餘殖利率` · `盈餘營收成長率比` · `短期借支` · `短期借款` · `短期投資` · `研發費用` · `研發費用率` · `稀釋後每股淨利` · `稅前息前折舊前淨利` · `稅前息前淨利` · `稅前淨利` · `稅前淨利成長率` · `稅前淨利率` · `稅後淨利成長率` · `稅後淨利率` · `管理+銷售費用／營收` · `管理費用` · `管理費用／季營收` · `經常利益` · `總流通在外股數` · `總資產成長率` · `總資產週轉率(次)` · `聯屬公司間未實現銷貨` · `股價自由現金流量比` · `股利收入` · `股東權益總額` · `背書保證佔淨值比` · `背書保證餘額` · `自由現金流量` · `自由現金流量營收比` · `處分投資利得` · `處分投資損失` · `處分資產利得` · `處分資產損失` · `誠信指標` · `負債及股東權益總額` · `負債對淨值比率` · `負債比率` · `負債總額` · `資本公積` · `資本支出營收比` · `資本支出金額` · `資產報酬率` · `資產總額` · `資金貸放佔淨值比` · `資金貸放餘額` · `退休金準備` · `速動比率` · `遞延所得稅` · `遞延貸項` · `遞延資產` · `銷售費用比` · `長期投資` · `長期負債` · `長期資金適合率` · `長短期負債比率` · `預付費用及預付款` · `預收股款`

### FILTER 選股欄位（3）

`累計每股盈餘(發佈值)` · `累計淨利(發佈值)` · `買賣現沖`

### FOFTEN 常用（19）

`主力買賣超張數` · `均價` · `成交量` · `成交金額(億)` · `收盤價` · `最低價` · `最高價` · `月營收` · `本益比` · `殖利率` · `每股稅後淨利(元)` · `法人買賣超張數` · `漲跌幅` · `營業毛利率` · `總市值(億)` · `股價淨值比` · `股東權益報酬率` · `轉換價格` · `開盤價`

### FPRICE 價格（19）

`Jensen` · `SHARPE` · `Treynor` · `上游股價指標` · `下游股價指標` · `參考價` · `同業股價指標` · `投資建議目標價` · `振幅` · `月平均收益率` · `標準差` · `波動率` · `漲停價` · `真實範圍` · `真實範圍波幅` · `貝他值` · `跌停價` · `週平均收益率` · `高低差`

### FVOLUME 量能（59）

`上漲量` · `下跌量` · `佔全市場成交量比` · `佔大盤成交量比` · `內外盤比` · `內盤均量` · `內盤成交次數` · `內盤量` · `外盤均量` · `外盤成交次數` · `外盤量` · `成交均量` · `成交金額(元)` · `收盤量` · `新聞正向分數` · `新聞聲量分數` · `新聞負向分數` · `漲停委買數量` · `漲停委買筆數` · `漲停委賣數量` · `漲停委賣筆數` · `盤中整股成交量` · `盤中零股成交量` · `盤後量` · `總成交次數` · `總成交筆數` · `買進中單成交次數` · `買進中單量` · `買進中單金額` · `買進大單成交次數` · `買進大單量` · `買進大單金額` · `買進小單成交次數` · `買進小單量` · `買進小單金額` · `買進特大單成交次數` · `買進特大單量` · `買進特大單金額` · `賣出中單成交次數` · `賣出中單量` · `賣出中單金額` · `賣出大單成交次數` · `賣出大單量` · `賣出大單金額` · `賣出小單成交次數` · `賣出小單量` · `賣出小單金額` · `賣出特大單成交次數` · `賣出特大單量` · `賣出特大單金額` · `跌停委買數量` · `跌停委買筆數` · `跌停委賣數量` · `跌停委賣筆數` · `鉅額交易量` · `開盤委買` · `開盤委賣` · `開盤量` · `零股量`

## 屬性欄位（38）

### SYMBOLINFO 商品資訊欄位（38）

`ETD` · `交易單位` · `交易幣別` · `交易所` · `先買現沖` · `到期日` · `即將處置結束股` · `可放空` · `可轉換日` · `執行比例` · `履約價` · `平可空` · `擔保品` · `有可轉債` · `有期貨` · `有熊證` · `有牛證` · `有認售權證` · `有認購權證` · `有選擇權` · `期貨次遠月` · `期貨近月` · `期貨遠月` · `標的物` · `注意股` · `發行張數` · `票面利率` · `第一個回購日` · `累計異常注意股` · `處置股` · `買賣權` · `買賣現沖` · `賣回權價格` · `賣回權日期` · `轉換價格` · `近期處置結束股` · `面額` · `面額幣別`

## 別名對照

- `(Inventory+AccoutReceivable)／Sales` → `(存貨+應收帳款)／營收`（FFINANCE）
- `(L－TLiab.+SE)／FA％` → `長期資金適合率`（FFINANCE）
- `(存貨+應收帳款)／季營收` → `(存貨+應收帳款)／營收`（FFINANCE）
- `13FHoldings` → `機構持股`（FCHIP、TCHIP）
- `13FHoldingsRate` → `機構持股比重`（FCHIP、TCHIP）
- `AccountsPayable＆NotesPayable` → `應付帳款及票據`（FFINANCE）
- `AccountsReceivableNotesReceivableTurnover` → `應收帳款週轉率(次)`（FFINANCE）
- `AccountsReceivablesTurnover` → `應收帳款週轉次數`（FFINANCE）
- `AccountsReceivable＆NotesReceivable` → `應收帳款及票據`（FFINANCE）
- `AccruedPensionPay` → `退休金準備`（FFINANCE）
- `AccSales` → `累計營收`（FBASIC）
- `AccSales－YoY` → `累計營收年增率`（FBASIC）
- `AcidTest` → `速動比率`（FFINANCE）
- `ActLongForce` → `主動買力`（TCHIP）
- `ActShortForce` → `主動賣力`（TCHIP）
- `ActTradeRatio` → `主動性交易比重`（TCHIP）
- `ADIndicator` → `收集派發指標`（TCHIP）
- `AdjustmentForFX` → `外幣換算調整數`（FFINANCE）
- `AdvancesCustomers` → `合約負債`（FFINANCE）
- `AnalystPriceTargets` → `投資建議目標價`（FPRICE、TPRICE）
- `AppropriatedRetainedEarnings` → `特別盈餘公積`（FFINANCE）
- `Ask` → `賣出`（QOFTEN）
- `AskAtOpen` → `開盤委賣`（FVOLUME）
- `AskAvg` → `外盤均量`（FVOLUME）
- `AskPrice` → `賣出價`（TOFTEN）
- `AskSecurities` → `外盤家數`（TMARKET）
- `AskSize` → `委賣`（QFIVE）
- `AskTickCount_L` → `賣出大單成交次數`（FVOLUME、TVOLUME）
- `AskTickCount_M` → `賣出中單成交次數`（FVOLUME、TVOLUME）
- `AskTickCount_S` → `賣出小單成交次數`（FVOLUME、TVOLUME）
- `AskTickCount_XL` → `賣出特大單成交次數`（FVOLUME、TVOLUME）
- `AskUnits` → `累計委賣`（QVOLUME、TVOLUME）
- `AskVolume_L` → `賣出大單量`（FVOLUME、TVOLUME）
- `AskVolume_M` → `賣出中單量`（FVOLUME、TVOLUME）
- `AskVolume_S` → `賣出小單量`（FVOLUME、TVOLUME）
- `AskVolume_XL` → `賣出特大單量`（FVOLUME、TVOLUME）
- `AskVolumePrice_L` → `賣出大單金額`（FVOLUME、TVOLUME）
- `AskVolumePrice_M` → `賣出中單金額`（FVOLUME、TVOLUME）
- `AskVolumePrice_S` → `賣出小單金額`（FVOLUME、TVOLUME）
- `AskVolumePrice_XL` → `賣出特大單金額`（FVOLUME、TVOLUME）
- `AvgCostLeadertotalbuy` → `主力平均買超成本`（FCHIP）
- `AvgCostLeadertotalSell` → `主力平均賣超成本`（FCHIP）
- `AvgDealedShare` → `成交均量`（FVOLUME、QVOLUME、TVOLUME）
- `AvgLongShare` → `委買均`（TVOLUME）
- `AvgLongUnits` → `委買均`（QVOLUME、TVOLUME）
- `AvgPrice` → `均價`（FOFTEN、QPRICE、TOFTEN）
- `AvgReturnM` → `月平均收益率`（FPRICE）
- `AvgReturnW` → `週平均收益率`（FPRICE）
- `AvgShortShare` → `委賣均`（TVOLUME）
- `AvgShortUnits` → `委賣均`（QVOLUME、TVOLUME）
- `BadDebtAllOther` → `其他應收款`（FFINANCE）
- `BalanceOfEndorsementsGuarantees` → `背書保證餘額`（FFINANCE）
- `BasicEPSAccumulatedAnnouncement` → `累計每股盈餘(發佈值)`（FILTER、TA）
- `Basis` → `基差`（QPRICE、TPRICE）
- `BestAsk1` → `賣出1`（QFIVE）
- `BestAsk2` → `賣出2`（QFIVE）
- `BestAsk3` → `賣出3`（QFIVE）
- `BestAsk4` → `賣出4`（QFIVE）
- `BestAsk5` → `賣出5`（QFIVE）
- `BestAskSize` → `委賣`（QFIVE）
- `BestAskSize1` → `委賣1`（QFIVE）
- `BestAskSize2` → `委賣2`（QFIVE）
- `BestAskSize3` → `委賣3`（QFIVE）
- `BestAskSize4` → `委賣4`（QFIVE）
- `BestAskSize5` → `委賣5`（QFIVE）
- `BestBid1` → `買進1`（QFIVE）
- `BestBid2` → `買進2`（QFIVE）
- `BestBid3` → `買進3`（QFIVE）
- `BestBid4` → `買進4`（QFIVE）
- `BestBid5` → `買進5`（QFIVE）
- `BestBidSize` → `委買`（QFIVE）
- `BestBidSize1` → `委買1`（QFIVE）
- `BestBidSize2` → `委買2`（QFIVE）
- `BestBidSize3` → `委買3`（QFIVE）
- `BestBidSize4` → `委買4`（QFIVE）
- `BestBidSize5` → `委買5`（QFIVE）
- `Beta` → `貝他值`（FPRICE）
- `Bid` → `買進`（QOFTEN）
- `BidAskDiff` → `委買賣差`（QFIVE）
- `BidAskDiffRatio` → `買賣價差百分比`（QPRICE）
- `BidAskFlag` → `內外盤`（QPRICE、TPRICE）
- `BidAskRatio` → `內外盤比`（FVOLUME）
- `BidAtOpen` → `開盤委買`（FVOLUME）
- `BidAvg` → `內盤均量`（FVOLUME）
- `BidPrice` → `買入價`（TOFTEN）
- `BidSecurities` → `內盤家數`（TMARKET）
- `BidSize` → `委買`（QFIVE）
- `BidTickCount_L` → `買進大單成交次數`（FVOLUME、TVOLUME）
- `BidTickCount_M` → `買進中單成交次數`（FVOLUME、TVOLUME）
- `BidTickCount_S` → `買進小單成交次數`（FVOLUME、TVOLUME）
- `BidTickCount_XL` → `買進特大單成交次數`（FVOLUME、TVOLUME）
- `BidUnits` → `累計委買`（QVOLUME、TVOLUME）
- `BidVolume_L` → `買進大單量`（FVOLUME、TVOLUME）
- `BidVolume_M` → `買進中單量`（FVOLUME、TVOLUME）
- `BidVolume_S` → `買進小單量`（FVOLUME、TVOLUME）
- `BidVolume_XL` → `買進特大單量`（FVOLUME、TVOLUME）
- `BidVolumePrice_L` → `買進大單金額`（FVOLUME、TVOLUME）
- `BidVolumePrice_M` → `買進中單金額`（FVOLUME、TVOLUME）
- `BidVolumePrice_S` → `買進小單金額`（FVOLUME、TVOLUME）
- `BidVolumePrice_XL` → `買進特大單金額`（FVOLUME、TVOLUME）
- `Bigsharesheld` → `大戶持股張數`（FCHIP、TCHIP）
- `Bigsharesheldpeople` → `大戶持股人數`（FCHIP、TCHIP）
- `Bigsharesheldratio` → `大戶持股比例`（FCHIP、TCHIP）
- `BillsIssued` → `應付商業本票`（FFINANCE）
- `BlockTrade` → `鉅額交易量`（FVOLUME）
- `BoardLot` → `交易單位`（SYMBOLINFO）
- `BoardLotVolume` → `盤中整股成交量`（FVOLUME、TVOLUME）
- `BookValuePerShare` → `每股淨值(元)`（FFINANCE）
- `BoughtAverageAtOpen` → `開盤買均`（QVOLUME）
- `BoughtLotsAtOpen` → `開盤委買`（QVOLUME）
- `BoughtTickAtOpen` → `開盤買筆`（QVOLUME）
- `BranchesOfNetBought` → `分公司淨買超金額家數`（TCHIP）
- `BranchesOfNetBuyers` → `分公司淨買超金額家數`（FCHIP）
- `BranchesOfNetSellers` → `分公司淨賣超金額家數`（FCHIP）
- `BranchesOfNetSold` → `分公司淨賣超金額家數`（TCHIP）
- `BranchesOfTraded` → `分公司交易家數`（FCHIP）
- `BranchesOfTrading` → `分公司交易家數`（TCHIP）
- `BranchesStock` → `庫藏股申請家數`（TCHIP）
- `BreakEvenPoint` → `損益兩平`（QOPTION）
- `c` → `收盤價`（FOFTEN、TOFTEN）
- `CallOrPut` → `買賣權`（SYMBOLINFO）
- `CallTotalOI` → `買權未平倉量`（TOPTION）
- `CallTotalVolume` → `買權成交量`（TOPTION）
- `Capital-Lastest` → `股本(億)`（FBASIC）
- `CapitalCommonStocks` → `普通股股本`（FFINANCE）
- `CapitalExpenditure` → `資本支出金額`（FFINANCE）
- `Capitalexpenditure／Sales` → `資本支出營收比`（FFINANCE）
- `CapitalPreferredStocks` → `特別股股本`（FFINANCE）
- `CapitalReductionDate` → `減資日期`（FEVENT、TEVENT）
- `CapitalReductionRatio` → `減資比例`（FEVENT、TEVENT）
- `CapitalReserve` → `資本公積`（FFINANCE）
- `CapitalReserveOther／Capital` → `公積及其他佔股本比重`（FCHIP）
- `CaptialIncreaseFromEarning／Capital` → `盈餘轉增資佔股本比重`（FCHIP）
- `CashCashEquivalent` → `現金及約當現金`（FFINANCE）
- `CashDirect` → `成交比重`（QVOLUME）
- `CashDirect` → `資金流向`（TVOLUME）
- `CashDividend` → `現金股利`（FBASIC）
- `CashDividendYield` → `現金股利殖利率`（FBASIC）
- `CashDividend／TotalDividend` → `現金股利佔股利比重`（FBASIC）
- `CashFlowFinancing` → `理財活動之現金流量`（FFINANCE）
- `CashFlowInvestment` → `投資活動之現金流量`（FFINANCE）
- `CashflowPerShare` → `每股現金流量`（FFINANCE）
- `CashFlow－Operating` → `來自營運之現金流量`（FFINANCE）
- `CashIncrease／Capital` → `現金增資佔股本比重`（FCHIP）
- `CashIncrementAmount` → `現增價格`（FEVENT、TEVENT）
- `CashReinvestmentRatio` → `現金再投資％`（FFINANCE）
- `CBConversionAmount` → `CB剩餘張數`（FCHIP、TCHIP）
- `CB餘額張數` → `CB剩餘張數`（FCHIP、TCHIP）
- `CFAdequacyRatio` → `現金流量允當％`（FFINANCE）
- `CFF` → `理財活動之現金流量`（FFINANCE）
- `CFI` → `投資活動之現金流量`（FFINANCE）
- `CFO` → `來自營運之現金流量`（FFINANCE）
- `CFO ／CL ％` → `現金流量比率`（FFINANCE）
- `CFO／OperatingIncome` → `營業現金流量／營業利益`（FFINANCE）
- `Chairman` → `董事長`（FBASIC）
- `Change(％)` → `漲跌幅`（FOFTEN）
- `CircuitBreakState` → `暫緩撮合狀態`（QUOTE）
- `ClearingMargin` → `原始保證金`（TOPTION）
- `Close` → `收盤價`（FOFTEN、TOFTEN）
- `Close1Mago` → `一月前收盤價`（QPRICE）
- `Close1Wago` → `一週前收盤價`（QPRICE）
- `Close1Yago` → `一年前收盤價`（QPRICE）
- `Close3Mago` → `三月前收盤價`（QPRICE）
- `CloseOfLastYear` → `去年收盤價`（QPRICE）
- `CompanySize` → `公司類別`（FBASIC）
- `CompanyStyle` → `公司風格`（FBASIC）
- `CompetitorsPriceIndex` → `同業股價指標`（FPRICE）
- `ConstructionProcess＆Prepayment` → `未完工程及預付款`（FFINANCE）
- `Contingent Liab／Equity` → `或有負債比率`（FFINANCE）
- `ContractLiabilities` → `合約負債`（FFINANCE）
- `ContractRatio` → `執行比例`（QOPTION）
- `Controllerdifference` → `控盤者買賣超張數`（TCHIP）
- `controllerdifference` → `控盤者買賣超張數`（FCHIP）
- `Controllertotalbuy` → `控盤者買張`（TCHIP）
- `controllertotalbuy` → `控盤者買張`（FCHIP）
- `Controllertotalsell` → `控盤者賣張`（TCHIP）
- `controllertotalsell` → `控盤者賣張`（FCHIP）
- `ConversionDate` → `可轉換日`（SYMBOLINFO）
- `ConversionPrice` → `轉換價格`（FOFTEN、SYMBOLINFO、TA）
- `CorporateValue／Sales` → `企業價值營收比`（FFINANCE）
- `CorrelationBrokerDifference` → `關聯券商買賣超張數`（FCHIP、TCHIP）
- `CostLine` → `控盤者成本線`（FCHIP、TCHIP）
- `CostOfGoodsSold` → `營業成本`（FFINANCE）
- `CouponRate` → `票面利率`（SYMBOLINFO）
- `CPOIRatio` → `買賣權未平倉量比率`（QOPTION、TOPTION）
- `CPTradeRatio` → `買賣權成交量比率`（QOPTION、TOPTION）
- `CreditIndicator` → `誠信指標`（FFINANCE）
- `CulAskTicks` → `累委賣筆`（QVOLUME）
- `CulBidTicks` → `累委買筆`（QVOLUME）
- `CulBuyTicks` → `累買成筆`（QVOLUME）
- `CulMatchTicks` → `累成交筆`（QVOLUME）
- `CulSellTicks` → `累賣成筆`（QVOLUME）
- `CurrentCapital` → `股本(元)`（FBASIC、TBASIC）
- `CurrentCapitalin100Million` → `股本(億)`（QBASIC）
- `CurrentCapitalin100Million` → `財報股本(億)`（FBASIC、TBASIC）
- `CurrentCapitalinBillion` → `股本(億)`（TBASIC）
- `CurrentEPS` → `每股盈餘`（QFINANCE）
- `CurrentOfLong－TermDebt` → `一年內到期長期負債`（FFINANCE）
- `CurrentPayoutRatio` → `現金派息比率`（FFINANCE）
- `CurrentRatio` → `流動比率`（FFINANCE）
- `CurrentROE` → `股東權益報酬率`（QFINANCE）
- `CurrentShareCapital` → `發行股數`（QBASIC）
- `DailyDownlimit` → `跌停價`（QPRICE）
- `DailyHigh` → `最高(日)`（QOFTEN）
- `DailyLow` → `最低(日)`（QOFTEN）
- `DailyOpen` → `開盤(日)`（QOFTEN）
- `DailyUplimit` → `漲停價`（QPRICE）
- `DailyVolume` → `總量(日)`（QOFTEN）
- `Date` → `日期`（FEVENT、TOFTEN）
- `DateOfBoardOfDirectorInaugurate` → `董監事就任日期`（FEVENT）
- `DateofCashIncrement` → `現增繳款日期`（FEVENT、TEVENT）
- `DateofMeetingofShareHolders` → `股東會日期`（FEVENT、TEVENT）
- `DateOfNewProductionCapacity` → `新產能預計量產日期`（FBASIC、TCHIP）
- `DayAmplitude` → `振幅`（QPRICE）
- `DayOpenAsk` → `開盤委賣`（FVOLUME、TVOLUME）
- `DayOpenBid` → `開盤委買`（FVOLUME、TVOLUME）
- `DaysForCashDividendAdjustment` → `填息天數`（FBASIC）
- `DaysForStockDividendAdjustment` → `填權天數`（FBASIC）
- `DaysInventoryOutstanding` → `平均售貨天數`（FFINANCE）
- `DaysReceivablesOutstanding` → `平均收帳天數`（FFINANCE）
- `Days－A／P Turnover` → `應付帳款付現天數`（FFINANCE）
- `DayTradeBValue` → `現股當沖買進金額`（FCHIP、TCHIP）
- `Daytradeshares` → `當日沖銷張數`（FCHIP、TCHIP）
- `DayTradeSValue` → `現股當沖賣出金額`（FCHIP、TCHIP）
- `DBAmount` → `自營商買進金額`（TCHIP）
- `DBSAmount` → `自營商買賣超金額`（TCHIP）
- `DBSCost` → `自營商成本`（FCHIP、TCHIP）
- `DBuyAmount` → `自營商交易買進金額`（TOPTION）
- `DBuyLots` → `自營商交易買口`（TOPTION）
- `Ddifference` → `自營商買賣超`（FCHIP、TCHIP）
- `DdifferenceonStock` → `自營商買賣超張數`（TCHIP）
- `DebtEquityRatio` → `負債對淨值比率`（FFINANCE）
- `Debt／Eqity ％` → `借款依存度`（FFINANCE）
- `DeferredAssets` → `遞延資產`（FFINANCE）
- `DeferredCreditBalances` → `遞延貸項`（FFINANCE）
- `DeferredTax` → `遞延所得稅`（FFINANCE）
- `DHedgedifference` → `自營商避險買賣超`（FCHIP、TCHIP）
- `DHedgeDifferenceAmount` → `自營商避險買賣超金額`（TCHIP）
- `DilutedEPS` → `稀釋後每股淨利`（FFINANCE）
- `DirectorHeld` → `董監持股`（FCHIP）
- `DirectorHeld／Capital` → `董監持股佔股本比例`（FCHIP、TCHIP）
- `DiscontinuedDepartmentsGainLoss` → `停業部門損益`（FFINANCE）
- `DispositionED` → `處置結束日期`（FEVENT、TEVENT）
- `DispositionSD` → `處置開始日期`（FEVENT、TEVENT）
- `DividendFromCapitalReserve` → `公積配股`（FBASIC）
- `DividendFromEarning` → `盈餘配股`（FBASIC）
- `DividendYear` → `股利年度`（FEVENT）
- `DLongOI` → `自營商買方未平倉口數`（TOPTION）
- `DLongOIAmount` → `自營商買方未平倉金額`（TOPTION）
- `DownLimit` → `跌停價`（FPRICE、TOFTEN）
- `DownLimitAskTx` → `跌停委賣筆數`（FVOLUME、TVOLUME）
- `DownLimitAskUnits` → `跌停委賣數量`（FVOLUME、TVOLUME）
- `DownLimitBidTx` → `跌停委買筆數`（FVOLUME、TVOLUME）
- `DownLimitBidUnits` → `跌停委買數量`（FVOLUME、TVOLUME）
- `DownLimitSecs` → `跌停家數`（QMARKET、TMARKET）
- `DownSecurities` → `下跌家數`（QMARKET、TMARKET）
- `DownStreamPriceIndex` → `下游股價指標`（FPRICE）
- `DownVolume` → `下跌量`（FVOLUME、TVOLUME）
- `DSAmount` → `自營商賣出金額`（TCHIP）
- `DSelfdifference` → `自營商自行買賣買賣超`（FCHIP、TCHIP）
- `DSelfDifferenceAmount` → `自營商自行買賣買賣超金額`（TCHIP）
- `DSelftotalbuy` → `自營商自行買賣買張`（FCHIP、TCHIP）
- `DSelfTotalBuyAmount` → `自營商自行買賣買進金額`（TCHIP）
- `DSelftotalsell` → `自營商自行買賣賣張`（FCHIP、TCHIP）
- `DSelfTotalSellAmount` → `自營商自行買賣賣出金額`（TCHIP）
- `DSellAmount` → `自營商交易賣出金額`（TOPTION）
- `DSellLots` → `自營商交易賣口`（TOPTION）
- `Dsharesheld` → `自營商持股`（FCHIP、TCHIP）
- `Dsharesheldratio` → `自營商持股比例`（FCHIP、TCHIP）
- `DShortOI` → `自營商賣方未平倉口數`（TOPTION）
- `DShortOIAmount` → `自營商賣方未平倉金額`（TOPTION）
- `DSmortgageratio` → `董監質設比例`（FCHIP、TCHIP）
- `DTBranches` → `申報家數`（TCHIP）
- `Dtotalbuy` → `自營商買張`（FCHIP、TCHIP）
- `DtotalHedgebuy` → `自營商避險買張`（FCHIP、TCHIP）
- `DTotalHedgeBuyAmount` → `自營商避險買進金額`（TCHIP）
- `DtotalHedgesell` → `自營商避險賣張`（FCHIP、TCHIP）
- `DTotalHedgeSellAmount` → `自營商避險賣出金額`（TCHIP）
- `Dtotalsell` → `自營商賣張`（FCHIP、TCHIP）
- `DTPeople` → `申報人數`（TCHIP）
- `DTTotalValue` → `申報總市值`（TCHIP）
- `EarningGrowth／SalesGrowth` → `盈餘營收成長率比`（FFINANCE）
- `EarningPerShare` → `每股稅後淨利(元)`（FOFTEN）
- `EarningYield` → `盈餘殖利率`（FFINANCE）
- `EBIT` → `稅前息前淨利`（FFINANCE）
- `EBITDA` → `稅前息前折舊前淨利`（FFINANCE）
- `Employee Fee ％` → `用人費用率`（FFINANCE）
- `EnterpriseValue` → `企業價值`（FFINANCE）
- `EPS` → `每股稅後淨利(元)`（FOFTEN）
- `EquityTurnover` → `淨值週轉率`（FFINANCE）
- `EstimatedExDividendPoint` → `估計除息點數`（TOPTION）
- `EstimatedTotalVolume` → `估計量`（QOFTEN）
- `EstimateQuarterlyEPS` → `EPS預估值`（FFINANCE）
- `EstimateVolume` → `估計量`（TOFTEN）
- `ETFSize` → `ETF規模`（FCHIP）
- `Exchange` → `交易所`（SYMBOLINFO）
- `ExchangeLoss` → `兌換損失`（FFINANCE）
- `ExchangeTradedDebt` → `ETD`（SYMBOLINFO）
- `ExDividendDate` → `除息日期`（FEVENT、TEVENT）
- `ExDividendRightDate` → `除權息日期`（FEVENT、TEVENT）
- `ExDividendRightValue` → `除權息值`（FEVENT、TEVENT）
- `ExDividendRightYear` → `除權息年度`（FEVENT、TEVENT）
- `ExDividendValue` → `除息值`（FEVENT、TEVENT）
- `ExDividendYear` → `除息年度`（FEVENT、TEVENT）
- `ExecutionRatio` → `執行比例`（SYMBOLINFO）
- `ExgFsharesheld／Capital` → `外資持股比例`（FCHIP）
- `ExpirationDate` → `到期日`（SYMBOLINFO）
- `ExpiredDate` → `到期日`（QOPTION）
- `ExportRatio` → `外銷比率`（FFINANCE）
- `ExRightDate` → `除權日期`（FEVENT、TEVENT）
- `ExRightValue` → `除權值`（FEVENT、TEVENT）
- `ExRightYear` → `除權年度`（FEVENT、TEVENT）
- `Factor_52-week High Momentum Factor` → `因子_最高價動能`（FFINANCE）
- `Factor_BETA_1Y` → `因子_貝他值`（FFINANCE）
- `Factor_BETA_1year Factor` → `因子_貝他值`（FFINANCE）
- `Factor_BM` → `因子_帳面市值比`（FFINANCE）
- `Factor_Book-to-Market ratio Factor` → `因子_帳面市值比`（FFINANCE）
- `Factor_Cash flow volatility Factor` → `因子_現金流量波動度`（FFINANCE）
- `Factor_DVOL` → `因子_成交值流動性`（FFINANCE）
- `Factor_Idiosyncratic Factor` → `因子_特質波動度`（FFINANCE）
- `Factor_ISSUE` → `因子_股票發行量`（FFINANCE）
- `Factor_IVOL` → `因子_特質波動度`（FFINANCE）
- `Factor_Lottery Demand Factor` → `因子_彩券型需求`（FFINANCE）
- `Factor_MAX` → `因子_彩券型需求`（FFINANCE）
- `Factor_MOM` → `因子_一年動能`（FFINANCE）
- `Factor_MOM_1Y` → `因子_半年動能因子`（FFINANCE）
- `Factor_MOM_52W` → `因子_最高價動能`（FFINANCE）
- `Factor_Momentum Factor` → `因子_一年動能`（FFINANCE）
- `Factor_Momentum Factor` → `因子_半年動能因子`（FFINANCE）
- `Factor_Net Operating Assets Factor` → `因子_淨營運資產`（FFINANCE）
- `Factor_NOA` → `因子_淨營運資產`（FFINANCE）
- `Factor_one year lagged profitability Factor` → `因子_前一年獲利`（FFINANCE）
- `Factor_PROFITABILITY_LAG1` → `因子_前一年獲利`（FFINANCE）
- `Factor_PROFITABILITY_LAG2` → `因子_前兩年獲利`（FFINANCE）
- `Factor_PROFITABILITY_LAG3` → `因子_前三年獲利`（FFINANCE）
- `Factor_QMJ_PROFIT` → `因子_QMJ獲利`（FFINANCE）
- `Factor_QMJ_Profitability Factor` → `因子_QMJ獲利`（FFINANCE）
- `Factor_QMJ_SAFETY` → `因子_QMJ安全`（FFINANCE）
- `Factor_QMJ_Safety Factor` → `因子_QMJ安全`（FFINANCE）
- `Factor_RDSKEW` → `因子_實現損益偏態係數`（FFINANCE）
- `Factor_Realized skewness Factor` → `因子_實現損益偏態係數`（FFINANCE）
- `Factor_Share issuance Factor` → `因子_股票發行量`（FFINANCE）
- `Factor_Standard deviation of share turnover Factor` → `因子_月週轉率流動性`（FFINANCE）
- `Factor_STDTURN` → `因子_月週轉率流動性`（FFINANCE）
- `Factor_three year lagged  profitability Factor` → `因子_前三年獲利`（FFINANCE）
- `Factor_Total Skewness Factor` → `因子_偏態係數`（FFINANCE）
- `Factor_Trading volume Factor` → `因子_成交值流動性`（FFINANCE）
- `Factor_Trading volume Factor` → `因子_日週轉率流動性`（FFINANCE）
- `Factor_TSKEW` → `因子_偏態係數`（FFINANCE）
- `Factor_TURNOVER_AVG` → `因子_日週轉率流動性`（FFINANCE）
- `Factor_two year lagged  profitability Factor` → `因子_前兩年獲利`（FFINANCE）
- `Factor_UPR` → `因子_潛在上檔報酬比`（FFINANCE）
- `Factor_Upside Potential Ratio Factor` → `因子_潛在上檔報酬比`（FFINANCE）
- `Factor_VCF` → `因子_現金流量波動度`（FFINANCE）
- `FactorScore_52-week High Momentum Factor` → `因子分數_最高價動能`（FFINANCE）
- `FactorScore_BETA_1Y` → `因子分數_貝他值`（FFINANCE）
- `FactorScore_BETA_1year Factor` → `因子分數_貝他值`（FFINANCE）
- `FactorScore_BM` → `因子分數_帳面市值比`（FFINANCE）
- `FactorScore_Book-to-Market ratio Factor` → `因子分數_帳面市值比`（FFINANCE）
- `FactorScore_Cash flow volatility Factor` → `因子分數_現金流量波動度`（FFINANCE）
- `FactorScore_Dividend Yield` → `因子分數_現金殖利率`（FFINANCE）
- `FactorScore_DVOL` → `因子分數_成交值流動性`（FFINANCE）
- `FactorScore_DY` → `因子分數_現金殖利率`（FFINANCE）
- `FactorScore_Idiosyncratic Factor` → `因子分數_特質波動度`（FFINANCE）
- `FactorScore_ISSUE` → `因子分數_股票發行量`（FFINANCE）
- `FactorScore_IVOL` → `因子分數_特質波動度`（FFINANCE）
- `FactorScore_Lottery Demand Factor` → `因子分數_彩券型需求`（FFINANCE）
- `FactorScore_MAX` → `因子分數_彩券型需求`（FFINANCE）
- `FactorScore_MOM` → `因子分數_一年動能`（FFINANCE）
- `FactorScore_MOM_1Y` → `因子分數_半年動能因子`（FFINANCE）
- `FactorScore_MOM_52W` → `因子分數_最高價動能`（FFINANCE）
- `FactorScore_Momentum Factor` → `因子分數_一年動能`（FFINANCE）
- `FactorScore_Momentum Factor` → `因子分數_半年動能因子`（FFINANCE）
- `FactorScore_Net Operating Assets Factor` → `因子分數_淨營運資產`（FFINANCE）
- `FactorScore_NOA` → `因子分數_淨營運資產`（FFINANCE）
- `FactorScore_one year lagged profitability Factor` → `因子分數_前一年獲利`（FFINANCE）
- `FactorScore_PROFITABILITY_LAG1` → `因子分數_前一年獲利`（FFINANCE）
- `FactorScore_PROFITABILITY_LAG2` → `因子分數_前兩年獲利`（FFINANCE）
- `FactorScore_PROFITABILITY_LAG3` → `因子分數_前三年獲利`（FFINANCE）
- `FactorScore_QMJ_PROFIT` → `因子分數_QMJ獲利`（FFINANCE）
- `FactorScore_QMJ_Profitability Factor` → `因子分數_QMJ獲利`（FFINANCE）
- `FactorScore_QMJ_SAFETY` → `因子分數_QMJ安全`（FFINANCE）
- `FactorScore_QMJ_Safety Factor` → `因子分數_QMJ安全`（FFINANCE）
- `FactorScore_RDSKEW` → `因子分數_實現損益偏態係數`（FFINANCE）
- `FactorScore_Realized skewness Factor` → `因子分數_實現損益偏態係數`（FFINANCE）
- `FactorScore_Return on Equity` → `因子分數_股東權益報酬率`（FFINANCE）
- `FactorScore_ROE` → `因子分數_股東權益報酬率`（FFINANCE）
- `FactorScore_Share issuance Factor` → `因子分數_股票發行量`（FFINANCE）
- `FactorScore_Standard deviation of share turnover Factor` → `因子分數_月週轉率流動性`（FFINANCE）
- `FactorScore_STDTURN` → `因子分數_月週轉率流動性`（FFINANCE）
- `FactorScore_three year lagged  profitability Factor` → `因子分數_前三年獲利`（FFINANCE）
- `FactorScore_Total Skewness Factor` → `因子分數_偏態係數`（FFINANCE）
- `FactorScore_Trading volume Factor` → `因子分數_成交值流動性`（FFINANCE）
- `FactorScore_Trading volume Factor` → `因子分數_日週轉率流動性`（FFINANCE）
- `FactorScore_TSKEW` → `因子分數_偏態係數`（FFINANCE）
- `FactorScore_TURNOVER_AVG` → `因子分數_日週轉率流動性`（FFINANCE）
- `FactorScore_two year lagged  profitability Factor` → `因子分數_前兩年獲利`（FFINANCE）
- `FactorScore_UPR` → `因子分數_潛在上檔報酬比`（FFINANCE）
- `FactorScore_Upside Potential Ratio Factor` → `因子分數_潛在上檔報酬比`（FFINANCE）
- `FactorScore_VCF` → `因子分數_現金流量波動度`（FFINANCE）
- `FBAmount` → `外資買進金額`（TCHIP）
- `FBSAmount` → `外資買賣超金額`（TCHIP）
- `FBSCost` → `外資成本`（FCHIP、TCHIP）
- `FCFF` → `自由現金流量`（FFINANCE）
- `FCFFPerShare` → `每股自由現金流量`（FFINANCE）
- `FCF／Sales` → `自由現金流量營收比`（FFINANCE）
- `Fdifference` → `外資買賣超`（FCHIP、TCHIP）
- `FdifferenceonStock` → `外資買賣超張數`（TCHIP）
- `FinancialStatementsTime` → `財報期別`（QFINANCE）
- `FINIBAmount` → `外資交易買進金額`（TOPTION）
- `FINILongLots` → `外資交易買口`（TOPTION）
- `FINILongOI` → `外資買方未平倉口數`（TOPTION）
- `FINILongOIAmount` → `外資買方未平倉金額`（TOPTION）
- `FINISAmount` → `外資交易賣出金額`（TOPTION）
- `FINIShortLots` → `外資交易賣口`（TOPTION）
- `FINIShortOI` → `外資賣方未平倉口數`（TOPTION）
- `FINIShortOIAmount` → `外資賣方未平倉金額`（TOPTION）
- `FirstCallDate` → `第一個回購日`（SYMBOLINFO）
- `FixedAssetTurnover` → `固定資產週轉率(次)`（FFINANCE）
- `ForeignExchangeGains` → `兌換盈益`（FFINANCE）
- `FoundingDate` → `公司成立日期`（FBASIC）
- `FSAmount` → `外資賣出金額`（TCHIP）
- `Fsharesheld` → `外資持股`（FCHIP、TCHIP）
- `Fsharesheldratio` → `外資持股比例`（FCHIP、TCHIP）
- `Ftotalbuy` → `外資買張`（FCHIP、TCHIP）
- `Ftotalsell` → `外資賣張`（FCHIP、TCHIP）
- `Future*1` → `期貨近月`（SYMBOLINFO）
- `Future*2` → `期貨遠月`（SYMBOLINFO）
- `Future*3` → `期貨次遠月`（SYMBOLINFO）
- `GainsDisposalFixedAssets` → `處分資產利得`（FFINANCE）
- `Gain－DisposalInvestment` → `處分投資利得`（FFINANCE）
- `GBDifference` → `地緣券商買賣超張數`（FCHIP、TCHIP）
- `GeneralManager` → `總經理`（FBASIC）
- `GiniCoefficient` → `吉尼係數`（FCHIP、TCHIP）
- `GrossMargin` → `營業毛利率`（FOFTEN）
- `GrossMarginRate` → `毛利率`（QFINANCE）
- `GrossProfit` → `營業毛利`（FFINANCE）
- `h` → `最高價`（FOFTEN、TOFTEN）
- `High` → `最高價`（FOFTEN、TOFTEN）
- `HoldingByFunds` → `股票基金持有檔數`（FCHIP）
- `IB10BAmount` → `綜合前十大券商買進金額`（TCHIP）
- `IB10BSCumAmount` → `綜合前十大券商累計買賣超金額`（TCHIP）
- `IB10Difference` → `綜合前十大券商買賣超張數`（FCHIP、TCHIP）
- `IB10SAmount` → `綜合前十大券商賣出金額`（TCHIP）
- `ImpliedVolatility` → `隱含波動率`（TOPTION）
- `ImpliedVolatilityonBuy` → `買進隱含波動率`（QOPTION）
- `ImpliedVolatilityonSell` → `賣出隱含波動率`（QOPTION）
- `InAvgVolume` → `內盤均量`（TVOLUME）
- `IncomeTaxExpense` → `所得稅費用`（FFINANCE）
- `IndexPOMBuySideAmount` → `融資買進金額`（TCHIP）
- `IndexPOMDiff` → `融資增減金額`（TCHIP）
- `IndexPOMRemain` → `融資餘額金額`（TCHIP）
- `IndexPOMSellSideAmount` → `融資賣出金額`（TCHIP）
- `InsiderHodings` → `內部人持股`（FCHIP、TCHIP）
- `InsiderHodingsDiff` → `內部人持股異動`（FCHIP、TCHIP）
- `Insidersharesheld` → `內部人持股張數`（FCHIP、TCHIP）
- `Insidersharesheldratio` → `內部人持股比例`（FCHIP、TCHIP）
- `InSize` → `內盤量`（QVOLUME）
- `Int.Exp.／Debt` → `有息負債利率`（FFINANCE）
- `IntangibleAssets` → `無形資產`（FFINANCE）
- `InterestExpense(％)` → `利息支出率`（FFINANCE）
- `InterestExpenses` → `利息支出`（FFINANCE）
- `InterestIncome` → `利息收入`（FFINANCE）
- `IntrinsicValue` → `內含值`（QOPTION、TOPTION）
- `Inventories` → `存貨`（FFINANCE）
- `Inventory` → `存貨及應收帳款／淨值`（FFINANCE）
- `InventoryTurnover` → `存貨週轉率(次)`（FFINANCE）
- `Inventory／Sales` → `存貨營收比`（FFINANCE）
- `InvestmentIncome` → `股利收入`（FFINANCE）
- `InvestorConferenceDate` → `法說會日期`（FEVENT、TEVENT）
- `InvestorDifference` → `法人買賣超張數`（FOFTEN、TCHIP）
- `InvestorDifferenceAmount` → `法人買賣超金額`（TCHIP）
- `InvestorDifferenceTotal` → `法人買賣超`（TCHIP）
- `InvestorLongRatio` → `法人買進比重`（TCHIP）
- `InvestorSharesHeld` → `法人持股`（FCHIP、TCHIP）
- `InvestorSharesHeldRatio` → `法人持股比例`（FCHIP、TCHIP）
- `InvestorShortRatio` → `法人賣出比重`（TCHIP）
- `InvestorTotalBuy` → `法人買張`（FCHIP、TCHIP）
- `InvestorTotalBuyAmount` → `法人買進金額`（TCHIP）
- `InvestorTotalSell` → `法人賣張`（TCHIP）
- `investorTotalSell` → `法人賣張`（FCHIP）
- `InvestorTotalSellAmount` → `法人賣出金額`（TCHIP）
- `IOofMoney` → `價內外百分比`（QOPTION）
- `IRR10YAnnualized` → `10年年化報酬率`（FFINANCE）
- `IRR1YAnnualized` → `1年年化報酬率`（FFINANCE）
- `IRR3YAnnualized` → `3年年化報酬率`（FFINANCE）
- `IRR5YAnnualized` → `5年年化報酬率`（FFINANCE）
- `IsAttention` → `注意股`（SYMBOLINFO）
- `IsBelowFlatShortSale` → `平可空`（SYMBOLINFO）
- `IsBuyDayTrading` → `先買現沖`（SYMBOLINFO）
- `IsComeToAnEndDisposition` → `即將處置結束股`（SYMBOLINFO）
- `IsDayTrading` → `買賣現沖`（FILTER、SYMBOLINFO、TA）
- `IsDisposition` → `處置股`（SYMBOLINFO）
- `IsRecentlyEndDisposition` → `近期處置結束股`（SYMBOLINFO）
- `IssueAmount` → `發行張數`（SYMBOLINFO）
- `KeyBrokerDifference` → `關鍵券商買賣超張數`（FCHIP、TCHIP）
- `l` → `最低價`（FOFTEN、TOFTEN）
- `Last` → `成交`（QOFTEN）
- `LastTradeDate` → `最後交易日`（FEVENT、TEVENT）
- `LastTradingDate` → `最後交易日`（QOPTION）
- `LastTransferDateOfCapitalReduction` → `減資最後過戶日`（FEVENT、TEVENT）
- `LastTransferDay` → `最後過戶日期`（FEVENT、TEVENT）
- `LastTransferDayOfCashIncrement` → `現增最後過戶日`（FEVENT、TEVENT）
- `LaunchDayOfCapitalReduction` → `減資新股上市日`（FEVENT、TEVENT）
- `LaunchDayOfNewShares` → `新股上市日`（FEVENT、TEVENT）
- `LaunchDayOfNewSharesCashIncrement` → `現增新股上市日`（FEVENT、TEVENT）
- `LeaderCost` → `主力成本`（FCHIP、TCHIP）
- `LeaderDifference` → `主力買賣超張數`（FOFTEN、TCHIP）
- `LeaderSharesHeld` → `主力持股`（FCHIP）
- `Leadersharesheld` → `主力持股`（TCHIP）
- `Leadertotalbuy` → `主力買張`（FCHIP、TCHIP）
- `Leadertotalsell` → `主力賣張`（FCHIP、TCHIP）
- `LegalReserve` → `法定盈餘公積`（FFINANCE）
- `Leverage` → `有效槓桿`（QOPTION）
- `LiabilitiesRatio` → `負債比率`（FFINANCE）
- `ListingDate` → `公司掛牌日期`（FBASIC）
- `LoanBalance` → `資金貸放餘額`（FFINANCE）
- `LoanToOther－ShortTerm` → `短期借支`（FFINANCE）
- `LongBranches` → `分公司買進家數`（FCHIP、TCHIP）
- `LongSecurityFirms` → `買進公司家數`（FCHIP、TCHIP）
- `LongTermDebt/ShortTermDebt` → `長短期負債比率`（FFINANCE）
- `Long－TermInvestment` → `長期投資`（FFINANCE）
- `Long－TermLiabilities` → `長期負債`（FFINANCE）
- `LossonInvestmentRevaluation` → `投資跌價損失`（FFINANCE）
- `Loss－DisposalFixedAssets` → `處分資產損失`（FFINANCE）
- `Loss－DisposalInvestment` → `處分投資損失`（FFINANCE）
- `Low` → `最低價`（FOFTEN、TOFTEN）
- `LT10BuyOI` → `十大交易人未沖銷買口`（TOPTION）
- `LT10SellOI` → `十大交易人未沖銷賣口`（TOPTION）
- `LT10SIIBuyOI` → `十大法人未沖銷買口`（TOPTION）
- `LT10SIISellOI` → `十大法人未沖銷賣口`（TOPTION）
- `LT5BuyOI` → `五大交易人未沖銷買口`（TOPTION）
- `LT5SellOI` → `五大交易人未沖銷賣口`（TOPTION）
- `LT5SIIBuyOI` → `五大法人未沖銷買口`（TOPTION）
- `LT5SIISellOI` → `五大法人未沖銷賣口`（TOPTION）
- `MaintenanceMargin` → `維持保證金`（TOPTION）
- `MarginLimit` → `融資限額張數`（FCHIP）
- `MarginTrades` → `資券互抵張數`（FCHIP、TCHIP）
- `MarketableSecurity` → `短期投資`（FFINANCE）
- `MarketCapin100Million` → `總市值(億)`（FOFTEN、QBASIC）
- `MarketState` → `撮合狀態`（QUOTE）
- `MarketValue／Sales` → `市值營收比`（FFINANCE）
- `MatchUnit` → `累計成交`（QVOLUME、TVOLUME）
- `MBAmount` → `主力買進金額`（TCHIP）
- `MBSCumAmount` → `主力累計買賣超金額`（TCHIP）
- `MinTradingShares` → `最小交易股數`（QBASIC）
- `MITBAmount` → `三大法人交易買進金額`（TOPTION）
- `MITLongLots` → `三大法人交易買口`（TOPTION）
- `MITLongOI` → `三大法人買方未平倉`（TOPTION）
- `MITLongOIAmount` → `三大法人買方未平倉金額`（TOPTION）
- `MITSAmount` → `三大法人交易賣出金額`（TOPTION）
- `MITShortOI` → `三大法人賣方未平倉`（TOPTION）
- `MITShortOIAmount` → `三大法人賣方未平倉金額`（TOPTION）
- `MITSShortLots` → `三大法人交易賣口`（TOPTION）
- `MSAmount` → `主力賣出金額`（TCHIP）
- `MSRatio` → `券資比`（TCHIP）
- `NetCurrentAssetsPerShare` → `每股流動淨資產`（FFINANCE）
- `NetIncome` → `本期稅後淨利`（FFINANCE）
- `NetIncome－ExcDispo` → `常續性利益(稅後)`（FFINANCE）
- `NetLongBranches` → `買家數`（FCHIP、TCHIP）
- `NetOperatingCycle` → `淨營業週期`（FFINANCE）
- `NetProfitAccumulatedAnnouncement` → `累計淨利(發佈值)`（FILTER、TA）
- `NetSales` → `營業收入淨額`（FFINANCE）
- `NetShortBranches` → `賣家數`（FCHIP、TCHIP）
- `NetValuePerShare` → `每股淨值`（QFINANCE）
- `NetValue／FCF` → `淨值自由現金流量比`（FFINANCE）
- `NewsNegScore` → `新聞負向分數`（FVOLUME、TVOLUME）
- `NewsPosScore` → `新聞正向分數`（FVOLUME、TVOLUME）
- `NewsVolScore` → `新聞聲量分數`（FVOLUME、TVOLUME）
- `NextElectionYearOfBoardOfDirectors` → `下一次董監改選年`（FEVENT）
- `NonOperatingIncome&Expense` → `營業外收入及支出`（FFINANCE）
- `NormalDayTrades` → `現股當沖張數`（FCHIP、TCHIP）
- `Numemployees` → `員工人數`（FBASIC）
- `o` → `開盤價`（FOFTEN、TOFTEN）
- `OBBAmount` → `官股券商買進金額`（TCHIP）
- `OBBSCumAmount` → `官股券商累計買賣超金額`（TCHIP）
- `OBDifference` → `官股券商買賣超張數`（FCHIP、TCHIP）
- `OBSAmount` → `官股券商賣出金額`（TCHIP）
- `OddLot` → `零股量`（FVOLUME）
- `OddLotVolume` → `盤中零股成交量`（FVOLUME、TVOLUME）
- `OffHourVolume` → `盤後量`（FVOLUME、TVOLUME）
- `OI` → `未平倉`（TOPTION）
- `Open` → `開盤價`（FOFTEN、TOFTEN）
- `OpenAskTx` → `開盤賣筆`（TVOLUME）
- `OpenBidTx` → `開盤買筆`（TVOLUME）
- `OpenInterest` → `未平倉`（TOPTION）
- `OpeProfitMarginRate` → `營益率`（QFINANCE）
- `Operating Exp. ％` → `營業費用率`（FFINANCE）
- `OperatingExpenses` → `營業費用`（FFINANCE）
- `OperatingExpense－ADM` → `管理費用`（FFINANCE）
- `OperatingExpense－ADM＆Promotion／Sales` → `管理+銷售費用／營收`（FFINANCE）
- `OperatingExpense－ADM／Sales` → `管理費用／季營收`（FFINANCE）
- `OperatingExpense－Promotion` → `推銷費用`（FFINANCE）
- `OperatingExpense－R＆D` → `研發費用`（FFINANCE）
- `OperatingExpense－R＆D／MarketValue` → `市研率`（FFINANCE）
- `OperatingIncome` → `營業利益`（FFINANCE）
- `OperatingIncomePerEmployee` → `每人營業利益`（FFINANCE）
- `OperatingIncomePerShare` → `每股營業利益(元)`（FFINANCE）
- `OperatingProfitMargin` → `營業利益率`（FFINANCE）
- `Operatordifference` → `實戶買賣超張數`（TCHIP）
- `operatordifference` → `實戶買賣超張數`（FCHIP）
- `Operatortotalbuy` → `實戶買張`（TCHIP）
- `operatortotalbuy` → `實戶買張`（FCHIP）
- `OperatortotalSell` → `實戶賣張`（TCHIP）
- `operatortotalSell` → `實戶賣張`（FCHIP）
- `OpeRevenuePerShare` → `每股營收`（QFINANCE）
- `OrderRatio` → `委比`（QFIVE）
- `OrdinaryIncome` → `經常利益`（FFINANCE）
- `OtherCurrentAssets` → `其他流動資產`（FFINANCE）
- `OtherCurrentLiabilities` → `其他流動負債`（FFINANCE）
- `OtherNonOperatingIncome` → `其他收入`（FFINANCE）
- `OtherReceivable` → `其他應付款`（FFINANCE）
- `OutAvgVolume` → `外盤均量`（TVOLUME）
- `OutSize` → `外盤量`（QVOLUME）
- `OutStandingShares` → `發行張數(張)`（FBASIC、TBASIC）
- `OutStandingShares` → `發行張數(萬張)`（FBASIC）
- `ParValue` → `面額`（SYMBOLINFO）
- `ParValueCurrency` → `面額幣別`（SYMBOLINFO）
- `PB` → `股價淨值比`（FOFTEN）
- `PBRatio` → `股價淨值比`（FOFTEN）
- `PE` → `本益比`（FOFTEN、TBASIC）
- `PEG` → `盈餘成長係數`（FFINANCE）
- `PERatio` → `本益比`（FOFTEN）
- `PeriodEndDate` → `當期財報截止日`（FFINANCE）
- `POMBuy` → `融資買進張數`（FCHIP、TCHIP）
- `pomDiff` → `融資增減`（TCHIP）
- `Pomnew` → `融資增減張數`（TCHIP）
- `pomnew` → `融資增減張數`（FCHIP）
- `POMRC` → `現金償還張數`（FCHIP、TCHIP）
- `Pomremain` → `融資餘額張數`（FCHIP、TCHIP）
- `Pomremainbycomm` → `融資餘額`（TCHIP）
- `Pomremainratio` → `融資維持率`（FCHIP、TCHIP）
- `Pomremain／Capital` → `融資餘額佔股本比例`（FCHIP）
- `POMSell` → `融資賣出張數`（FCHIP、TCHIP）
- `Pomusingratio` → `融資使用率`（TCHIP）
- `pomusingratio` → `融資使用率`（FCHIP）
- `Pre_TaxIncomePerShare` → `每股稅前淨利(元)`（FFINANCE）
- `PreMatch1` → `前一價`（QPRICE）
- `PreMatch2` → `前二價`（QPRICE）
- `PreMatch3` → `前三價`（QPRICE）
- `PreMatch4` → `前四價`（QPRICE）
- `PremiumRatio` → `溢價率百分比`（QOPTION）
- `Prepaid＆Advance` → `預付費用及預付款`（FFINANCE）
- `PreTotalVolume` → `昨量`（QOFTEN）
- `Pre－TaxIncome` → `稅前淨利`（FFINANCE）
- `Pre－TaxIncomeMargin` → `稅前淨利率`（FFINANCE）
- `Pre－TaxProfitMargin` → `稅前淨利率`（FFINANCE）
- `PriceChangeRatio` → `漲跌幅`（QPRICE）
- `PriceofCashIncrement` → `現增金額`（FEVENT、TCHIP）
- `Price／FCF` → `股價自由現金流量比`（FFINANCE）
- `Proceeds－NewIssued` → `預收股款`（FFINANCE）
- `Profitability` → `獲利率百分比`（QOPTION）
- `ProfitMargin` → `稅後淨利率`（FFINANCE）
- `PutbackDate` → `賣回權日期`（SYMBOLINFO）
- `PutbackPrice` → `賣回權價格`（SYMBOLINFO）
- `PutTotalOI` → `賣權未平倉量`（TOPTION）
- `PutTotalVolume` → `賣權成交量`（TOPTION）
- `q_Ask` → `賣出`（QOFTEN）
- `q_AskSize` → `委賣`（QFIVE）
- `q_AskUnits` → `累計委賣`（QVOLUME）
- `q_AvgDealedShare` → `成交均量`（QVOLUME）
- `q_AvgLongUnits` → `委買均`（QVOLUME）
- `q_AvgPrice` → `均價`（QPRICE）
- `q_AvgShortUnits` → `委賣均`（QVOLUME）
- `q_Basis` → `基差`（QPRICE）
- `q_BestAsk1` → `賣出1`（QFIVE）
- `q_BestAsk2` → `賣出2`（QFIVE）
- `q_BestAsk3` → `賣出3`（QFIVE）
- `q_BestAsk4` → `賣出4`（QFIVE）
- `q_BestAsk5` → `賣出5`（QFIVE）
- `q_BestAskSize` → `委賣`（QFIVE）
- `q_BestAskSize1` → `委賣1`（QFIVE）
- `q_BestAskSize2` → `委賣2`（QFIVE）
- `q_BestAskSize3` → `委賣3`（QFIVE）
- `q_BestAskSize4` → `委賣4`（QFIVE）
- `q_BestAskSize5` → `委賣5`（QFIVE）
- `q_BestBid1` → `買進1`（QFIVE）
- `q_BestBid2` → `買進2`（QFIVE）
- `q_BestBid3` → `買進3`（QFIVE）
- `q_BestBid4` → `買進4`（QFIVE）
- `q_BestBid5` → `買進5`（QFIVE）
- `q_BestBidSize` → `委買`（QFIVE）
- `q_BestBidSize1` → `委買1`（QFIVE）
- `q_BestBidSize2` → `委買2`（QFIVE）
- `q_BestBidSize3` → `委買3`（QFIVE）
- `q_BestBidSize4` → `委買4`（QFIVE）
- `q_BestBidSize5` → `委買5`（QFIVE）
- `q_Bid` → `買進`（QOFTEN）
- `q_BidAskDiff` → `委買賣差`（QFIVE）
- `q_BidAskDiffRatio` → `買賣價差百分比`（QPRICE）
- `q_BidAskFlag` → `內外盤`（QPRICE）
- `q_BidSize` → `委買`（QFIVE）
- `q_BidUnits` → `累計委買`（QVOLUME）
- `q_BoughtAverageAtOpen` → `開盤買均`（QVOLUME）
- `q_BoughtLotsAtOpen` → `開盤委買`（QVOLUME）
- `q_BoughtTickAtOpen` → `開盤買筆`（QVOLUME）
- `q_BreakEvenPoint` → `損益兩平`（QOPTION）
- `q_CashDirect` → `成交比重`（QVOLUME）
- `q_CircuitBreakState` → `暫緩撮合狀態`（QUOTE）
- `q_Close1Mago` → `一月前收盤價`（QPRICE）
- `q_Close1Wago` → `一週前收盤價`（QPRICE）
- `q_Close1Yago` → `一年前收盤價`（QPRICE）
- `q_Close3Mago` → `三月前收盤價`（QPRICE）
- `q_CloseOfLastYear` → `去年收盤價`（QPRICE）
- `q_ContractRatio` → `執行比例`（QOPTION）
- `q_CPOIRatio` → `買賣權未平倉量比率`（QOPTION）
- `q_CPTradeRatio` → `買賣權成交量比率`（QOPTION）
- `q_CulAskTicks` → `累委賣筆`（QVOLUME）
- `q_CulBidTicks` → `累委買筆`（QVOLUME）
- `q_CulBuyTicks` → `累買成筆`（QVOLUME）
- `q_CulMatchTicks` → `累成交筆`（QVOLUME）
- `q_CulSellTicks` → `累賣成筆`（QVOLUME）
- `q_CurrentCapitalin100Million` → `股本(億)`（QBASIC）
- `q_CurrentEPS` → `每股盈餘`（QFINANCE）
- `q_CurrentROE` → `股東權益報酬率`（QFINANCE）
- `q_CurrentShareCapital` → `發行股數`（QBASIC）
- `q_DailyDownlimit` → `跌停價`（QPRICE）
- `q_DailyHigh` → `最高(日)`（QOFTEN）
- `q_DailyLow` → `最低(日)`（QOFTEN）
- `q_DailyOpen` → `開盤(日)`（QOFTEN）
- `q_DailyUplimit` → `漲停價`（QPRICE）
- `q_DailyVolume` → `總量(日)`（QOFTEN）
- `q_DayAmplitude` → `振幅`（QPRICE）
- `q_Delta` → `Delta`（QOPTION）
- `q_DownLimitSecs` → `跌停家數`（QMARKET）
- `q_DownSecurities` → `下跌家數`（QMARKET）
- `q_EstimatedTotalVolume` → `估計量`（QOFTEN）
- `q_ExpiredDate` → `到期日`（QOPTION）
- `q_FinancialStatementsTime` → `財報期別`（QFINANCE）
- `q_Gamma` → `Gamma`（QOPTION）
- `q_GrossMarginRate` → `毛利率`（QFINANCE）
- `q_ImpliedVolatilityonBuy` → `買進隱含波動率`（QOPTION）
- `q_ImpliedVolatilityonSell` → `賣出隱含波動率`（QOPTION）
- `q_InSize` → `內盤量`（QVOLUME）
- `q_IntrinsicValue` → `內含值`（QOPTION）
- `q_IOofMoney` → `價內外百分比`（QOPTION）
- `q_Last` → `成交`（QOFTEN）
- `q_LastTradingDate` → `最後交易日`（QOPTION）
- `q_Leverage` → `有效槓桿`（QOPTION）
- `q_MarketCapin100Million` → `總市值(億)`（QBASIC）
- `q_MarketState` → `撮合狀態`（QUOTE）
- `q_MatchUnit` → `累計成交`（QVOLUME）
- `q_MinTradingShares` → `最小交易股數`（QBASIC）
- `q_NetValuePerShare` → `每股淨值`（QFINANCE）
- `q_OpeProfitMarginRate` → `營益率`（QFINANCE）
- `q_OpeRevenuePerShare` → `每股營收`（QFINANCE）
- `q_OrderRatio` → `委比`（QFIVE）
- `q_OutSize` → `外盤量`（QVOLUME）
- `q_PreMatch1` → `前一價`（QPRICE）
- `q_PreMatch2` → `前二價`（QPRICE）
- `q_PreMatch3` → `前三價`（QPRICE）
- `q_PreMatch4` → `前四價`（QPRICE）
- `q_PremiumRatio` → `溢價率百分比`（QOPTION）
- `q_PreTotalVolume` → `昨量`（QOFTEN）
- `q_PriceChangeRatio` → `漲跌幅`（QPRICE）
- `q_Profitability` → `獲利率百分比`（QOPTION）
- `q_RefPrice` → `參考價`（QOFTEN）
- `q_RemainDays` → `剩餘日`（QOPTION）
- `q_RemainTradingDays` → `剩餘交易日`（QOPTION）
- `q_RevenueGrowth` → `營收期增率`（QFINANCE）
- `q_RevenueMonth` → `營收月份`（QFINANCE）
- `q_RevenueYoY` → `營收年增率`（QFINANCE）
- `q_RHO` → `RHO`（QOPTION）
- `q_SimulatedTradeDate` → `試搓成交日期`（QUOTE）
- `q_SimulatedTradePrice` → `試搓成交價`（QUOTE）
- `q_SimulatedTradeTime` → `試搓成交時間`（QUOTE）
- `q_SimulatedTradeVolume` → `試搓成交量`（QUOTE）
- `q_SoldAverageAtOpen` → `開盤賣均`（QVOLUME）
- `q_SoldLotsAtOpen` → `開盤委賣`（QVOLUME）
- `q_SoldTickAtOpen` → `開盤賣筆`（QVOLUME）
- `q_Spread` → `價差`（QPRICE）
- `q_StrikePrice` → `履約價`（QOPTION）
- `q_SumAskSize` → `總委賣`（QFIVE）
- `q_SumBidSize` → `總委買`（QFIVE）
- `q_TargetChange` → `標的漲跌`（QOPTION）
- `q_TargetChangeRatio` → `標的漲跌幅`（QOPTION）
- `q_TargetPrice` → `標的價格`（QOPTION）
- `q_TheoreticalPrice` → `理論價`（QOPTION）
- `q_Theta` → `Theta`（QOPTION）
- `q_TickVolume` → `單量`（QOFTEN）
- `q_Time` → `成交時間`（QOFTEN）
- `q_TimeValue` → `時間價值`（QOPTION）
- `q_TotalAmount` → `成交金額(元)`（QVOLUME）
- `q_TotalTicks` → `總成交次數`（QVOLUME）
- `q_UpLimitSecs` → `漲停家數`（QMARKET）
- `q_UpSecurities` → `上漲家數`（QMARKET）
- `q_Vega` → `Vega`（QOPTION）
- `q_Volatility` → `波動率`（QOPTION）
- `q_VolatilityDiff` → `波動率差額`（QOPTION）
- `q_VolumeRatio` → `量比`（QVOLUME）
- `Range` → `高低差`（FPRICE）
- `Range(％)` → `振幅`（FPRICE）
- `RatioofCashIncrement` → `現增比率`（FEVENT、TCHIP）
- `RatioOfEmployeeBonus－Stock` → `員工配股率`（FBASIC）
- `RatioOfMajorHolder` → `籌碼鎖定率`（FCHIP）
- `RealLongRatio` → `實質買盤比`（FCHIP、TCHIP）
- `RealShortRatio` → `實質賣盤比`（FCHIP、TCHIP）
- `RecommendationRating` → `投資建議評級`（FBASIC、TBASIC）
- `RefPrice` → `參考價`（FPRICE、QOFTEN、TOFTEN）
- `RemainDays` → `剩餘日`（QOPTION）
- `RemainTradingDays` → `剩餘交易日`（QOPTION）
- `ReportedQuarterlyEPS` → `EPS法說公佈值`（FFINANCE）
- `Retaildifference` → `散戶買賣超張數`（TCHIP）
- `retaildifference` → `散戶買賣超張數`（FCHIP）
- `Retailsharesheld` → `散戶持股張數`（FCHIP、TCHIP）
- `Retailsharesheldpeople` → `散戶持股人數`（FCHIP、TCHIP）
- `Retailsharesheldratio` → `散戶持股比例`（FCHIP、TCHIP）
- `Retailtotalbuy` → `散戶買張`（TCHIP）
- `retailtotalbuy` → `散戶買張`（FCHIP）
- `Retailtotalsell` → `散戶賣張`（TCHIP）
- `retailtotalsell` → `散戶賣張`（FCHIP）
- `ReturnOnAssets` → `資產報酬率`（FFINANCE）
- `ReturnOnEquity` → `股東權益報酬率`（FOFTEN）
- `ReturnOnFixedAsset` → `固定資產報酬率`（FFINANCE）
- `RevenueGrowth` → `營收期增率`（QFINANCE）
- `RevenueMonth` → `營收月份`（QFINANCE）
- `RevenueYoY` → `營收年增率`（QFINANCE）
- `RevofLossonInvestment` → `投資跌價損失回轉`（FFINANCE）
- `ROA` → `資產報酬率`（FFINANCE）
- `ROA－DuPont?Analysis` → `杜邦型ROA`（FFINANCE）
- `ROE` → `股東權益報酬率`（FOFTEN）
- `ROE－DuPont?Analysis` → `杜邦型ROE`（FFINANCE）
- `R＆D ％` → `研發費用率`（FFINANCE）
- `Sales` → `月營收`（FOFTEN、TBASIC）
- `SalesPerEmployee` → `員工平均營業額(千元)`（FFINANCE）
- `SalesPerShare` → `每股營業額(元)`（FFINANCE）
- `Sales－MoM` → `月營收月增率`（FBASIC）
- `Sales－YoY` → `月營收年增率`（FBASIC）
- `SBAmount` → `投信買進金額`（TCHIP）
- `SBLbalance` → `借券餘額張數`（FCHIP、TCHIP）
- `SBLBorrowing` → `借券張數`（FCHIP、TCHIP）
- `SBLreturn` → `還券張數`（FCHIP、TCHIP）
- `SBRemain` → `借券賣出餘額張數`（FCHIP、TCHIP）
- `SBSAmount` → `投信買賣超金額`（TCHIP）
- `SBSCost` → `投信成本`（FCHIP、TCHIP）
- `SBStcokDiff` → `借券賣出還券張數`（FCHIP、TCHIP）
- `SBUnits` → `借券賣出張數`（FCHIP、TCHIP）
- `SBuyAmount` → `投信交易買進金額`（TOPTION）
- `SBuyLots` → `投信交易買口`（TOPTION）
- `Sdifference` → `投信買賣超`（FCHIP、TCHIP）
- `SdifferenceonStock` → `投信買賣超張數`（TCHIP）
- `SecuredCB` → `擔保品`（SYMBOLINFO）
- `SellingExpanseRatio／CostOfGoodsSold` → `銷售費用比`（FFINANCE）
- `SeqNo` → `當日序號`（TVOLUME）
- `SharesUnderCentralCustody` → `集保張數`（FCHIP）
- `SharesUnderCentralCustody％` → `集保張數佔發行張數百分比`（FCHIP）
- `SHARPE_1Y` → `1年夏普指數`（FFINANCE）
- `ShortBranches` → `分公司賣出家數`（FCHIP、TCHIP）
- `ShortSaleFinalRecallDate` → `融券最後回補日`（FEVENT、TEVENT）
- `ShortSaleNew` → `融券增減張數`（FCHIP）
- `Shortsalenew` → `融券增減張數`（TCHIP）
- `ShortSaleRecall` → `融券買進張數`（FCHIP、TCHIP）
- `ShortSaleRemain` → `融券餘額張數`（FCHIP）
- `Shortsaleremain` → `融券餘額張數`（TCHIP）
- `Shortsaleremain／Capital` → `融券餘額佔股本比例`（FCHIP）
- `ShortSales` → `融券賣出張數`（FCHIP、TCHIP）
- `ShortSalesRS` → `現券償還張數`（FCHIP、TCHIP）
- `ShortSale／Margin` → `券資比`（FCHIP、TCHIP）
- `ShortSecurityFirms` → `賣出公司家數`（FCHIP、TCHIP）
- `ShortSellStock` → `可放空`（SYMBOLINFO）
- `ShortSell％` → `融券使用率`（FCHIP、TCHIP）
- `Short－TermBorrowing` → `短期借款`（FFINANCE）
- `SimulatedTradeDate` → `試搓成交日期`（QUOTE）
- `SimulatedTradePrice` → `試搓成交價`（QUOTE）
- `SimulatedTradeTime` → `試搓成交時間`（QUOTE）
- `SimulatedTradeVolume` → `試搓成交量`（QUOTE）
- `SLongOI` → `投信買方未平倉口數`（TOPTION）
- `SLongOIAmount` → `投信買方未平倉金額`（TOPTION）
- `SoldAverageAtOpen` → `開盤賣均`（QVOLUME）
- `SoldLotsAtOpen` → `開盤委賣`（QVOLUME）
- `SoldTickAtOpen` → `開盤賣筆`（QVOLUME）
- `Spread` → `價差`（QPRICE）
- `SSAmount` → `投信賣出金額`（TCHIP）
- `SSellAmount` → `投信交易賣出金額`（TOPTION）
- `SSellLots` → `投信交易賣口`（TOPTION）
- `Ssharesheld` → `投信持股`（FCHIP、TCHIP）
- `Ssharesheldratio` → `投信持股比例`（FCHIP、TCHIP）
- `SShortOI` → `投信賣方未平倉口數`（TOPTION）
- `SShortOIAmount` → `投信賣方未平倉金額`（TOPTION）
- `StdDev` → `標準差`（FPRICE）
- `Stockbuyvalue` → `庫藏股實際買回張數`（FCHIP、TCHIP）
- `StockDividend` → `股票股利`（FBASIC）
- `StockDividendYield` → `股票股利殖利率`（FBASIC）
- `StockDividend／TotalDividend` → `股票股利佔股利比重`（FBASIC）
- `Stockenddate` → `庫藏股結束日期`（FEVENT、TEVENT）
- `Stockestivalue` → `庫藏股預計買回張數`（FCHIP、TCHIP）
- `Stockstartdate` → `庫藏股開始日期`（FEVENT、TEVENT）
- `StockTotalValue` → `庫藏股申請總市值`（TCHIP）
- `StopConvertingED` → `停止轉換結束日`（FEVENT、TEVENT）
- `StopConvertingSD` → `停止轉換起始日`（FEVENT、TEVENT）
- `Stotalbuy` → `投信買張`（FCHIP、TCHIP）
- `Stotalsell` → `投信賣張`（FCHIP、TCHIP）
- `StrikePrice` → `履約價`（QOPTION、SYMBOLINFO）
- `StrongWeak` → `強弱指標`（TPRICE）
- `SumAskSize` → `總委賣`（QFIVE）
- `SumAttention` → `累計異常注意股`（SYMBOLINFO）
- `SumBidSize` → `總委買`（QFIVE）
- `TargetChange` → `標的漲跌`（QOPTION）
- `TargetChangeRatio` → `標的漲跌幅`（QOPTION）
- `TargetPrice` → `標的價格`（QOPTION）
- `Tax Rate` → `有效稅率`（FFINANCE）
- `TheoreticalPrice` → `理論價`（QOPTION、TOPTION）
- `TickGroup` → `撮合群組`（TA）
- `TickVolume` → `單量`（QOFTEN）
- `Time` → `成交時間`（QOFTEN）
- `Time` → `時間`（TOFTEN）
- `TimesInterestEarne` → `利息保障倍數`（FFINANCE）
- `TimeValue` → `時間價值`（QOPTION、TOPTION）
- `ToGDPRatio` → `GDP比例`（TVOLUME）
- `TotalAmount` → `成交金額(元)`（QVOLUME）
- `TotalAskMatchTx` → `累賣成筆`（TVOLUME）
- `TotalAskTx` → `累委賣筆`（TVOLUME）
- `TotalAssets` → `資產總額`（FFINANCE）
- `TotalAssetTurnover` → `總資產週轉率(次)`（FFINANCE）
- `TotalBidMatchTx` → `累買成筆`（TVOLUME）
- `TotalBidTx` → `累委買筆`（TVOLUME）
- `TotalBranches` → `市場總分點數`（TCHIP）
- `TotalCurrentAssets` → `流動資產`（FFINANCE）
- `TotalCurrentLiabilities` → `流動負債`（FFINANCE）
- `TotalDividend` → `股利合計`（FBASIC）
- `TotalEquity` → `股東權益總額`（FFINANCE）
- `TotalFixedAssets` → `固定資產`（FFINANCE）
- `TotalInTicks` → `內盤成交次數`（FVOLUME、TVOLUME）
- `TotalLiabilities` → `負債總額`（FFINANCE）
- `TotalLiabilities＆Equity` → `負債及股東權益總額`（FFINANCE）
- `TotalMarketValue` → `總市值(元)`（FBASIC、TBASIC）
- `TotalMatchTx` → `累成交筆`（TVOLUME）
- `TotalNonOperatingIncome` → `營業外收入合計`（FFINANCE）
- `TotalOtherAssets` → `其他資產`（FFINANCE）
- `TotalOutTicks` → `外盤成交次數`（FVOLUME、TVOLUME）
- `TotalSharesHeldPeople` → `總持股人數`（FCHIP、TCHIP）
- `TotalSharesOutstanding` → `總流通在外股數`（FFINANCE）
- `TotalTicks` → `總成交次數`（FVOLUME、QVOLUME、TVOLUME）
- `TotalTransaction` → `總成交筆數`（FVOLUME）
- `TR` → `真實範圍`（FPRICE）
- `TradeValue` → `成交金額(億)`（FOFTEN）
- `TradeValue` → `成交金額(元)`（FVOLUME、TOFTEN）
- `TradeVolumeAtAsk` → `外盤量`（FVOLUME、TOFTEN）
- `TradeVolumeAtBid` → `內盤量`（FVOLUME、TOFTEN）
- `TradingCurrency` → `交易幣別`（SYMBOLINFO）
- `TreasuryStock` → `庫藏股票帳面值`（FFINANCE）
- `TrueRange` → `真實範圍`（FPRICE）
- `TR％` → `真實範圍波幅`（FPRICE）
- `TurnOverRatio` → `週轉率`（FCHIP）
- `TW50BidTickCountXL` → `TW50大單成交次數`（TMARKET）
- `TW50BidVolumePriceXLTrend` → `TW50大單買進金額`（TMARKET）
- `TW50BigSharesBidAskPower` → `TW50大戶買賣力`（TMARKET）
- `TW50BullKSecurities` → `TW50紅K家數`（TMARKET）
- `TW50KDLongShortSecurities` → `TW50KD多空家數`（TMARKET）
- `TW50MALongShortSecurities` → `TW50均線多空家數`（TMARKET）
- `TW50MTMLongShortSecurities` → `TW50MTM多空家數`（TMARKET）
- `TW50NewHighSecurities` → `TW50創新高家數`（TMARKET）
- `TW50NewLowSecurities` → `TW50創新低家數`（TMARKET）
- `TW50PriceUpSecurities` → `TW50價格上漲家數`（TMARKET）
- `TW50UpTrendSecurities` → `TW50上昇趨勢家數`（TMARKET）
- `UDIndicator` → `騰落指標`（TMARKET）
- `UnappropriatedRetainedEarnings` → `未分配盈餘`（FFINANCE）
- `Underlying` → `標的物`（SYMBOLINFO）
- `UnearnedRelatedSale` → `聯屬公司間未實現銷貨`（FFINANCE）
- `UpLimit` → `漲停價`（FPRICE、TOFTEN）
- `UpLimitAskTx` → `漲停委賣筆數`（FVOLUME、TVOLUME）
- `UpLimitAskUnits` → `漲停委賣數量`（FVOLUME、TVOLUME）
- `UpLimitBidTx` → `漲停委買筆數`（FVOLUME、TVOLUME）
- `UpLimitBidUnits` → `漲停委買數量`（FVOLUME、TVOLUME）
- `UpLimitSecs` → `漲停家數`（QMARKET、TMARKET）
- `UpSecurities` → `上漲家數`（QMARKET、TMARKET）
- `UpStreamPriceIndex` → `上游股價指標`（FPRICE）
- `UpVolume` → `上漲量`（FVOLUME、TVOLUME）
- `v` → `成交量`（FOFTEN、TOFTEN）
- `VolaIndex` → `波動性指數`（TOPTION）
- `Volatility` → `波動率`（FPRICE、QOPTION、TOPTION）
- `VolatilityDiff` → `波動率差額`（QOPTION）
- `Volume` → `成交量`（FOFTEN、TOFTEN）
- `VolumeAtClose` → `收盤量`（FVOLUME）
- `VolumeAtOpen` → `開盤量`（FVOLUME）
- `VolumeRatio` → `量比`（QVOLUME、TVOLUME）
- `WeightedAverageCapitalStock` → `加權平均股數`（FFINANCE）
- `WeightOfMarket` → `佔全市場成交量比`（FVOLUME）
- `WeightOfTSE` → `佔大盤成交量比`（FVOLUME）
- `WithBearWarrant` → `有熊證`（SYMBOLINFO）
- `WithCallWarrant` → `有認購權證`（SYMBOLINFO）
- `WithCattleWarrant` → `有牛證`（SYMBOLINFO）
- `WithConvertibleBond` → `有可轉債`（SYMBOLINFO）
- `WithFuture` → `有期貨`（SYMBOLINFO）
- `WithOption` → `有選擇權`（SYMBOLINFO）
- `WithPutWarrant` → `有認售權證`（SYMBOLINFO）
- `WorkingCapital` → `營運資金`（FFINANCE）
- `YearlyReturnRate` → `年報酬率`（FFINANCE）
- `Yield` → `殖利率`（FOFTEN、TBASIC）
- `YOY％－FixedAssets` → `固定資產成長率`（FFINANCE）
- `YOY％－NetIncome` → `稅後淨利成長率`（FFINANCE）
- `YOY％－OperatingIncome` → `營業利益成長率`（FFINANCE）
- `YOY％－Pre－TaxIncome` → `稅前淨利成長率`（FFINANCE）
- `YOY％－Sales` → `營收成長率`（FFINANCE）
- `YOY％－TotalAssets` → `總資產成長率`（FFINANCE）
- `YOY％－TotalEquity` → `淨值成長率`（FFINANCE）
- `上漲成交量` → `上漲量`（FVOLUME）
- `下跌成交量` → `下跌量`（FVOLUME）
- `不動產廠房及設備` → `固定資產`（FFINANCE）
- `今日漲停價` → `漲停價`（QPRICE）
- `今日跌停價` → `跌停價`（QPRICE）
- `借券賣出庫存異動張數` → `借券賣出還券張數`（FCHIP、TCHIP）
- `停業單位損益` → `停業部門損益`（FFINANCE）
- `億元市值` → `總市值(億)`（QBASIC）
- `億元股本` → `股本(億)`（QBASIC）
- `億元股本` → `財報股本(億)`（FBASIC、TBASIC）
- `內盤金額` → `內盤量`（TOFTEN）
- `其他非流動資產` → `其他資產`（FFINANCE）
- `加權平均股本` → `財報股本(億)`（FBASIC、TBASIC）
- `即時上漲家數` → `上漲家數`（QMARKET）
- `即時下跌家數` → `下跌家數`（QMARKET）
- `即時委買張數` → `累計委買`（QVOLUME）
- `即時委賣張數` → `累計委賣`（QVOLUME）
- `即時成交張數` → `累計成交`（QVOLUME）
- `即時漲停家數` → `漲停家數`（QMARKET）
- `即時資金流向` → `成交比重`（QVOLUME）
- `即時跌停家數` → `跌停家數`（QMARKET）
- `即期每股盈餘` → `每股盈餘`（QFINANCE）
- `即期股東報酬率%` → `股東權益報酬率`（QFINANCE）
- `因子_QMJ安全因子` → `因子_QMJ安全`（FFINANCE）
- `因子_QMJ獲利因子` → `因子_QMJ獲利`（FFINANCE）
- `因子_偏態係數因子` → `因子_偏態係數`（FFINANCE）
- `因子_偏態係數因子(以實現損益為基準)` → `因子_實現損益偏態係數`（FFINANCE）
- `因子_動能因子(以前11個月報酬為基準)` → `因子_一年動能`（FFINANCE）
- `因子_動能因子(以前52週高價為基準)` → `因子_最高價動能`（FFINANCE）
- `因子_動能因子(以前7~12月報酬為基準)` → `因子_半年動能因子`（FFINANCE）
- `因子_帳面市值比因子` → `因子_帳面市值比`（FFINANCE）
- `因子_彩券型需求因子` → `因子_彩券型需求`（FFINANCE）
- `因子_流動性因子(以平均日週轉率為基準)` → `因子_日週轉率流動性`（FFINANCE）
- `因子_流動性因子(以成交值為基準)` → `因子_成交值流動性`（FFINANCE）
- `因子_流動性因子(以股票月週轉率標準差為基準)` → `因子_月週轉率流動性`（FFINANCE）
- `因子_淨營運資產因子` → `因子_淨營運資產`（FFINANCE）
- `因子_潛在上檔報酬比率因子` → `因子_潛在上檔報酬比`（FFINANCE）
- `因子_特質波動度因子` → `因子_特質波動度`（FFINANCE）
- `因子_獲利因子(以前一年獲利為基準)` → `因子_前一年獲利`（FFINANCE）
- `因子_獲利因子(以前三年獲利為基準)` → `因子_前三年獲利`（FFINANCE）
- `因子_獲利因子(以前兩年獲利為基準)` → `因子_前兩年獲利`（FFINANCE）
- `因子_現金流量波動度因子` → `因子_現金流量波動度`（FFINANCE）
- `因子_股票發行量因子` → `因子_股票發行量`（FFINANCE）
- `因子_貝他因子` → `因子_貝他值`（FFINANCE）
- `因子分數_QMJ安全因子` → `因子分數_QMJ安全`（FFINANCE）
- `因子分數_QMJ獲利因子` → `因子分數_QMJ獲利`（FFINANCE）
- `因子分數_偏態係數因子` → `因子分數_偏態係數`（FFINANCE）
- `因子分數_偏態係數因子(以實現損益為基準)` → `因子分數_實現損益偏態係數`（FFINANCE）
- `因子分數_動能因子(以前11個月報酬為基準)` → `因子分數_一年動能`（FFINANCE）
- `因子分數_動能因子(以前52週高價為基準)` → `因子分數_最高價動能`（FFINANCE）
- `因子分數_動能因子(以前7~12月報酬為基準)` → `因子分數_半年動能因子`（FFINANCE）
- `因子分數_帳面市值比因子` → `因子分數_帳面市值比`（FFINANCE）
- `因子分數_彩券型需求因子` → `因子分數_彩券型需求`（FFINANCE）
- `因子分數_流動性因子(以平均日週轉率為基準)` → `因子分數_日週轉率流動性`（FFINANCE）
- `因子分數_流動性因子(以成交值為基準)` → `因子分數_成交值流動性`（FFINANCE）
- `因子分數_流動性因子(以股票月週轉率標準差為基準)` → `因子分數_月週轉率流動性`（FFINANCE）
- `因子分數_淨營運資產因子` → `因子分數_淨營運資產`（FFINANCE）
- `因子分數_潛在上檔報酬比率因子` → `因子分數_潛在上檔報酬比`（FFINANCE）
- `因子分數_特質波動度因子` → `因子分數_特質波動度`（FFINANCE）
- `因子分數_獲利因子(以前一年獲利為基準)` → `因子分數_前一年獲利`（FFINANCE）
- `因子分數_獲利因子(以前三年獲利為基準)` → `因子分數_前三年獲利`（FFINANCE）
- `因子分數_獲利因子(以前兩年獲利為基準)` → `因子分數_前兩年獲利`（FFINANCE）
- `因子分數_現金殖利率因子` → `因子分數_現金殖利率`（FFINANCE）
- `因子分數_現金流量波動度因子` → `因子分數_現金流量波動度`（FFINANCE）
- `因子分數_股東權益報酬率因子` → `因子分數_股東權益報酬率`（FFINANCE）
- `因子分數_股票發行量因子` → `因子分數_股票發行量`（FFINANCE）
- `因子分數_貝他因子` → `因子分數_貝他值`（FFINANCE）
- `國外機構報表換算差額` → `外幣換算調整數`（FFINANCE）
- `均買口數` → `委買均`（TVOLUME）
- `均買張數` → `委買均`（TVOLUME）
- `均賣口數` → `委賣均`（TVOLUME）
- `均賣張數` → `委賣均`（TVOLUME）
- `外盤金額` → `外盤量`（TOFTEN）
- `外資持股張數` → `外資持股`（TCHIP）
- `外資持股比重` → `外資持股比例`（FCHIP）
- `委買口數` → `累計委買`（TVOLUME）
- `委買張數` → `累計委買`（TVOLUME）
- `委賣口數` → `累計委賣`（TVOLUME）
- `委賣張數` → `累計委賣`（TVOLUME）
- `成交值` → `成交金額(元)`（QVOLUME）
- `成交張數` → `累計成交`（TVOLUME）
- `成交金額` → `成交金額(億)`（FOFTEN）
- `成交金額` → `成交金額(元)`（TOFTEN）
- `投信持股張數` → `投信持股`（TCHIP）
- `投資收入／股利收入` → `股利收入`（FFINANCE）
- `折舊性FA成長率` → `固定資產成長率`（FFINANCE）
- `撮合序號` → `撮合群組`（TA）
- `最佳委買` → `委買`（QFIVE）
- `最佳委賣` → `委賣`（QFIVE）
- `最新股本` → `股本(億)`（FBASIC）
- `期權開盤委買` → `開盤委買`（TVOLUME）
- `期權開盤委賣` → `開盤委賣`（TVOLUME）
- `標的漲幅百分比` → `標的漲跌幅`（QOPTION）
- `歸屬母公司淨利(損)` → `本期稅後淨利`（FFINANCE）
- `每人營收` → `員工平均營業額(千元)`（FFINANCE）
- `法人持股張數` → `法人持股`（TCHIP）
- `營收年增率%` → `營收年增率`（QFINANCE）
- `營收期增率%` → `營收期增率`（QFINANCE）
- `當日內盤量` → `內盤量`（QVOLUME）
- `當日外盤量` → `外盤量`（QVOLUME）
- `當日振幅` → `振幅`（QPRICE）
- `當日漲幅%` → `漲跌幅`（QPRICE）
- `當沖張數` → `資券互抵張數`（TCHIP）
- `發行張數` → `發行張數(萬張)`（FBASIC）
- `盤後整股成交量` → `盤後量`（TVOLUME）
- `盤後零股成交量` → `零股量`（FVOLUME）
- `累計買筆` → `累委買筆`（QVOLUME）
- `累計賣筆` → `累委賣筆`（QVOLUME）
- `總市值` → `總市值(億)`（FOFTEN）
- `總市值` → `總市值(元)`（TBASIC）
- `總股東人數` → `總持股人數`（FCHIP、TCHIP）
- `總負債/總淨值` → `負債對淨值比率`（FFINANCE）
- `繼續營業單位損益` → `經常利益`（FFINANCE）
- `股息` → `現金股利`（FBASIC）
- `自營商持股張數` → `自營商持股`（TCHIP）
- `警示股` → `處置股`（SYMBOLINFO）
- `資券比` → `券資比`（TCHIP）
- `金融資產減損損失` → `投資跌價損失`（FFINANCE）
- `金融資產減損迴轉利益` → `投資跌價損失回轉`（FFINANCE）
- `非流動負債` → `長期負債`（FFINANCE）
- `預付設備款` → `未完工程及預付款`（FFINANCE）
- `預收款項` → `合約負債`（FFINANCE）
- `％OfEndorsementsGuarantees` → `背書保證佔淨值比`（FFINANCE）
- `％OfLoanBalance` → `資金貸放佔淨值比`（FFINANCE）

# Task 170 - 修正 check-skill run 261126.2 在 chinese 找到的 5 個既有問題

**Status**：
- 完成——5 項與 run 261126.3 新找到的 6 項都修好；`/check-skill chinese` run 261126.4 的 6 個 check 都 ✅，沒有 entry

**Goal**：
- chinese 的 SKILL.md、README.md、三個 script 與中文版，解決 check-skill run 261126.2 的 1.1、4.1、4.3、5.1、6.1：
  - 1.1 與 4.1：`# MUST FOLLOW` 不再自己抄一份 keep-English list 的規則，改成一行 Obey。
  - 4.3：單獨的「twin」與 **TW twin** 的關係寫清楚。
  - 5.1：script 解讀相對路徑的方式與 SKILL.md 的說法一致。
  - 6.1：Dataflow 的 `S1 --> INV` 改成藍色，linkStyle 與圖例跟著改。
- `/check-skill chinese` 對這 5 項不再報出問題。

**Raised**：
- 2026-11-26，[[Task 168]] 跑 `/check-skill chinese`（run 261126.2）時找到；使用者決定不在 168 修，另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 168]] - check_parity.py 比對中文版的技術用字與英文版的 Technical words | 跑 check-skill 時找到這 5 項。 |
| [[Task 171]] - check-skill 加上比對 step 指示與 script 行為的 criterion | 本 task 背景中的兩個 checker 盲點，使用者決定另開。 |

## 1. 背景

- check-skill run 261126.2 的結果在 `checkpoints/check-skill/261126.2/`：entries.json 與 review page。
- 1.1（recommendation，criterion 1.4）：`# MUST FOLLOW` 沒有 tw-keep-english.md 的 Obey 行（SKILL.md:101）。
- 4.1（issue，criterion 4.4）：`# MUST FOLLOW` 自己寫了 keep-English list 的規則，只有兩個條件，清單有三個，少了「It is the name of a command」（SKILL.md:103）。
  1.1 與 4.1 是同一個原因。
- 4.3（recommendation，criterion 4.4）：「the twin」是 **TW twin** 的第二個名字，約 40 處；選項 (a) 都改成 **TW twin**，選項 (b) 在 glossary 定義單獨的 twin 就是 TW twin，check-skill 建議 (b)。
- 5.1（recommendation，criterion 5.8）：`scan_md.py:240`、`check_parity.py` 的 `--en`/`--tw`、`diff_md.py:327` 以目前目錄解讀相對路徑，SKILL.md 卻說路徑相對於 workspace。
- 6.1（recommendation，criterion 6.2）：README 的 Dataflow 中 `S1 --> INV` 是黑色，linkStyle 缺第 13 個箭頭，圖例說「兩個箭頭」。
- run 261126.3 另外記了 3 個 checker 盲點，使用者決定只記在這裡：criterion 5.2 不追蹤 prompt 給的路徑在指令中的分隔符號；criterion 1.12 不比對 Files Each Step Uses 的樹中每個 step 讀什麼（README.md:162 的 Step 2 沒有列 TW twin）；`undefined_names` 把 SKILL.md 句首的「Two Chinese」當成名稱。
- run 261126.4 再記了一次同類的盲點：Step 3 說只要有 template 就檢查 shared line，`check_parity.py` 卻只在 line for line 時檢查；這是 [[Task 171]] 要找的那一類。
- check-skill 也指出兩個 checker 的盲點，本 task 不處理：沒有 criterion 比對「parity script 要求的格式」與「寫 twin 的 step 給的指示」，也沒有 criterion 比對「step 說 script 檢查什麼」與「script 實際檢查什麼」。

## 2. 結論

- 原本的 5 項都修好了：
  - 1.1／4.1：`# MUST FOLLOW` 改成一行 Obey [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md)，只說遵守什麼，不帶清單的規則與理由。
  - 4.3：**TW twin** 的定義加上「單獨的 twin 一律指 TW twin，別的 twin 一律帶說明是誰的 twin 的字」。
  - 5.1：`scan_md.py`、`check_parity.py`、`diff_md.py` 的相對路徑相對於 workspace root；在 macOS 與 Linux 上 `\` 也當作分隔符號。
  - 6.1：Dataflow 的箭頭 13 改成藍色。
- 第一次重跑（run 261126.3）找到 6 個新問題，其中 3 個是第一次修改帶出的，都在本 task 修完：
  - template 的 twin 不再寫成 TW twin；Step 2 照清單的「Adding a term」一節加 term；刪掉重述 run-data-rules.md 的 `result: stopped`；箭頭 22 與 37 也改成藍色。
- run 261126.4：6 個 check 都 ✅，0 個 issue、0 個 recommendation。
- 記錄 chinese/SKILL.md 的 24 份 README 與記錄 `diff_md.py` 的 check-md-deps README 都讀過、重記；CHANGES.md 有一筆給 Forge。
- 兩個舊盲點另開 [[Task 171]]；run 261126.3 與 261126.4 的其他 checker 盲點只記在 `1. 背景`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 5 項 finding 現在的位置與內容，以及 chinese 的 README 的 When the Skill Is Changed 要求的改動與檢查。

### 收集的資料

- 1.1／4.1：`SKILL.md:101-104`、`SKILL-tw.md:105-108`，仍只有兩個條件；tw-keep-english.md「The rule」有三個，第三個是「It is the name of a command」。
- 4.3：SKILL.md 的 body 寫 **TW twin** 38 次，單獨的 twin 90 次；多數指 TW twin，其他的已帶限定詞（the template's twin、the baseline twin、whose twin、the next twin），只有 `SKILL.md:93` 的「has no twin」指 template 的 twin 卻沒有限定詞。
- 5.1：`scan_md.py` 的 `--file`、`--keep`，`check_parity.py` 的 `--en`、`--tw`、`--keep`，`diff_md.py` 的 `--en`、`--tw` 都以目前目錄讀；`check_rsdc.py` 已有 `workspace_root()` 與 `from_root()`，做法與 run-data-rules.md 相同。
  別的 skill（check-md-deps 的 `scan_md_deps.py`）呼叫時給絕對路徑，不受影響。
- 6.1：`README.md:94` 與 `README-tw.md:94` 的 linkStyle 沒有 13；第 13 個箭頭是第 68 行的 `S1 --> INV`，圖例在第 110 行。
- README 的 When the Skill Is Changed：改 SKILL.md 要改 SKILL-tw.md；改 script 要對照 Step 1、Step 3 的說法；記錄 chinese/SKILL.md 的 README 會變成 CHANGED，要讀過再重記；記錄 `diff_md.py` 的有 check-md-deps 的 README。
  檢查有四項：兩對 `check_parity.py`、`depends_on.py check`、`/check-skill chinese`、在暫存目錄試跑 FULL 與 INCREMENTAL。

### 要問使用者的問題

- ✅ 4.3 選 (a) 或 (b)。
- ✅ 1.1／4.1 的 Obey 行用 check-skill 的寫法嗎。
- ✅ 5.1 的 script 怎麼解讀相對路徑。
- ✅ 6.1 照 check-skill 的修法改嗎。
- ✅ 兩個 checker 盲點要不要另開 task。
- ✅ 要不要寫 CHANGES.md。
- ✅ 怎麼驗證、commit。
- ✅ check-skill run 261126.3 的 6 個新 entry，哪些在本 task 修。
- ✅ 新 4.3 的理由句、新 4.2、新 4.4、新 6.1 照 check-skill 的修法嗎。
- ✅ 新 5.1 (a) 換斜線只換相對路徑，還是所有路徑。
- ✅ run 261126.3 的 3 個新 checker 盲點怎麼處理。

### 使用者的回答

- 4.3：選 (b)，在 **TW twin** 的定義加一句。
- 1.1／4.1：照 check-skill 的寫法，保留下面的理由句。
- 5.1：相對路徑相對於 workspace root；SKILL.md 不改。
- 6.1：照修法改。
- 盲點：另開 [[Task 171]]。
- CHANGES.md：寫一筆。
- 驗證：跑 README 的四項檢查（含再跑 `/check-skill chinese`），重記各 README，一個 commit。
- run 261126.3 的 6 個新 entry 都在本 task 修完，再跑一次 check-skill。
- 新 4.3：照 check-skill 改 Obey 行，刪掉理由句（改掉第一輪「保留理由句」的決定）。
- 新 4.2、新 4.4、新 6.1：照 check-skill 的修法。
- 新 5.1：選 (a)，所有路徑都把 `\` 換成 `/`。
- 3 個新 checker 盲點：只記在本 task，不開 task。

## 4. 要做的

- ✅ Step 1 - 1.1／4.1：SKILL.md 與 SKILL-tw.md 的 keep-English 規則換成 Obey 行，保留理由句。
- ✅ Step 2 - 4.3：**TW twin** 的定義加一句「單獨的 twin 就是 TW twin，別的 twin 帶限定詞」，改 `SKILL.md:93` 的「has no twin」。
- ✅ Step 3 - 5.1：三個 script 的相對路徑改成相對於 workspace root。
- ✅ Step 4 - 6.1：README 與 README-tw 的 linkStyle 加 13，圖例改成三個箭頭。
- ✅ Step 5 - 重記記錄 chinese/SKILL.md、README.md 與三個 script 的 header quote；寫 CHANGES.md。
- ✅ Step 6 - 跑 README 的四項檢查，含 `/check-skill chinese`。
  - ✅ run 261126.3：1.1、5.1、6.1 與 4.3 不再報出；4.1 修了一半；另有 6 個新 entry（4 個 issue、2 個 recommendation）。
  - ✅ 修 run 261126.3 的 6 個 entry：template 的 twin 不再寫成 TW twin（新 4.1）、刪掉重述的 `result: stopped`（新 4.2）、Obey 行不帶清單的規則（新 4.3）、Step 2 指向「Adding a term」（新 4.4）、`from_root()` 換斜線（新 5.1）、箭頭 22 與 37 改藍色（新 6.1）。
  - ✅ 再跑一次 `/check-skill chinese`：run 261126.4，6 個 check 都 ✅，沒有 entry。
- ✅ Step 7 - 開 [[Task 171]]。

## 5. 驗證

- `/check-skill chinese` 對 1.1、4.1、4.3、5.1、6.1 不再報出問題。
- chinese 的 SKILL.md 與 README.md，`check_parity.py` 都是 0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 修一項 finding 時加的句子，可能自己又成為一項 finding：例如 Obey 行後半句仍是清單規則的副本，新的 twin 定義讓兩處 TW twin 變成用錯。
  改完要再跑一次 check-skill。

## 7. 日誌

### 2026-11-26

#### 當天摘要

- 提出
  - [[Task 168]] 跑 `/check-skill chinese`（run 261126.2）找到 5 個既有問題，使用者決定另開本 task。
- 收集資料與問問題
  - 對過 5 項的現況；兩輪問題決定 4.3 選 (b)、Obey 行照 check-skill、路徑相對於 workspace root、6.1 照修法、兩個盲點另開 [[Task 171]]、寫 CHANGES.md、修完再跑 check-skill。
- 修改與第一次重跑
  - 改 chinese 的 SKILL.md、README.md、三個 script 與中文版；parity、depends_on 與暫存目錄試跑都通過。
  - run 261126.3：4 項不再報出，4.1 修了一半，另有 6 個新 entry。
- 第二輪修改與第二次重跑
  - 使用者選擇 6 項全在本 task 修；再問一輪後照 check-skill 修完，3 個新盲點只記在本 task。
  - run 261126.4：6 個 check 都 ✅；重記 25 份 README，CHANGES.md 補完。

#### 當天成果

- 狀態：完成——5 項與 run 261126.3 新找到的 6 項都修好；`/check-skill chinese` run 261126.4 的 6 個 check 都 ✅，沒有 entry
- 開了 [[Task 171]]。

**表 1：各 run 的 issue 與 recommendation**

| Run | Issue | Recommendation |
| --- | --- | --- |
| 261126.2 | 2 | 4 |
| 261126.3 | 4 | 2 |
| 261126.4 | 0 | 0 |

### 2026-11-27

#### 當天摘要

- 改格式
  - 1 張表格補上 `**表 N：<name>**` 名稱行，表格的內容沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——5 項與 run 261126.3 新找到的 6 項都修好；`/check-skill chinese` run 261126.4 的 6 個 check 都 ✅，沒有 entry

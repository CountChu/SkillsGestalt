# Task 118 - 修正 check-skill run 261113.4 找到的 2 個 checker 缺陷

**Status**：
- 完成——2 個 checker 缺陷修好了，compile-skill 4.1 照 Step 6 修好了，表 4 其餘 4 項另開 [[Task 120]]；使用者決定不再重新檢查就結案。

**Goal**：
- 修好 check-skill run 261113.4 找到、記在第 3 章表 1 的 2 個 checker 缺陷。
  - 改之前與改之後的 facts 比對，只有預期的變化。
  - check-skill README 列的檢查都通過：`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷；它找到的 item 照 Step 6 處理。

**Raised**：
- 2026-11-14，[[Task 117]] 重新檢查時找到；使用者決定另開 task，讓 Task 117 修完它的 item 就能結案。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 117]] - 修正 check-skill run 261113.3 找到的 3 個 checker 缺陷 | 在它的重新檢查（run 261113.4）找到這些缺陷，記在它的表 4；它照 Step 6 修的 check-skill、compile-skill 與 gen-skill 在 Skills Dashboard 上會標著 needs check，留給本 task 第 4 章第 3 項的檢查清掉。 |
| [[Task 120]] - 修正 check-skill run 261114.1 找到的 4 個 checker 缺陷 | 表 4 的第 1、3、4、5 項記在那裡；它修好之後的檢查，清掉本 task 留下的 needs check。 |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 定期以 check-skill 檢查每個 skill 的 chore；這些缺陷修好之後，那個 chore 的結果更可靠。 |

## 1. 背景

[[Task 117]] 修好 check-skill 的 3 個 checker 缺陷之後，以 check-skill run 261113.4 再檢查 check-skill、compile-skill 與 gen-skill，6 個 check 全做。
那次報告另外列出 3 個 checker 缺陷：第 3 個是 Task 117 自己給準則 4.4 加的那行說窄了，在 Task 117 修好了；其餘 2 個記在本 task。
checker 缺陷是 check-skill 自己的問題：它讓 check 漏判或誤判，但不計入任何 skill 的 finding。
check-skill 不寫 MD report，那次的報告只在對話裡，所以每一項的重點都寫在第 3 章的表裡；行號是 commit `3f3901f` 的。

## 2. 結論

- 表 1 的 2 個 checker 缺陷修好了，修法見表 2；commit 是 `3d78906`，只在本機的 `m1`。
- 重新檢查（run 261114.1）：check-skill ✅ 0·0、compile-skill ⚠️ 0·1、gen-skill ✅ 0·0，三列的 needs check 都清掉了；表 1 的缺陷都沒有再出現，item 見表 3，新的 checker 缺陷見表 4。
- 表 4 第 2 項是本 task 給準則 4.7 加的修法沒說清楚，在本 task 補了一行；check-skill 因此在 Skills Dashboard 上又標了 needs check。
- 表 3 的 compile-skill 4.1 照 Step 6 修好了；commit 與這段紀錄是同一個，也只在本機的 `m1`。
- 表 4 的第 1、3、4、5 項另開 [[Task 120]]（`512c5ec`）。
- 使用者決定不再重新檢查就結案：Skills Dashboard 上 check-skill 與 compile-skill 標著 needs check，留給 [[Task 120]] 修好 checker 之後的那次檢查。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 1：run 261113.4 找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | `scan_skill.py:65` 的 `OPENING_SPAN` | 定義開頭的 code span 只有緊接在破折號或 the、a、an 之後，才記成 literal；準則 4.1 因此看不到這些檔名被直接寫出 | check-skill SKILL.md:55 **Skills Dashboard** 的 "the unstamped `skills.md`"，gen-skill SKILL.md:36 **Dependency Checker** 的 "the shared `depends_on.py`" |
| 2 | `scan_skill.py:73` 的 `TITLE_NAME`，準則 4.7 | 只找每個字都大寫開頭的名稱，含小寫字的粗體名稱從不檢查 | compile-skill SKILL.md:214 的 **Classification table**、:266 的 **Result table** |

- 那次執行讀過整份 `SKILL.md`，這兩處都沒有漏判：沒有直接寫出 `skills.md` 或 `depends_on.py` 的地方，兩個表格名稱也都在出現的地方定義了。

#### 修法

- 使用者確認了修法與措辭，以及 CHANGES.md 的一筆；commit 等重新檢查之後再決定。
- 改之前的 facts：以 HEAD 的掃描器掃描 23 個 common skill，留在沙盒的 run 991231.6。

**表 2：修法**

| 缺陷 | 改在哪裡 | 修法 |
| --- | --- | --- |
| 表 1 第 1 項 | `scan_skill.py` 的 `OPENING_SPAN` | 定義開頭的 code span 前面，除了冠詞或 this，還可以有一個形容詞或所有格，例如 "the shared `depends_on.py`"、"this skill's `draft.py`"；只允許一個字，因為兩個字會把 asd-ste 的 **findings file** 誤記成 `check_ste.py` |
| 表 1 第 2 項 | 準則 4.7、SKILL.md 裡 check 4 的輸入 | 準則 4.7 也讀整份 `SKILL.md`，判含小寫字的粗體名稱，並說開啟一條規則的粗體短句不是名稱；掃描器不改 |

- 第 2 項的另一個修法，是讓掃描器也記含小寫字、用在兩行以上的粗體名稱：試掃 23 個 skill 多出 46 個候選，約一半是規則句或報告標籤，而只用一行的 Result table 也不會列出；使用者選了準則的修法。
- 改之後的掃描（run 991231.9）與改之前比：15 個 term 多了 literal，例如 5 個 skill 的 **Dependency Checker** 記成 `depends_on.py`、check-skill 的 **Skills Dashboard** 記成 `skills.md`、asd-ste 的 **draft tool** 記成 `draft.py`；它們的 79 處使用都是 CONFIGURATION 的值、連結或指令。
  其他 fact 沒有變，check-skill 自己只多了這次編輯造成的行號與行文變化。
- 兩份 twin 經 chinese run 261114.5 與 261114.6 更新，parity 與 verify 都是 0 failure。
- CHANGES.md 在 2026-11-14 加了一筆：下次檢查時，4.1 與 4.7 可能多出 finding。
- 檢查：`scan_skill.py` 可以編譯；掃描 asd-ste、gen-skill 與 check-skill，README 沒有缺少的 heading 或 step；三組 twin 的 `check_parity.py` 沒有 `[FAIL]`；check-skill README 的 `depends_on.py check` 是 UNCHANGED；md-style 沒有改動。

#### 重新檢查

- 以 `/check-skill check-skill, compile-skill, gen-skill` 6 個 check 全做（run 261114.1，subagent 跑 Steps 0 到 5）。
  check-skill ✅ 0·0、compile-skill ⚠️ 0·1、gen-skill ✅ 0·0；三列的 needs check 都清掉了，[[Task 117]] 修的 item 都不見了。
- 表 1 的 2 個缺陷都沒有再出現：check-skill 的 **Skills Dashboard** 記到 `skills.md`，gen-skill 的 **Dependency Checker** 記到 `depends_on.py`；check 4 判了含小寫字的粗體名稱，例如 check-skill 的 **Skills table**、compile-skill 的 **Classification table** 與 **Result table**，都判為在引入它們的那一行定義了。

**表 3：run 261114.1 的 item**

| Skill | Item | 種類 | 問題 | 報告的修法 |
| --- | --- | --- | --- | --- |
| compile-skill | 4.1 | recommendation | Step 3 的 "the **Step Action** list the script printed" 把 **Contract Checker** 叫成 the script，而同一個 step 裡 the script 指的是 **Compiled Script**（準則 4.4） | SKILL.md:249 改成 "the **Contract Checker** printed"，SKILL-tw.md:242 跟著改 |

**表 4：重新檢查找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | `scan_skill.py:356` 的 term 比對與 :275，準則 4.3 | 標題裡的大寫被當成 term 的變體：只容許字首的大小寫與複數 | check-skill SKILL.md:230 的 "## Step 2 - Scan the Checked Skills" 被記成 **checked skill** 的變體 |
| 2 | 準則 4.7（本 task 加的那行） | 沒說引入粗體名稱並說明內容的那一行算不算定義；反過來讀，check-skill 的 Skill names、Check numbers 與 gen-skill 的 Skill name、Skill description、Workflow steps 都會是 issue | compile-skill SKILL.md:214 的 **Classification table**，照 SKILL-tmp.md:227 的 `**{STEP_2_TABLE} table** with columns` 引入 |
| 3 | 準則 4.4 | 沒說縮短的 term 算不算另一個名稱 | check-skill SKILL.md:104 的 "the dashboard"、compile-skill SKILL.md:240 的 "the script" 與 :180 的 "the source" |
| 4 | 準則 6.2 與 DFD.md:48 到 50 | step 把設定值或 rule doc 的文字寫進 record 時，6.2 要藍色、DFD.md 要黑色 | gen-skill README.md:55 與 check-skill README.md:52 的 `config.yaml` 箭頭、compile-skill README.md:67 的 compile SOP 箭頭 |
| 5 | check-skill README.md:213 | 沒有準則讀 README 的 When the Skill Is Changed；check-skill 自己的那一節列出 skill-writing.md 管的準則時，漏了 4.7 | README.md:213 只列 1.4、1.7、1.10 到 1.14 與 5.6 |

- 報告的判斷：縮短的 term 只要在那一段只指一個東西就接受，所以只判出 compile-skill 4.1；三個 `config.yaml` 與 compile SOP 的箭頭維持黑色。

#### 使用者的決定與 4.7 的補充

- 使用者決定：compile-skill 4.1 照 Step 6 修；表 4 第 2 項在本 task 修，引入行算定義；其餘 4 項另開新 task；先 commit 本 task 的修正；check-skill 的準則在檢查之後才改，所以替它標 needs check；Step 6 修完並 commit 後結案，不再重新檢查。
- 準則 4.7 加一行：引入粗體名稱並說明它內容的那一行就是它的定義，就像 SKILL-tmp.md 以 `**{STEP_2_TABLE} table** with columns` 引入表格，step 也這樣引入它解析的每個輸入；CHANGES.md 那一筆跟著補一句。
- twin 在 chinese run 261114.6 裡一起更新，parity 與 verify 都是 0 failure；Skills Dashboard 上 check-skill 標了 needs check。
- commit 本 task 的修正（`3d78906`），再以 [[Task 120]] 記下表 4 的第 1、3、4、5 項（`512c5ec`）；另一個 session 正在提 Task 119，所以新 task 用 120。

#### Step 6

- 照 check-skill 的 Step 6 修 compile-skill 4.1：SKILL.md:249 改成 "the **Step Action** list the **Contract Checker** printed"；SKILL-tw.md:242 經 chinese run 261114.7 跟著改，parity 與 verify 都是 0 failure。
- 檢查：compile-skill 四組 twin 的 `check_parity.py` 沒有 `[FAIL]`；README 的 `depends_on.py check` 是 UNCHANGED；md-style 沒有改動。
- compile-skill 在 Skills Dashboard 上標了 needs check；run 261114.1 的 run record 加了 Step 6。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

—

## 5. 驗證

- 改之前與改之後的 facts 比對：表 1 的例子出現在 facts 裡，其他 fact 沒有意外的變化。
- check-skill README 列的檢查都通過：掃描 asd-ste、gen-skill、check-skill，`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷。
- 結果：改之後的 facts 只多了預期的 literal；README 的檢查都通過；run 261114.1 沒有再列出表 1 的缺陷；見第 3 章。
- Step 6 之後沒有再跑 `/check-skill`：使用者決定留給 [[Task 120]]；也沒有跑 compile-skill 的沙盒測試，因為這次的修改不影響 Compiled Script 該是什麼。

## 6. 知識

—

## 7. 日誌

### 2026-11-14

#### 當天摘要

- 提出
  - 提出：[[Task 117]] 重新檢查（run 261113.4）時找到，使用者決定另開 task。
- 修兩個缺陷
  - 開始：使用者確認了 2 個缺陷的修法與措辭；改好掃描器、準則 4.7、SKILL.md、兩份 twin 與 CHANGES.md；開始重新檢查，還沒 commit；見第 3 章。
- 重新檢查
  - 重新檢查（run 261114.1）：表 1 的缺陷都沒有再出現；item 記在表 3，新的 checker 缺陷記在表 4；使用者決定修 compile-skill 4.1，表 4 第 2 項在本 task 補準則 4.7 一行，其餘另開新 task；commit 掃描器、準則、SKILL.md、兩份 twin 與 CHANGES.md；見第 3 章。
- 結案
  - 結案：照 Step 6 修好 compile-skill 4.1；表 4 第 1、3、4、5 項另開 [[Task 120]]；Skills Dashboard 上 check-skill 與 compile-skill 標著 needs check。

#### 當天成果

- 狀態：完成——2 個 checker 缺陷修好了，compile-skill 4.1 照 Step 6 修好了，表 4 其餘 4 項另開 [[Task 120]]；使用者決定不再重新檢查就結案。

### 2026-11-27

#### 當天摘要

- 改用語
  - 照 keep-English list，1 處譯成中文的 rule doc 改成英文，意思沒有改（[[Task 158.11]]）。

#### 當天成果

- 狀態：完成——2 個 checker 缺陷修好了，compile-skill 4.1 照 Step 6 修好了，表 4 其餘 4 項另開 [[Task 120]]；使用者決定不再重新檢查就結案。

### 2026-12-13

#### 當天摘要

- 改 Related 的標題
  - [[Task 54]] 的標題把 Chore 3 改成 chore recheck-skills，Related 表跟著改；意思沒有改。

#### 當天成果

- 狀態：完成——2 個 checker 缺陷修好了，compile-skill 4.1 照 Step 6 修好了，表 4 其餘 4 項另開 [[Task 120]]；使用者決定不再重新檢查就結案。

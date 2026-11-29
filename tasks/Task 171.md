# Task 171 - check-skill 加上比對 step 指示與 script 行為的 criterion

**Status**：
- 完成——check-skill 有了 1.20 與 1.21；run 261126.5 在 chinese 以兩條各報出一處，都已修好；run 261126.6 在 check-skill 找到的 8 個舊問題另開 [[Task 172]]

**Goal**：
- check-skill 的 checking-criteria.md 加上 criterion，找出兩種盲點：
  - parity script 要求的格式，與寫 twin 的 step 給的指示不一致。
  - step 說 script 檢查什麼，與 script 實際檢查什麼不一致。

**Raised**：
- 2026-11-26，[[Task 168]] 跑 `/check-skill chinese`（run 261126.2）時，check-skill 指出這兩個 checker 盲點；[[Task 170]] 問使用者後決定另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 170]] - 修正 check-skill run 261126.2 在 chinese 找到的 5 個既有問題 | 盲點記在它的背景，使用者決定另開本 task。 |
| [[Task 168]] - check_parity.py 比對中文版的技術用字與英文版的 Technical words | 這兩個盲點就是 168 的新比對碰到的。 |
| [[Task 156]] - check-skill 比對 MUST FOLLOW 與 Workflow 開頭跟 step 的動作 | 也是 check-skill 比對兩處說法的 criterion。 |
| [[Task 172]] - 修正 check-skill run 261126.6 在 check-skill 找到的 8 個問題 | 本 task 跑 `/check-skill check-skill` 時找到，使用者決定另開。 |

## 1. 背景

- check-skill run 261126.2 的 `checker_defects`（`checkpoints/check-skill/261126.2/entries.json`）：
  - 沒有 criterion 比對 parity script 要求的格式與寫 twin 的 step 給的指示：chinese 的 Step 3 第 12 項要求 twin 有一行 `> 技術用字：`，以 `、` 分隔、以 `。` 結尾，但當時 Step 2 沒有說這一行怎麼寫，要到 Step 3 失敗才知道規則。
  - 沒有 criterion 比對 step 說 script 檢查什麼與 script 實際檢查什麼：Step 3 說這一行「closed by `。`」，當時 `check_parity.py` 的 `TECH_TW_RE` 卻把 `。` 當成可有可無。
- 這兩處在 [[Task 168]] 已經修好；本 task 只讓 check-skill 以後能自己找到這類問題。

## 2. 結論

- [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 與中文版的 check 1 有兩條新 criterion：
  - 1.20 **Steps and the scripts they run**：step 說 script 會檢查、script 卻不檢查，或只在部分情況檢查，是 issue；script 給出、step 沒寫出或寫得不同的檢查、輸出、exit status 或檔案，是 recommendation；只列出部分例子、但對每個結果都做同一件事，不是 finding。
  - 1.21 **Formats that a later check requires**：後面 step 或同一個 step 的 script 要求的格式，寫檔的 step 與它遵守的 reference 都沒給出，是 recommendation。
  - check-skill 的 Step 3 輸入表在 check 1 那一列加上 1.20 與 1.21。
- run 261126.5 在 chinese 以 1.20 報出 shared line（Step 3 說只要指名 template 就檢查，script 只在 line for line 時檢查），以 1.21 報出章節引用（Step 2 沒說要照抄）；兩處都照使用者的選擇修了：
  - shared line：Step 3 與 parity check 的定義改成「source 沒有 frontmatter 而且指名了 template 時」。
  - 章節引用：Step 2 說 kept-English span 與每一個章節引用都逐字照搬。
- run 261126.6 在 check-skill 上，1.20 與 1.21 沒有找到東西；它的 8 個舊問題另開 [[Task 172]]。
- subagent 試用後回報兩處措辭不清，都補上了：1.20 的例子清單，1.21 的同一個 step。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ checking-criteria.md 現有的 criterion 中，最接近這兩種比對的是哪幾條，以及 check-skill 的 README 的 When the Skill Is Changed 要求的改動與檢查。

### 收集的資料

- 沒有一條 criterion 比對 step 的說法與 script 的行為：
  - 已經讀 script 的 criterion：1.15、1.18（step 執行的每一個 script）、1.19（script 裡的 step 編號）、5.3–5.5、5.8（平台與路徑），都不看 script 檢查什麼。
  - check 3 比對 description 與 workflow，規則是「workflow 是 ground truth」；本 task 的比對是「script 是 ground truth，step 的說法要改」。
  - [[Task 156]] 比對 `# MUST FOLLOW` 與 step，和本 task 是同一類比對的另一邊，但改的是不同的 criterion。
- Step 3 的輸入表（check-skill SKILL.md:316）列出 check 1 在 1.4、1.15、1.18 讀 script；新 criterion 要加進這一列。
- 一個現成的例子：chinese 的 Step 3（SKILL.md:371）說只要 source 指名 template 就檢查 shared line，但 `check_parity.py:555` 只在 line for line 時檢查；run 261126.4 把它記成 checker defect。
- 本 task 的兩個舊例子都在 [[Task 168]] 的 commit `0289cbac` 修好，沒有一個 commit 留著它們，驗證要用上面的現成例子，或在暫存目錄做一份有缺陷的副本。
- check-skill 的 README 的 When the Skill Is Changed：
  - checking-criteria.md 與中文版一起改；Step 3 的輸入表在 SKILL.md 與中文版；README 的 skill-writing.md 那一行列出 criterion 編號。
  - 檢查：`scan_skill.py` 跑 asd-ste、gen-skill、check-skill；三對 `check_parity.py`；`depends_on.py check`；`/check-skill check-skill`。

### 要問使用者的問題

- ✅ 兩種比對放進哪一個 check，是新 criterion 還是擴充現有的。
- ✅ 寫成幾條。
- ✅ 算 issue 還是 recommendation。
- ✅ 比對哪些說法。
- ✅ scan_skill.py 要不要收集新的 fact。
- ✅ 對哪些 skill 跑 check-skill 驗證。
- ✅ 新條在 chinese 報出的問題在本 task 修嗎。
- ✅ 要不要寫 CHANGES.md。

### 使用者的回答

- 放在 check 1，新的 1.20 與 1.21。
- 兩條：1.20 比對 step 說 script 做什麼與 script 實際做什麼；1.21 比對後面 step 的 script 檢查的格式與前面寫那份檔的 step 給的指示。
- 分情況：step 說會檢查、script 卻不檢查是 issue；script 做的比 step 說的多，或寫檔的 step 沒交代格式，是 recommendation。
- 比對 step 說的檢查（`[PASS]`、`[FAIL]`、`[WARN]` 的條件）、印出的內容、exit status 與寫的檔；不管程式內部怎麼做。
- 不收新的 fact，靠閱讀判斷，和 1.18 一樣。
- 驗證：`/check-skill chinese` 與 `/check-skill check-skill`。
- 新條在 chinese 報出的問題，在本 task 照使用者的選擇修。
- CHANGES.md 寫一筆。
- run 261126.5：chinese 的 shared line 選 (a) 改說法；章節引用照修法改 Step 2。
- 1.20 補上「例子清單」一句，1.21 包括同一個 step；severity 不加例外。
- run 261126.6 在 check-skill 找到的 7 個 issue 與 1 個 recommendation，另開 [[Task 172]]。

## 4. 要做的

- ✅ Step 1 - checking-criteria.md 與中文版加上 1.20 與 1.21。
- ✅ Step 2 - check-skill 的 SKILL.md 與中文版：Step 3 的輸入表在 check 1 那一列加上 1.20 與 1.21。
- ✅ Step 3 - 跑 README 的檢查：三個 skill 的 `scan_skill.py`、三對 `check_parity.py`、`depends_on.py check`，重記記錄這些檔案的 header quote。
- ✅ Step 4 - `/check-skill chinese`：新條報出 shared line 那一處；照使用者的選擇修。
- ✅ Step 5 - `/check-skill check-skill`：run 261126.6，新條沒找到東西；8 個舊問題另開 [[Task 172]]。
- ✅ Step 6 - 寫 CHANGES.md。

## 5. 驗證

- `/check-skill chinese` 以 1.20 報出 Step 3 的 shared line 那一處；修好之後再跑，不再報出。
- `/check-skill check-skill` 的每一個 check 沒有問題，或使用者對每個結果做了決定。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 新 criterion 寫好之後，先叫 subagent 照它判一次，再請它說哪裡讀起來不確定：1.20 的「列出部分例子」與 1.21 的「同一個 step」都是這樣找到的。

## 7. 日誌

### 2026-11-26

#### 當天摘要

- 提出
  - [[Task 170]] 問使用者後，決定把 run 261126.2 的兩個 checker 盲點另開本 task。
- 收集資料與問問題
  - 沒有 criterion 比對 step 的說法與 script 的行為；chinese 的 shared line 是現成的例子。
  - 兩輪 8 個問題：放 check 1 的 1.20 與 1.21、分情況定 severity、不收新 fact、驗證 chinese 與 check-skill、寫 CHANGES.md。
- 寫 criterion 與驗證
  - checking-criteria.md、check-skill 的 Step 3 輸入表與中文版改好；parity、`scan_skill.py` 與 `depends_on.py check` 都通過。
  - run 261126.5：chinese 以 1.20 與 1.21 各報出一處；run 261126.6：check-skill 上新條沒找到東西。
- 修 chinese 與補措辭
  - chinese 的 shared line 與章節引用照使用者的選擇修好，22 份 README 重記 chinese/SKILL.md。
  - 1.20 與 1.21 補上兩處措辭；check-skill 的 8 個舊問題另開 [[Task 172]]。

#### 當天成果

- 狀態：完成——check-skill 有了 1.20 與 1.21；run 261126.5 在 chinese 以兩條各報出一處，都已修好；run 261126.6 在 check-skill 找到的 8 個舊問題另開 [[Task 172]]
- check-skill 的 check 1 有 1.20 與 1.21。

**表 1：各 run 的 issue、recommendation 與新條報出的**

| Run | Skill | Issue | Recommendation | 新條報出 |
| --- | --- | --- | --- | --- |
| 261126.5 | chinese | 1 | 1 | 1.20、1.21 各一 |
| 261126.6 | check-skill | 7 | 1 | 無 |

### 2026-11-27

#### 當天摘要

- 改格式
  - 1 張表格補上 `**表 N：<name>**` 名稱行，表格的內容沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——check-skill 有了 1.20 與 1.21；run 261126.5 在 chinese 以兩條各報出一處，都已修好；run 261126.6 在 check-skill 找到的 8 個舊問題另開 [[Task 172]]

# Task 244 - 處理 check-skill 自我檢查 run 261213.104 的 recommendation 與幾個 checker defect

**Status**：
- 尚未開始——建立了；使用者決定之後再做，做的時候開 run 261213.104 的 review page 讓使用者選

**Goal**：
- 處理 check-skill run 261213.104 留下的 7 個 recommendation，以及這次記下的 5 個 checker defect。
  - 1.2 與 1.4 已在 [[Task 236]] 處理，不在本 task。
  - 也處理 [[Task 241]] 複查 reduce-md 時找到的 2 個 checker defect。

**Raised**：
- 2026-12-13，[[Task 236]] 最後用 check-skill 檢查 check-skill 自己，找到 7 個本來就有的 recommendation 與 5 個 checker defect，使用者決定另開 task

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 236]] - 處理 recheck-skills 第一次執行的 finding：build-bundle、asd-ste、reformat-md | 它最後的自我檢查找到這些 finding；1.2 與 1.4 在那裡處理。 |
| [[Task 241]] - reduce-md 改成兩個指令：產生 review page，看過之後再刪行 | 它複查 reduce-md 時找到 2 個 checker defect。 |

## 1. 背景

- [[Task 236]] Step 4 改完 check-skill 後，用 check-skill 檢查它自己：run 261213.104，⚠️ 0 · 9。
- 7 個 recommendation 本來就有，不是 Step 4 造成的：
  - 1.1：checking-criteria.md 與 lint_skill.md 的 header quote 有 3 個相依檔 CHANGED。
  - 1.3：Step 2 沒說 `lint_skill.py` 以 `2` 結束時怎麼辦。
  - 2.1：checking-criteria-tw.md 有 8 個連結把 skill group 的根寫死。
  - 3.1：description 沒提 lint.txt。
  - 4.1：內文用 inline code 寫 `# CONFIGURATION` 給的檔名，不用粗體 term。
  - 4.2：Step 2 說「the script」，但這個 step 跑兩支 script。
  - 4.3：**Checked skill** 指目錄，但沒有一處這樣用（decision）。
- 5 個 checker defect：
  - `twin_literal_group_links` 把 inline code 裡的示範連結也算進去。
  - `script_step_references` 沒略過引號括起的例句裡的 Step N。
  - `hardcoded_paths` 把 test_*.py 的測試資料當成 script 用的路徑。
  - 沒有 criterion 比對 README 的 Files Each Step Uses 與 SKILL.md 的 Step 0 清單。
  - `terms_defined_in_configuration` 不分大小寫比對，看不到 4.3。
- [[Task 241]] 複查 reduce-md 的 run 261214.1 又找到 2 個 checker defect：
  - criterion 6.6 的 command 例外只說「依 command 分派、不在同一次執行裡跑的兩個 step」；reduce-md 的 `cut` 接續 `mark` 的同一個 Run Number，Step 0 讀先前的 `cut` 留下的 step_4.yaml 與 review.html，`reads_of_later_writes` 列出 `CK4 --> S0` 與 `PAGE --> S0`，卻沒有字句判斷這種讀取。
  - 改名留下的兩種寫法錯誤沒有規則會抓：冠詞不對，例如「an **list item**」；粗體 term 放在一整句粗體規則裡，粗體在 term 前後斷開；4.3、lint 與 check_md_style.py 都不看。

### 白話說明

check-skill 是檢查其他 skill 的工具；拿它檢查自己，找到一些小問題，也找到它自己判斷錯或漏看的地方。
這些都不急，所以另開這個 task，之後讓使用者在 review page 上選要改哪些。
一句話：修 check-skill 自我檢查找到的小問題與判斷錯誤。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ run 261213.104 的 entries.json 與 checker defect；做之前若 check-skill 又改過，先重跑一次。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 每個 entry 套用或略過；每個 checker defect 怎麼修。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 開 review page，使用者選好後照 check-skill 的 Step 6 套用，重跑確認。
- ⬜ Step 2 - 問使用者每個 checker defect 怎麼修，修 `scan_skill.py` 或 criterion，各加測試。
- ⬜ Step 3 - 寫結論，結案。

## 5. 驗證

- 重跑 check-skill 檢查 check-skill：選了套用的 entry 不再出現，修過的 checker defect 不再出現。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task
  - [[Task 236]] 自我檢查之後，使用者決定把其餘的 recommendation 與 checker defect 另開 task，之後再做。

#### 當天成果

- 狀態：尚未開始——建立了；使用者決定之後再做，做的時候開 run 261213.104 的 review page 讓使用者選
- 記下 run 261213.104 的 7 個 recommendation 與 5 個 checker defect。

### 2026-12-15

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 加入 Task 241 的 checker defect

- 使用者決定把 [[Task 241]] 複查 reduce-md（run 261214.1）找到的 2 個 checker defect 加進本 task：criterion 6.6 的 command 例外，與沒有規則抓的冠詞與粗體斷開。
- 標題改成「與幾個 checker defect」，Goal 加一個子項，Related 加 [[Task 241]]。

# Task 172 - 修正 check-skill run 261126.6 在 check-skill 找到的 8 個問題

**Status**：
- 完成——8 項都修好；`/check-skill check-skill` run 261126.7 的 6 個 check 都 ✅，沒有 entry

**Goal**：
- check-skill 的 SKILL.md、README.md、checking-criteria.md 與中文版，解決 check-skill run 261126.6 的 8 個 entry：
  - 1.1：checking-criteria.md 與中文版記錄的 [[README-tmp]] 是 CHANGED，讀過之後重記。
  - 1.2：三個 step 開頭各寫一次「為什麼不用 script」，README 已經寫了。
  - 4.1–4.4：SKILL.md 把它遵循的參考文件的規則抄進 glossary、`# MUST FOLLOW` 與 Step 2、Step 3。
  - 6.1：Dataflow 沒有畫 Step 0 讀 checking criteria。
  - 6.2：在另一個 session 做 Step 6 時，沒有東西提供 Run Number 與 Step 0 解析的值。
- `/check-skill check-skill` 對這 8 項不再報出問題。

**Raised**：
- 2026-11-26，[[Task 171]] 跑 `/check-skill check-skill`（run 261126.6）時找到；7 個 issue 在 261118.20 到 261119.11 的幾次 run 都報過，一直沒有修；使用者決定另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 171]] - check-skill 加上比對 step 指示與 script 行為的 criterion | 跑 check-skill 時找到這 8 項。 |
| [[Task 170]] - 修正 check-skill run 261126.2 在 chinese 找到的 5 個既有問題 | chinese 修過同一類的問題，例如重述 run-data-rules.md 的 `result: stopped`。 |

## 1. 背景

- check-skill run 261126.6 的結果在 `checkpoints/check-skill/261126.6/`：entries.json 與 review page。
- 4.1–4.4 的 root cause 相同：SKILL.md 把它所遵循的參考文件的規則抄進自己的文字。
- 6.2 是 decision entry：(a) 從使用者的回答取 Run Number，沒有就問，並照 Step 0 解析 config；(b) 取最新、有 status file 的 Working Dir。
  check-skill 建議 (a)。

## 2. 結論

- check-skill 的 SKILL.md 不再抄它所遵循的參考文件的規則：glossary 的 finding 與 recommendation 只剩定義；「不移除 Working Dir」與 `result: stopped` 交給 run-data-rules.md；Step 3 的兩句指向 checking criteria 的 check 3 與 check 5 一節（4.1–4.4）。
- Step 3、4、6 開頭說「不用 script」的粗體句拿掉，這個回答只在 README 的 Files Each Step Uses（1.2）。
- Step 6 在沒有跑過 Step 0–5 的 session 裡，從使用者的回答取 Run Number，沒有就問，並照 Step 0 找出 `{python}` 與 config.yaml 的兩個值（6.2 (a)）。
- README 的 Dataflow 多兩個黑色箭頭 `CRIT --> S0` 與 `CONFIG --> S6`，Files Each Step Uses 與圖例跟著改（6.1、6.2）；也補上 [[Task 171]] 漏掉的 1.20 與 1.21。
- checking-criteria.md 與中文版重記 [[README-tmp]]（1.1）。
- run 261126.7：6 個 check 都 ✅，0 個 issue、0 個 recommendation。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 8 項 finding 現在的位置與內容，以及 check-skill 的 README 的 When the Skill Is Changed 要求的改動與檢查。

### 收集的資料

- 8 項的行號與 run 261126.6 相同：[[Task 171]] 之後 SKILL.md 只改了 Step 3 輸入表的一列，行數不變。
- 1.1：README-tmp.md 自 2026-11-15 以來只改了 Dataflow 的例子與圖例（雙邊框、藍色箭頭的規則）與 Technical words；checking-criteria.md 的 6.2 已經寫了雙邊框與藍色箭頭的規則，內容不必改。
- 1.2：asd-ste、check-rsdc、imp-home 的 SKILL.md 也有「No script for this step」這種句子。
- README 的 Files Each Step Uses 列出 Step 3 為哪些準則讀什麼，[[Task 171]] 只改了 SKILL.md 的輸入表，沒有在這裡加 1.20 與 1.21。

### 要問使用者的問題

- ✅ 6.2 選 (a) 或 (b)。
- ✅ 1.2 只刪 check-skill 的，還是也處理其他 skill。
- ✅ 4.1–4.4 照修法嗎。
- ✅ 6.1 照修法嗎。
- ✅ 1.1 直接重記嗎。
- ✅ 怎麼驗證、commit。
- ✅ 要不要寫 CHANGES.md。

### 使用者的回答

- 6.2：選 (a)，從使用者的回答取 Run Number，沒有就問。
- 1.2：只刪 check-skill 的三處。
- 4.1–4.4、6.1：照 check-skill 的修法。
- 1.1：直接重記。
- 驗證：跑 README 的檢查，再跑 `/check-skill check-skill`；一個 commit。
- CHANGES.md 不寫。

## 4. 要做的

- ✅ Step 1 - 4.1–4.4：刪掉 glossary 的兩句規則、兩處「不移除 Working Dir」與 `result: stopped` 那一行；Step 3 的兩句改成指向 checking criteria。
- ✅ Step 2 - 1.2：刪掉 Step 3、4、6 開頭的粗體句。
- ✅ Step 3 - 6.1 與 6.2：Step 6 加一項取 Run Number 與 config 的值；README 加黑色的 `CRIT --> S0` 與 `CONFIG --> S6`，Files Each Step Uses 與圖例跟著改。
- ✅ Step 4 - 1.1：重記 checking-criteria.md 與中文版的 [[README-tmp]]。
- ✅ Step 5 - 補上 [[Task 171]] 漏掉的：README 的 Files Each Step Uses 在 Step 3 加上 1.20 與 1.21。
- ✅ Step 6 - 三對 `check_parity.py`、`depends_on.py check` 與三個 skill 的 `scan_skill.py` 都通過。
- ✅ Step 7 - 再跑 `/check-skill check-skill`：run 261126.7，6 個 check 都 ✅；它指出 Step 6 新加的一句把 `{python}` 寫成從 config.yaml 解析，已改成照 Step 0 從 `.venv` 找。

## 5. 驗證

- `/check-skill check-skill` 對這 8 項不再報出問題。
- check-skill 的三對檔案，`check_parity.py` 都是 0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 照 entry 的修法寫的新句子，也要自己再讀一次：Step 6 那一句照 6.2 (a) 寫成「從 config.yaml 解析 `{python}`」，可是 `{python}` 是 Step 0 從 `.venv` 找的。

## 7. 日誌

### 2026-11-26

#### 當天摘要

- 提出
  - [[Task 171]] 跑 `/check-skill check-skill`（run 261126.6）找到 7 個 issue 與 1 個 recommendation，使用者決定另開本 task。
- 收集資料與問問題
  - 8 項的行號不變；README-tmp 的改動 checking-criteria 已經涵蓋；README 的 Files Each Step Uses 漏了 1.20 與 1.21。
  - 兩輪 7 個問題：6.2 選 (a)、1.2 只刪 check-skill 的、其他照修法、1.1 直接重記、不寫 CHANGES.md。
- 修改與驗證
  - 改 check-skill 的 SKILL.md、README.md、checking-criteria.md 與中文版；parity、`depends_on.py check` 與 `scan_skill.py` 都通過。
  - run 261126.7：6 個 check 都 ✅；改正 Step 6 新句中 `{python}` 的來源。

#### 當天成果

- 狀態：完成——8 項都修好；`/check-skill check-skill` run 261126.7 的 6 個 check 都 ✅，沒有 entry

**表 1：各 run 的 issue 與 recommendation**

| Run | Issue | Recommendation |
| --- | --- | --- |
| 261126.6 | 7 | 1 |
| 261126.7 | 0 | 0 |

### 2026-11-27

#### 當天摘要

- 改格式
  - 1 張表格補上 `**表 N：<name>**` 名稱行，表格的內容沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——8 項都修好；`/check-skill check-skill` run 261126.7 的 6 個 check 都 ✅，沒有 entry

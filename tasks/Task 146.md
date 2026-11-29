# Task 146 - check_rsdc.py 的 C4 export 改寫進 Working Dir

**Status**：
- 完成——check_rsdc.py 的 C4 export 寫進 caller 的 Working Dir，4 個 caller 都傳入；README 列的兩個檢查使用者決定不跑

**Goal**：
- `check_rsdc.py` 不再用系統的 temp 目錄：
  - 加 `--work-dir`，C4 model 的 export 寫進 caller 的 Working Dir。
  - 呼叫它的 skill 都傳入自己的 Working Dir。
- CHANGES.md 記下這個改動，告訴 Forge 要做的事。

**Raised**：
- 2026-11-19，使用者在 check-skill run 261118.16 的 review page 對 5.5 選了 (a)：另開 task 改 `check_rsdc.py`。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 136.1]] - imp-app 加 doc 指令，update 改成只改程式 | 它的 Step 8 套用 run 261118.16 時，5.5 (a) 開了本 task；imp-app 的 doc 在 Step 7 執行 `check_rsdc.py --c4` |
| [[Task 137]] - check-skill 與 check-rsdc 的報告在有 twin 時以中文為主 | 它記下 check-rsdc run 261117.11 的 5.1 (a)，也就是同一件事，留給之後的 task；參數名稱 `--work-dir` 取自那裡 |

## 1. 背景

- [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 比對 C4 model 時，先用 `structurizr export` 匯出 mermaid：`views_export`（第 734 行）與 `model_export`（第 954 行）都把 export 放在 `tempfile.TemporaryDirectory()`。
- [run-data-rules.md](../skill-groups/common/rules/run-data-rules.md) 第 67–70 行要 step 執行的 script 把暫時的檔放進這次 run 的 Working Dir，不准用系統的 temp 目錄，例如 Python 的 `tempfile`；export 失敗時，現在也沒有檔可以查。
- 同一件事報過兩次：
  - check-rsdc run 261117.11 的 5.1，[[Task 137]] 記成「check_rsdc.py 加 `--work-dir`」，留給之後的 task。
  - check-skill run 261118.16 的 5.5，使用者選 (a)，開了本 task；entry 的原文寫的是 `--out`，使用者決定用 `--work-dir`。
- 呼叫 `check_rsdc.py --c4` 的 skill：imp-app 的 Step 7、gen-rsdc-app、gen-rsdc-skill 與 check-rsdc；哪一道指令會 export，見「收集的資料」。

## 2. 結論

- `check_rsdc.py` 多了 `--work-dir`：檢查英文 RSDC 時，C4 model 的 export 寫進 `<work-dir>/c4-export/<RSDC 檔名>/`，跑完留著；沒有 `--work-dir` 時寫進 workspace 根目錄的 `temp/check_rsdc-<pid>/`，結束時刪掉；不再用 `tempfile`。
- 檢查的結果沒有變：三份有 C4 model 的 RSDC，改前改後的輸出逐字相同。
- 4 道會 export 的呼叫都傳入自己的 Working Dir，見表 1；另外 3 道帶 `--tw` 或 `--skill` 的不比對 C4 model，不用改。
- check-skill run 261119.2 只跑 criterion 5.7，四個 skill 都通過。
- CHANGES.md 在今天記了一筆，告訴 Forge 可以加 `--work-dir`、要重記 `check_rsdc.py`。
- 使用者決定不跑 check-rsdc README 列的完整 `/check-skill check-rsdc`，與對 InvestForge 的 `InvFinSight-RSDC.md` 跑的 `/check-rsdc`。
- 表 1 的 commit 都只在本機的 m1，不在 server 上。

**表 1：每個 step 的改動**

| Step | 改的檔 | chinese run | commit |
| --- | --- | --- | --- |
| Step 1 - `check_rsdc.py` | `check_rsdc.py`、CHANGES.md | — | 80b49b9 |
| Step 2 - check-rsdc | SKILL.md、SKILL-tw.md、README.md、README-tw.md | 261119.27 | f30c7ab |
| Step 3 - gen-rsdc-app | SKILL.md、SKILL-tw.md | 261119.28 | eb21645 |
| Step 4 - gen-rsdc-skill | SKILL.md、SKILL-tw.md | 261119.29 | 06e14e8 |
| Step 5 - imp-app | SKILL.md、SKILL-tw.md | 261119.30 | 5e0396c |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個呼叫 `check_rsdc.py` 的 skill，在哪一個 step、用哪一道指令呼叫，以及它的 Working Dir。
- ✅ `check_rsdc.py` 沒有 `--work-dir` 時要怎麼辦：entry 建議用 `temp\check_rsdc-{pid}\`，結束前刪掉。

### 收集的資料

- `check_rsdc.py` 只有檢查英文 RSDC 時，也就是不帶 `--tw` 也不帶 `--skill`，才比對 C4 model（`--c4` 或 RSDC 旁的 `c4/workspace.dsl`），所以只有這種呼叫會 export。
- 每個 caller 的 Working Dir 都是 Checkpoint Dir `checkpoints\<skill>\{yymmdd}.{N}\`。

**表 2：呼叫 `check_rsdc.py` 的地方**

| Skill | Step | 行 | 指令 | 會 export |
| --- | --- | --- | --- | --- |
| check-rsdc | Step 2 - Run the RSDC Checker | 257 | `--rsdc --template` | 是 |
| check-rsdc | Step 2 - Run the RSDC Checker | 264 | `--rsdc --tw …` | 否 |
| gen-rsdc-app | Step 3 - Derive the Design Pair from the Source | 460 | `--rsdc --c4` | 是 |
| gen-rsdc-skill | Step 9 - Check the RSDC | 736 | `--rsdc --skill-name …` | 是 |
| gen-rsdc-skill | Step 11 - Check the Skill's Citations | 805 | `--rsdc --skill` | 否 |
| imp-app | Step 7 - Write the Documents | 899 | `--rsdc --c4` | 是 |
| imp-app | Step 7 - Write the Documents | 902 | `--rsdc --tw …` | 否 |

- asd-ste 的 README 列了一道人工的 `check_rsdc.py --rsdc --tw --c4`，沒有 Working Dir。
- check-rsdc 的 README 與 README-tw 在 header quote 記錄 `check_rsdc.py`。
- `structurizr` 是 Java 程式，每次 export 都在系統的 temp 目錄留下它自己的 `structurizr-…-spring-boot-libs-…` 目錄；那不是 `check_rsdc.py` 寫的，本 task 管不到。

### 要問使用者的問題

- ✅ 沒有 `--work-dir` 時的做法。
- ✅ 跑完之後，Working Dir 裡的 export 要不要留著。
- ✅ export 在 Working Dir 裡的位置。
- ✅ 要改哪些呼叫的地方。
- ✅ imp-app 正由 [[Task 136.1]] 修改，怎麼辦。
- ✅ commit 怎麼分。

### 使用者的回答

- 參數名稱用 `--work-dir`。
- 沒有 `--work-dir` 時，export 放在 workspace 根目錄的 `temp/check_rsdc-{pid}/`，結束前刪掉。
- Working Dir 裡的 export 跑完留著，失敗時也有檔可以查。
- export 放在 `c4-export/<RSDC 檔名>/` 的 `mermaid/` 與 `json/`，同一份 RSDC 再跑時蓋掉舊的。
- 會 export 的 caller 都加 `--work-dir` 自己的 Working Dir，twin 用 chinese skill 跟著改，check-rsdc README 的 Files Each Step Uses 也改；asd-ste README 的人工檢查不改。
- imp-app：先查它的 SKILL.md 與 twin 有沒有別的 session 沒 commit 的改動，沒有就一起改，有就先跳過、記在本 task。
- script 一個 commit，每個 caller skill 一個 commit。

## 4. 要做的

- ✅ Step 1 - `check_rsdc.py` 加 `--work-dir`：`views_export` 與 `model_export` 改寫進 `<work-dir>/c4-export/<RSDC 檔名>/mermaid/` 與 `json/`，沒有 `--work-dir` 時寫進 `temp/check_rsdc-{pid}/` 並在結束時刪掉；docstring 與 `--help` 跟著寫；對 Home-RSDC、ReviewPage-RSDC 與 SkillCompiler-RSDC 比對改前改後的輸出；CHANGES.md 記一筆；一個 commit；結果記在日誌。
- ✅ Step 2 - check-rsdc：Step 2 的英文 RSDC 指令（第 257 行）加 `--work-dir "checkpoints/check-rsdc/{yymmdd}.{N}"`，SKILL-tw.md 由 chinese skill 跟著改；README 與 README-tw 的 Files Each Step Uses 寫出 export，並讀過 `check_rsdc.py` 的變更後重新記錄；跑 README 列的檢查；一個 commit。
- ✅ Step 3 - gen-rsdc-app：Step 3 的指令（第 460 行）加 `--work-dir "checkpoints/gen-rsdc-app/{yymmdd}.{N}"`，SKILL-tw.md 跟著改；一個 commit。
- ✅ Step 4 - gen-rsdc-skill：Step 9 的指令（第 736 行）加 `--work-dir "checkpoints/gen-rsdc-skill/{yymmdd}.{N}"`，SKILL-tw.md 跟著改；一個 commit。
- ✅ Step 5 - imp-app：先查有沒有別的 session 沒 commit 的改動；沒有就在 Step 7 的指令（第 899 行）加 `--work-dir "checkpoints/imp-app/{yymmdd}.{N}"`，SKILL-tw.md 跟著改，一個 commit；有就記在日誌、等 [[Task 136.1]] commit 後再改。
- ✅ Step 6 - 做「5. 驗證」的檢查，結果寫在各項之後。

## 5. 驗證

- 對有 C4 model 的 Home-RSDC 跑 `check_rsdc.py --work-dir <目錄>`：結果和改之前一樣，export 在那個目錄的 `c4-export/Home-RSDC/` 裡，`check_rsdc.py` 不再 import `tempfile`；沒有 `--work-dir` 時，`temp/check_rsdc-*` 跑完不留下。
  系統 temp 目錄裡 `structurizr` 自己留下的 JVM 目錄不算，見「收集的資料」。
  結果：通過，見日誌的「Step 1」。
- 四個會 export 的呼叫都傳入自己的 Working Dir；之後對它們跑 `/check-skill`，不再報 criterion 5.7 的這一項。
  結果：通過，check-skill run 261119.2 只跑 5.7，四個 skill 都是 ✅。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- `structurizr` 是 Java 程式，每次 export 都在系統的 temp 目錄留下它自己的 `structurizr-…-spring-boot-libs-…` 目錄；那是工具自己的事，`check_rsdc.py` 管不到。

## 7. 日誌

### 2026-11-19

#### 當天摘要

- 建立 task
  - 從 check-skill run 261118.16 的 5.5 (a) 建立；兩次報告與四個 caller 寫進「1. 背景」。
- 收集資料與問使用者
  - 找出 7 道呼叫，其中 4 道會 export（表 2）。
  - 使用者回答 6 個問題，「要做的」寫成 Step 1–6，狀態改成進行中。
- Step 1：`check_rsdc.py` 加 `--work-dir`
  - export 改寫進 `<work-dir>/c4-export/<RSDC 檔名>/` 的 `mermaid/` 與 `json/`，不再用系統的 temp 目錄。
  - 沒有 `--work-dir` 時用 `<workspace root>/temp/check_rsdc-<pid>/`，結束時刪掉。
  - 三份 RSDC 有與沒有 `--work-dir` 的輸出都和改前逐字相同。
  - 看到 `structurizr` 自己在系統 temp 目錄留下 JVM 的目錄，驗證的第一項因此改寫。
- Step 2：check-rsdc
  - SKILL.md 的 Step 2 與範例指令加上 `--work-dir`；SKILL-tw.md 由 chinese run 261119.27 改。
  - README pair 的 Files Each Step Uses 寫出 export 的位置，讀過變更後重記。
- Step 3：gen-rsdc-app
  - SKILL.md 的 Step 3 與範例指令加上 `--work-dir`；SKILL-tw.md 由 chinese run 261119.28 改。
- Step 4：gen-rsdc-skill
  - SKILL.md 的 Step 9 與範例指令加上 `--work-dir`；SKILL-tw.md 由 chinese run 261119.29 改。
  - 先改了 twin 才跑 `diff_md.py`，被判成 FULL；以 `git diff` 確認只改了這兩行。
- Step 5：imp-app
  - 先確認 imp-app 沒有別的 session 沒 commit 的改動，才改。
  - SKILL.md 的 Step 7 與範例指令加上 `--work-dir`；SKILL-tw.md 由 chinese run 261119.30 改。
- Step 6：驗證
  - check-skill run 261119.2 對四個 skill 只跑 criterion 5.7：export 都在 Working Dir 裡，不再用系統的 temp 目錄。
  - Skills Dashboard 上 check-rsdc 與 imp-app 的 check 5 那一格換成 5.7 的結果。
- 完成
  - 使用者決定不跑 check-rsdc README 列的完整 `/check-skill check-rsdc` 與 InvestForge 的 `/check-rsdc`，本 task 改成完成。

#### 當天成果

- 狀態：完成——check_rsdc.py 的 C4 export 寫進 caller 的 Working Dir，4 個 caller 都傳入；README 列的兩個檢查使用者決定不跑
- `check_rsdc.py` 有 `--work-dir`，export 寫進 caller 的 Working Dir；沒給時寫進 workspace 的 `temp/`，結束時刪掉。
- check-rsdc、gen-rsdc-app、gen-rsdc-skill 與 imp-app 都傳入自己的 Working Dir，SKILL-tw.md 都跟著改。
- 沒跑的：check-rsdc README 列的完整 `/check-skill check-rsdc` 與 InvestForge 的 `/check-rsdc`。
- commit `44594f7` 到 `bac1041`，只在本地。

### 2026-11-27

#### 當天摘要

- 改格式
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——check_rsdc.py 的 C4 export 寫進 caller 的 Working Dir，4 個 caller 都傳入；README 列的兩個檢查使用者決定不跑

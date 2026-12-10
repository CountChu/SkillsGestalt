# Task 202 - 修正 clean-checkpoints 在 check-skill run 261201.3 的既有 finding

**Status**：
- 完成——表 1 的 8 項與 check-skill run 261202.3 的 6 項都已修好；run 261202.4 只剩 1 個 recommendation，交給 [[Task 207]]。

**Goal**：
- 表 1 的每一個 finding 都決定改不改，要改的就改。
  - 改 skill 時照它 README 的 When the Skill Is Changed，最後再跑一次 `/check-skill clean-checkpoints`。

**Raised**：
- 2026-12-01，[[Task 175]] Step 8 的 check-skill run 261201.3 找到，使用者決定每個 skill 另開一個 task。

**Depends on**：
- [[Task 175]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 175]] - 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處 | 它 Step 8 的 check-skill run 261201.3 找到表 1；跟它的修正有關的 finding 由它的 Step 9 修，不在表 1。 |
| [[Task 207]] - 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷 | 本 task Step 3 的 check-skill run 261202.3 找到的 checker 缺陷在那裡。 |
| [[Task 199]] - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | 共用 script 的問題在那裡；它已結案，拿掉 `clean_checkpoints.py` 的死碼，test 加了一個 case。 |

## 1. 背景

- 表 1 是 check-skill run 261201.3 的 finding 中，跟 [[Task 175]] 的修正無關、原本就有的部分。
- run record 與 review page 在 `database/` 與 `checkpoints/`，git 不收，只在這台電腦。
- [[Task 175]] 先改同一份 SKILL.md，所以等它結案再做，行號到時要重新確認。
- [[Task 199]] 讓 check-skill 的準則 5 也找 CONFIGURATION 中沒用到的名詞，所以下次 `/check-skill clean-checkpoints` 可能把 #7 報得更完整。

**表 1：既有的 finding**

| # | 位置 | 種類 | Finding |
| --- | --- | --- | --- |
| 1 | `SKILL.md` L49 | issue | `run step N` 少了 template 的兩句：`run step 0` 開新 run，其他 `run step N` 接最後一個 run |
| 2 | `SKILL.md` L134、L181 | issue | 指令用反斜線路徑，在 bash 與 zsh 下失敗 |
| 3 | `README.md` L4–8 | recommendation | header quote 有 5 個 CHANGED |
| 4 | `SKILL.md` L190–193 | recommendation | Step 3 沒說 `recycle` 以 2 結束時怎麼辦 |
| 5 | `SKILL.md` L105 | recommendation | 說只用標準函式庫，和 L38、L189 的 send2trash 矛盾，又和 L37 重複 |
| 6 | `SKILL.md` L128、L144、L172 | recommendation | 寫 `step_N.yaml`，沒用已定義的 Step file |
| 7 | `SKILL.md` L34–35 | recommendation | CONFIGURATION 的 Workspace configuration 與 Checkpoints 內文沒用到 |
| 8 | `test_clean_checkpoints.py` L58、L149、L170 | recommendation | `mkdtemp` 的暫存目錄只在正常結束時才刪，應用 try/finally |

### 白話說明

[[Task 175]] 用 check-skill（檢查 skill 的 skill）檢查了 clean-checkpoints，找到一些跟那個 task 無關、原本就有的問題。
這個 task 逐項決定要不要改、怎麼改，改完再檢查一次。
一句話：clean-checkpoints 原本就有的 8 個 finding 與再檢查找到的 6 個都已修好，剩下的共用問題交給 Task 207。

## 2. 結論

- 表 1 的 8 項都照使用者的決定改，分 3 個 step：
  - Step 1：`SKILL.md` 照 template 補 `run step` 兩句、指令改用斜線、Step 3 說 exit 2 怎麼辦、只說 `list` 只用標準函式庫，並用 Step file、Workspace configuration 與 Checkpoints（#1、#2、#4–#7）。
  - Step 2：test 以 try/finally 刪暫存目錄（#8）。
  - Step 3：讀 5 份 rule doc 的改動後 record README 的相依（#3）。
- check-skill run 261202.3 確認 8 項都已消失，但另找到表 2 的 6 項；Step 4 照 check 的修法改，run 261202.4 確認都已消失。
- run 261202.4 只剩 1 個 recommendation：`--json` 的例子在 Windows PowerShell 5.1 會丟掉內層雙引號；`save_step.md` 的例子也這樣寫，是共用問題，交給 [[Task 207]]。
- dashboard 的 clean-checkpoints 從 ❌ 2 · 8 變成 ⚠️ 0 · 1。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每一項在現在的檔裡是否仍成立，以及可以怎麼改。

### 收集的資料

- 8 項都仍成立，行號與表 1 相同。
- #1：template 的 L44–45 有這兩句，`SKILL.md` L49 只有第一句。
- #2：template 正文的路徑本來就用反斜線，只有指令會在 bash 與 zsh 下失敗；L125 的 `save_step.py` 指令已用斜線。
- #3：`depends_on.py check` 報 md-style、skill-writing、run-data-rules、chore-rules 與 task-rules 為 CHANGED，DFD 與兩個 template 不變。
- #4：`recycle` 在 `--run` 錯、沒有 `step_2.yaml` 或 config 有問題時以 2 結束，Step 1 已有同樣的一項。
- #5：`clean_checkpoints.py` 的 docstring L18 也說只用標準函式庫，但 `recycle` 在 macOS 與 Linux 需要 `send2trash`。
- #6：`--set and --json` 那半句不是 template 的，是本 skill 自己的。
- #8：只有 L58 一個 `mkdtemp`，`setup()` 被叫兩次，兩個目錄由 L149、L170 刪。

- Step 3：5 份 rule doc 自記錄後的改動中，只有 task-rules 的 ⏸ 與 skill-writing 的 `newline='\n'` 和本 skill 有關，兩者都已符合；record 後 8 個都 UNCHANGED。
- check-skill run 261202.3（六項全跑）：表 1 的 8 項都已消失，dashboard 從 ❌ 2 · 8 變成 ❌ 3 · 3。

- check-skill run 261202.4（六項全跑）：表 2 的 6 項都已消失，dashboard 變成 ⚠️ 0 · 1；新的 recommendation 是 `SKILL.md` L175 的 `--json` 例子在 Windows PowerShell 5.1 會丟掉內層雙引號，check 5 也沒有檢查引號的準則。

**表 2：check-skill run 261202.3 的新 finding**

| # | 位置 | 種類 | Finding | check 的修法 |
| --- | --- | --- | --- | --- |
| 1.1、5.1 | `SKILL.md` L104–106 | issue | 沒有 `.venv` 時改用 `python`，但 macOS 沒有 `python` 指令，`save_step.py` 也需要 yaml | 照 template：沒有 `.venv` 就停，請使用者建立；刪 script 說明的「so it runs without a .venv」 |
| 6.1 | `README.md` L65、L81、L95 | issue | Step 1 到 Step 3 用 Step 0 的 Run Number，圖上只有 `CK0 -.-> S1` 虛線，Step 2、Step 3 沒有箭頭 | 改成 `CK0 --> S1`，加 `CK0 --> S2`、`CK0 --> S3`，刪講虛線的那句 |
| 1.2 | `SKILL.md` L171、L173 | recommendation | 規定每行寫 `- "<path>"`，但 step saver 寫的格式不同 | 改成以 `--json confirmed=[...]` 交給 step saver |
| 1.3 | `README.md` L29、L31 | recommendation | Overview 表 Step 1 與 Step 3 的 Reads、Writes 少列項目 | 補上 Files Each Step Uses 有列的項目 |
| 4.1 | `SKILL.md` L66、L67、L147、L156 | recommendation | 已定義 **Checkpoints**，仍寫 `checkpoints\` | 改用 **Checkpoints** |

### 要問使用者的問題

- ✅ 表 1 每一項改不改、怎麼改。
- ✅ 要怎麼分 step 與 commit。

### 使用者的回答

- #1：照 template 加兩句。
- #2：只把 L134、L181 的指令改成斜線，正文照 template 保留反斜線。
- #3：讀 5 份 rule doc 的改動，確認 skill 仍符合後 record；不符合的先問。
- #4：照 Step 1 在 Step 3 加一項：以 2 結束時給使用者看訊息，然後停。
- #5：L37 改成只有 `list` 只用標準函式庫，刪 L105，script 的 docstring 同樣改。
- #6：三處都改成「the **Step file**」。
- #7：在內文用 Workspace configuration 與 Checkpoints。
- #8：用 try/finally 刪暫存目錄。
- check-skill run 261202.3 的新 finding（表 2）：6 項都在本 task 加 Step 4 修，照 check 的修法；改完再六項全跑 check-skill 才結案。
- run 261202.3 的 2 個 checker 缺陷另開 [[Task 207]]，只列缺陷，不先收集資料。
- run 261202.4 的 PowerShell 5.1 引號問題不在本 task 修，加進 [[Task 207]] 表 1；本 task 結案，不再跑 check-skill。
- 分 3 個 step，每個 step commit 一次；`CHANGES.md` 寫一則；最後六項全跑 `/check-skill clean-checkpoints`，新的 finding 問要不要另開 task。

## 4. 要做的

- ✅ Step 1 - `SKILL.md` 與 script 的說明（#1、#2、#4、#5、#6、#7），跑 `run_skill_checks.py`。
- ✅ Step 2 - `test_clean_checkpoints.py` 用 try/finally（#8），跑 test。
- ✅ Step 3 - 讀 5 份 rule doc 的改動後 record（#3），跑 `/check-skill clean-checkpoints`。
- ✅ Step 4 - 修 check-skill run 261202.3 的新 finding（表 2），再六項全跑 `/check-skill clean-checkpoints`，結案。

## 5. 驗證

- 表 1 每一項都有決定，要改的都已改。
- `/check-skill clean-checkpoints` 沒有表 1 改過的 finding；`check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

- 併進 [[Task 200]] 的 topic「check-skill 每次 run 的判斷不同」：修 finding 本身也會帶出新 finding。
  - run 261202.3 確認舊的 8 項都已消失，卻另找到 6 項，其中 6.1 的圖和上一次一樣，上一次判通過。
  - run 261202.4 又找到修 1.2 時新加的例子的問題。
  - 所以修完一批 finding 要再跑，直到沒有 issue，不是只跑一次。
  - 來源：[[Task 202]] Step 3 與 Step 4，check-skill run 261202.3 與 261202.4。

### 不算知識

- 8 項與表 2 的 6 項都是 clean-checkpoints 自己的修正，做法已寫在 `SKILL.md`、README 與 `CHANGES.md`。

## 7. 日誌

### 2026-12-01

#### 當天摘要

- 開 task
  - [[Task 175]] Step 8 的試跑與 check-skill 找到表 1 的問題，使用者決定另開本 task。

#### 當天成果

- 狀態：尚未開始——表 1 列了 8 個 finding，還沒有收集資料。
- 表 1 列出 8 個既有的 finding。

### 2026-12-02

#### 當天摘要

- 隨 Task 199 更新
  - [[Task 199]] 結案後，表 1 #8 的行號改為 L149、L170，Related 與背景補上它的改動。
- 收集資料與問問題
  - 8 項都仍成立；問了 9 題，8 項都照推薦改，分 3 個 step。
- Step 1 到 Step 3
  - `SKILL.md` 與 script 的說明照 #1、#2、#4–#7 改；test 以 try/finally 刪暫存目錄，18/18 通過。
  - 讀 5 份 rule doc 的改動後 record README 的相依。
  - check-skill run 261202.3：舊的 8 項都已消失，另找到表 2 的 6 項；checker 缺陷另開 [[Task 207]]。
- Step 4 與結案
  - 照 check 的修法改表 2 的 6 項；run 261202.4 確認都已消失，剩 1 個 recommendation 加進 [[Task 207]]。
  - 寫了結論與知識。

#### 當天成果

- 狀態：完成——表 1 的 8 項與 check-skill run 261202.3 的 6 項都已修好；run 261202.4 只剩 1 個 recommendation，交給 [[Task 207]]。
- 4 次 commit：Step 1 `8f916b6d`、Step 2 `739af283`、Step 3 `2ba810a0`，與 Step 4。
- dashboard 的 clean-checkpoints 從 ❌ 2 · 8 變成 ⚠️ 0 · 1；`CHANGES.md` 加一則。

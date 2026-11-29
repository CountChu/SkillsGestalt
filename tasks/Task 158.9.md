# Task 158.9 - run record 的共用 script

**Status**：
- 完成——共用的 step saver `common/scripts/save_step.py` 取號、寫 step file 與 run record，19 個 skill 都用它；run-data-rules.md 與 SKILL-tmp.md 指向它，lint 的 rule 15 查它；gen-skill 與 imp-app 的列開成 [[Task 158.15]] 與 [[Task 158.16]]。

**Goal**：
- 把 asd-ste 的 `save_step.py` 抽成 common 的共用 script：run 的編號、step file、run record，以及 run 的開始與結束時間，都由它寫。
  - 每條規則的 md 縮成一行指向檢查；檢查擋下錯時，錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 169]] - 檢討 run record 的欄位，每一步的時間拿掉或由 script 記 | 它定了 run record 的新欄位並改了 `save_step.py`；本 task 照新的欄位抽成共用 script。 |
| [[Task 158.3]] - 各 skill 的 Step 0 script 擋錯的輸入 | 它在 6 個 skill 的 Step 0 加了只檢查輸入、不寫檔的 `gate.py`；取號與 run record 照「gate 與取號分開」留給本 task。 |

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- [[Task 169]] 改了 run record：欄位是 `skill`、`run`、`prompts`、`result`、`stopped_at` 與 `end`，沒有 `steps` 與每個 step 的時間；`prompts` 每個 command 一項，有 `prompt`、`model` 與 `begin`。
  - asd-ste 的 `save_step.py` 已照它寫：`--new-run` 要 `--prompt` 與 `--model`；存 step 時不再收 `--title` 與 `--begin`，只重寫 `stopped_at`，`--last` 寫 `result: completed` 與 `end`；`--run` 帶 `--prompt` 與 `--model` 時在 `prompts` 加一項。
  - imp-app 的 `resolve_session.py` 寫 `prompts: []`。
- [[Task 158.3]] 在 c4、gen-rsdc-skill、imp-app、imp-home、write-note 與 write-topic 的 Step 0 加了 `gate.py`：它只判斷輸入、不寫檔。
  - 這 6 個 skill 的 Step 0 之後要同時跑 gate 與 `new_run.py`，先後照各 skill 原本的寫法：例如 imp-home 先取號、寫 run record，再跑 gate，所以被 gate 擋下的 run 也留下 run record。
- 共 10 條規則，找得到的犯錯共 3 次；表 1 的行號照 [[Task 169]] 之後的 run-data-rules.md：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `run-data-rules.md` L17–27 | 每個 run 有 `{yymmdd}.{N}`；Step 0 取最大 N 加 1 並立刻寫 run record；三種檔用同一個號碼 | 寫共用的 new_run.py（取最大 N 加 1 並寫 run record），各 skill 的 Step 0 改成跑它 | 0 |
| `run-data-rules.md` L47–55 | 每步輸出寫進 `step_{N}.yaml`，只放輸出；data file 也在 Working Dir，名字寫在 MUST FOLLOW | 把 asd-ste 的 save_step.py 搬到 common/scripts 給每個 skill 用，step file 由 script 寫 | 0 |
| `run-data-rules.md` L93–127 | run record 的路徑和欄位（skill、run、prompts、result、stopped_at、end），每個 step 結束時重寫 stopped_at，最後一個 step 寫 result 與 end | 寫共用的 run_record.py（建立、更新 stopped_at、寫 result 與 end），並在 check-skill 加 run record 欄位檢查 | 1 |
| `run-data-rules.md` L117–120 | `prompts` 的 begin 與 run 的 end 從系統時鐘讀，不估計 | 共用 save_step.py 讀時鐘寫 begin 與 end，agent 不寫時間 [[Task 169]] 已拿掉每個 step 的時間，這兩次犯錯的規則已不存在；只剩 run 的開始與結束時間。 | 2 |
| `run-data-rules.md` L111–115 | 接續一次執行的 `run step N` 在 prompts 加一項，重寫 result 與 stopped_at 並移除 end；取得新 Run Number 的寫新的 run record | save_step.py --run --prompt 給所有 skill 用 | 0 |
| `asd-ste/SKILL.md` L172–174 | 結束前用可點的 Markdown 連結顯示 draft、review 頁與 run record 的路徑（Step 7 之後改成 source file），連結目標從 workspace 起算、用正斜線 | 由 obsidian_link.py 產生 draft、review 頁、run record 的連結，md 只留一行 | 0 |
| `gen-imp-app/SKILL.md` L204–208 | data file 是 `owner-skill-check.json`，handoff file 是 `handoff\gen-imp-app\{yymmdd}.{N}.md`；一個 run 跨多次 invocation，訂出 `result` 與 `stopped_at` 的值 | save_step.py 依 skill 的設定寫 result、stopped_at 與 data file 名稱，md 只留一行 [[Task 163]] 已把 gen-imp-app 搬到 `skill-groups/archived/`，這一列不用做。 | 0 |
| `gen-skill/SKILL.md` L92–94 | twin 由 chinese skill 寫，不手寫 | pre-commit hook 擋沒有 chinese run record 的 twin 變更；md 只留一行 | 0 |
| `imp-app/SKILL.md` L256–266、L297–298 | 除了 `test`、`start` 以外的每個 command 都要寫進 lifecycle record；一個 app 只用一個 Run Number，後面的 command 接著同一次 run，用 `--new` 才開新的 run；MD report 只建立一次，之後更新 Updated 並往後加；lifecycle record 與 prompt log 留在 app dir（run-data-rules 的例外） | save_step.py 與 lifecycle 工具自動寫 lifecycle record 與接續 Run Number，--new 才開新 run | 0 |
| `imp-app/SKILL.md` L283–296 | 會重複的 command，其 step file 每次加一筆；Working Dir 的 data file 用 `{K}` 編號、不寫第二次（unit-tests、update probes／log、deploy manifest、code-diff、doc-{K}、dsl-draft、reverse parity） | save_step.py 加 --append 與 {K} 編號，已存在就拒絕覆寫 | 0 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。

## 2. 結論

- asd-ste 的 `save_step.py` 搬到 `common/scripts/`，成為每個 skill 的 step saver：`--new-run` 取號並寫 run record，`--run --step` 存 step、更新 run record，Working Dir 照 skill 的 `SKILL.md` 決定，寫入前查 8 條規則。
- 19 個 skill 的 Step 0 與每個 step 都跑它；imp-app 的 resolver 以它取號，imp-app 以 `--no-step-file` 跑它。
- run-data-rules.md、SKILL-tmp.md 與 gen-skill 指向它，`lint_skill.py` 的 rule 15 擋下不跑它的 skill；CHANGES.md 告訴 Forge 改用它。
- 表 1 的 gen-skill 一列開成 [[Task 158.15]]，imp-app 兩列開成 [[Task 158.16]]。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。

### 收集的資料

- 本 task 開出之後，[[Task 173]] 在 `run-data-rules.md` 的 L64–66 加了一條：沒有 Working Dir 的 skill 可以在別的 skill 的 run 裡執行，它留下的檔放進那個 run 的 Working Dir。
  - 表 1 指到 L63 以後的三列，行號各加 3。
  - 共用的 `save_step.py` 與 run record 的 script 也要處理這種情況：檔寫進哪個 run 的 Working Dir，run record 記在哪裡。
- common 的 19 個 skill 都寫 run record；有 Working Dir、寫 step file 的有 11 個：asd-ste、c4、check-rsdc、check-skill、clean-checkpoints、gen-rsdc-app、gen-rsdc-skill、imp-app、imp-home、reformat-md 與 write-topic（clean-checkpoints 是 Temp Dir，其餘是 Checkpoint Dir）。
  - 沒有 Working Dir 的 8 個：ask-note、check-md-deps、check-wiki-doc、chinese、compile-skill、gen-skill、write-note 與 write-note-new-files，只寫 run record。
- 取號與寫 run record 由 script 做的只有兩個 skill：
  - asd-ste 的 `save_step.py`：`--new-run` 取號、寫第一版 run record 並建 Checkpoint Dir；`--run --step` 寫 step file 並更新 run record；`draft.py` 與 `check_ste.py`、`make_review.py` 以 import 用它的 `workspace_root`、`run_record`、`summary_of` 與 `save`。
  - imp-app 的 `resolve_session.py`：`next_run` 從 run record 與 Checkpoint Dir 找當天最大的 N 加 1，寫 `prompts: []` 的第一版 run record；step file 與之後的更新由 agent 寫。
  - 其他 17 個 skill 由 agent 照 run-data-rules.md 取號、寫 YAML。
- 表 1 的其他列：
  - asd-ste 的連結那一列：common 已有 `obsidian_link.py`，可以印出一個檔從 workspace 起算的 Markdown 連結。
  - gen-skill 的 twin 那一列要改 git hook，hook 由 [[Task 158.6]] 管。
  - imp-app 的兩列與 [[Task 162]] 改同一份 `SKILL.md`，而 [[Task 162]] 還在進行。

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN。
- ✅ [[Task 173]] 加的那條規則（`run-data-rules.md` L64–66）要不要在表 1 加一列，由共用的 script 處理。

### 使用者的回答

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。
- 範圍：表 1 的 run-data-rules.md 5 列，加上 asd-ste 的連結那一列；gen-skill 的 hook 那一列與 imp-app 的 2 列另開 sub task。
- 把 asd-ste 的 `save_step.py` 搬到 `common/scripts/`，加 `--skill`；`--new-run` 取號，`--run --step` 存 step；asd-ste 的那一支拿掉，`draft.py` 等改 import 共用的。
- 19 個 skill 都改成用它：Step 0 取號，每個 step 結束時存 step 並更新 run record。
- 沒有 Working Dir 的 skill：存 step 時只更新 run record，不寫 step file；由 skill 的 `SKILL.md` 的 Working Dir 一行決定，或給 `--no-step-file`。
- 不另加 run record 的檢查：script 寫入時就擋下不合欄位的寫法；`lint_skill.py` 加一條，SKILL.md 的 step 要跑 `save_step.py`，不自己寫 run record。
- [[Task 173]] 那條規則：加 `--in-run <skill>/<run>`，留下的檔寫進那個 run 的 Working Dir，自己仍有自己的 run record。
- imp-app 的 `resolve_session.py` 保留「找出 app 的 run」，新 run 的取號與第一版 run record 改 import 共用的函式。

## 4. 要做的

- ✅ Step 1 - 收集資料，問使用者 7 個問題，寫出要做的。
- ✅ Step 2 - `common/scripts/save_step.py`：從 asd-ste 搬來，加 `--skill`、`--no-step-file` 與 `--in-run`，Working Dir 照 skill 的 `SKILL.md` 決定，寫入前擋下不合欄位的寫法；rule doc `save_step.md`、中文版與 `test_save_step.py`。
  asd-ste 的那一支拿掉，`draft.py`、`check_ste.py` 與 `make_review.py` 改 import 共用的；asd-ste 的 `SKILL.md`、README 與中文版改成共用的路徑。
- ✅ Step 3 - imp-app 的 `resolve_session.py`：新 run 的取號與第一版 run record 改用共用的函式；imp-app 的 `SKILL.md` 與 README 跟著改。
- ✅ Step 4 - 其他 17 個 skill 的 `SKILL.md` 與中文版：Step 0 的取號與每個 step 的「Update the run record」改成跑 step saver；README 與中文版的 Files Each Step Uses 跟著改；各 skill 跑 `run_skill_checks.py`。
- ✅ Step 5 - asd-ste 的結束連結：draft、review 頁與 run record 的連結由 `obsidian_link.py` 印出，`SKILL.md` 只留一行。
- ✅ Step 6 - `run-data-rules.md` 與中文版：取號、step file、run record 與時間的規則縮成指向 `save_step.md` 的一行；SKILL-tmp.md 與 gen-skill 照它寫；`lint_skill.py` 加一條規則，step 要跑 `save_step.py`；CHANGES.md 加一筆給 Forge。
- ✅ Step 7 - 驗證；gen-skill 的 hook 那一列與 imp-app 的 2 列各開一個 sub task；結案。

## 5. 驗證

- 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
- repo 現有的檔都通過新的檢查，或列出要修的檔。

**表 2：驗證結果**

| 檢查 | 結果 |
| --- | --- |
| `test_save_step.py` | 13 個 case 都通過：8 條規則的對錯例子，含 Checkpoint Dir、Temp Dir、沒有 Working Dir 與 `--in-run` |
| `test_lint_skill.py` | 38 個 case 都通過，含 rule 15 的兩個 |
| 19 個 skill 的 Working Dir 判斷 | 與「收集的資料」相同：11 個有，clean-checkpoints 是 Temp Dir |
| `resolve_session.py` 在 scratchpad 的 workspace | 新的 run 由 step saver 寫 run record，缺 `--prompt` 就停，`--dry-run` 算出下一個編號 |
| asd-ste 的 `draft.py paths` 與 `runs` | 改 import 共用的 step saver 後照常 |
| `lint_skill.py --all` | 19 個 skill 沒有 FAIL |
| `run_skill_checks.py`：19 個 skill | 沒有 FAIL |
| `check_ste.py --ste`：`save_step.md`、`run-data-rules.md`、`SKILL-tmp.md`、`lint_skill.md` 與改過的 README | PASS，README 沒有新的 FAIL |
| `check_parity.py` 與 `--verify` | 所有改過的 twin 都是 0 failure |

- 還沒有一次真的 skill run 用共用的 step saver 跑完；下一次跑任何 skill 時，看它的 run record 是否由 step saver 寫出。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 的 Step 5，使用者選了優先順序的前 15 項，依改的檔合併成 10 個 sub task；這是其中一個，背景的表 1 列出 10 條規則與 Step 3 的評估。
- 行號與封存的 gen-imp-app
  - [[Task 173]] 在 `run-data-rules.md` 加了 3 行，表 1 的三列行號各加 3；那條新規則記進「收集的資料」，要不要加進表 1 記成一題。
  - 表 1 的 gen-imp-app 那一列註明已封存，不用做（[[Task 163]]）。
- 收到 [[Task 174]] 分派的一點
  - imp-app run 261127.1 裡，gen-rsdc-app 與 c4 沒有 session resolver，Run Number 由 agent 手動取；這正是表 1 的 new_run.py 那一列。

#### 當天成果

- 狀態：尚未開始——[[Task 158]] 的 Step 5 開出，還沒開始收集資料。
- 表 1 有 10 條規則；多了 [[Task 173]] 的新規則與 [[Task 174]] 的一點要處理。
- commit：`076b718f`、`a771fd27` 與 `e71014e3`，只在本機的 repository。

### 2026-11-28

#### 當天摘要

- 跟上 [[Task 169]] 與 [[Task 158.3]]
  - run record 的新欄位、`save_step.py` 的新介面與 6 個 skill 的 gate 寫進背景，表 1 的行號跟著改。
- Step 1 完成：資料與問題
  - 19 個 skill 都寫 run record，11 個有 Working Dir，取號由 script 做的只有 asd-ste 與 imp-app；使用者回答 7 個問題，要做的有 7 個 step。
- Step 2 與 Step 3 完成：共用的 step saver 與 imp-app
  - `save_step.py` 搬到 `common/scripts/`，有 rule doc、中文版與 13 個 case 的 test；asd-ste 與 imp-app 的 resolver 改用它。
  - Step 3 的檔被 [[Task 158.14]] 同一刻的 commit `0c9dfa71` 一起帶走；私有 index 會被 hook 的 test 繼承，改回暫存後立刻 commit。
- Step 4 與 Step 5 完成：17 個 skill 與 asd-ste 的連結
  - 一次性的 script 把 17 個 skill 的取號與更新 run record 改成跑 step saver；asd-ste 的連結改由 `obsidian_link.py` 印出。
- Step 6 與 Step 7 完成：規則、lint、CHANGES.md 與結案
  - run-data-rules.md 與 SKILL-tmp.md 指向 step saver，lint 加 rule 15，CHANGES.md 加一筆；開出 [[Task 158.15]] 與 [[Task 158.16]]，驗證見表 2。

#### 當天成果

- 狀態：完成——共用的 step saver `common/scripts/save_step.py` 取號、寫 step file 與 run record，19 個 skill 都用它；run-data-rules.md 與 SKILL-tmp.md 指向它，lint 的 rule 15 查它；gen-skill 與 imp-app 的列開成 [[Task 158.15]] 與 [[Task 158.16]]。
- 驗證的結果見「5. 驗證」的表 2。
- commit：`a4bc7b1b`、`d75d6cdf`、`ead1808f`、`a4b5515b`、[[Task 158.14]] 的 `0c9dfa71`、`150939b5`、`844331d0`、`acecfcc3`、`f096ae04` 與結案的 commit，只在本機的 repository。
- 留下的：[[Task 158.15]] 與 [[Task 158.16]]；還沒有一次真的 run 用共用的 step saver 跑完。

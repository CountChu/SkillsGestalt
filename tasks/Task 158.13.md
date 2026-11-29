# Task 158.13 - 整理 rule script 與 rule doc 的呼叫時機

**Status**：
- 完成——hook 的規則 16 跑改到的 common script 的 test，`replace_task_boxes.py` 已刪，18 份 rule doc 的開頭一致，imp-app 的 test runner 改名成 `run_app_tests.py`；表 1 與表 2 給 [[Task 158]] 的 Step 7 用。

**Goal**：
- 一張表，列出 `common` 的每支 rule script 與每份 rule doc：
  - rule script：誰呼叫它（hook、skill 的 Step、另一支 script、agent 手動），在什麼時候，哪一份文件叫人執行它。
  - rule doc：什麼時候要讀它，哪一份文件叫人讀它。
  - 範圍：`scripts/` 與 `hooks/` 的 rule doc 與 rule script、`rules/` 的 rule doc，以及各 skill 的 rule script，例如 `check_ste.py`、`check_parity.py`、`depends_on.py`、`scan_skill.py`。
- 照表找出沒有人呼叫的 script，與文件說的和實際不一樣的地方。
- 各 rule doc 開頭說明讀與執行時機的那幾句，改成一致的寫法。

**Raised**：
- 2026-11-28，使用者問 `run_tests.py` 何時被呼叫、`run_tests.md` 何時被讀，發現沒有任何東西呼叫 `run_tests.py`，決定另開 sub task 整理所有 rule script 與 rule doc 的呼叫時機。

**Depends on**：
- [[Task 158.5]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158]] - 盤點規則，評估改成 deterministic check 與省 token | 它的 Step 7 照這個 task 的表改 `AGENTS-tmp.md` 的「follow X.md」句子，所以等這個 task。 |
| [[Task 158.5]] - run_skill_checks.py 一次跑完 README 的檢查，手動測試改成 test script | 它加的 `run_tests.py`、`run_skill_checks.py` 與 hook 的規則 12 會改變呼叫時機，等它結案再盤點。 |
| [[Task 158.16]] - imp-app 的 lifecycle record 與 {K} 編號由 script 寫 | 它加了 rule doc `lifecycle.md` 與 `save_step.md` 的規則 9、10，並讓 imp-app 的 `SKILL.md` 叫 `lifecycle.py`、`--append` 與 `--next-k`。 |
| [[Task 158.12]] - 縮短 task-rules.md：程式已擋的規則只留在 rule doc | 它已把 task-rules.md、run-data-rules.md 與幾份 SKILL pair 裡程式已擋的規則，縮成一行指向 rule doc；這些指向也是本 task 的表要列的「哪一份文件叫人讀它」。 |

## 1. 背景

- glossary 定義 rule doc：agent 只在改規則或改 skill、或執行 check-skill skill 時才讀它；各 rule doc 開頭也有一句「只在改規則或改 script，或執行 check-skill skill 時，才讀本檔」。
- [[Task 158]] 的表 6 已經列出 rule doc 現在何時被讀，可以當作起點。
- 但各 rule script 由誰、在什麼時候呼叫，散在 `hooks.md`、各 SKILL.md、各 README 與 `AGENTS-tmp.md`，沒有一處看得到全部。
- 例子：[[Task 158.5]] 的 Step 2 加的 `run_tests.py`：
  - 只有 `run_tests.md` 第 16 行叫人執行它；另外 6 份 rule doc 加的那一句指向各自的 `test_X.py`，不是 `run_tests.py`。
  - hook、skill、`AGENTS.md` 與 chore 都沒有呼叫它，[[Task 158.5]] 之後的 Step 也沒有。
  - `run_tests.md` 規則 3 的原因寫「commit 的 hook 可能在等這次執行」，但沒有 hook 執行它：要決定讓 hook 執行它，還是改掉這句。
- imp-app 也有一支 `skills/imp-app/scripts/run_tests.py`，用途不同，名字一樣，容易搞混。
- 2026-11-29 的更正：上面「沒有呼叫 `run_tests.py`」只對了一半。
  - [[Task 158.5]] 的 Step 4（`9831dcef`，在本 task 開出之後）讓 `run_skill_checks.py` 的規則 4 對 skill 的目錄跑 `run_tests.py`；hook 的規則 12 以 `--skip 3,6` 跑 `run_skill_checks.py`，規則 4 沒有跳過，所以 commit 改到一個 skill 時，hook 會跑那個 skill 的 test。
  - 仍然沒有人呼叫的是 `common/scripts/` 與 `hooks/` 的 test，例如 `test_check_rsdc.py` 與 `test_hooks.py`：它們不在任何 skill 的目錄裡。
  - 所以 `run_tests.md` 規則 3 的原因「hook 可能在等」，對 skill 的 test 已經成立。
- 本 task 開出之後新加的 rule doc 與 rule script，表也要列：
  - `save_step.md` 與 `save_step.py`（[[Task 158.9]]）。
  - c4、gen-rsdc-skill、imp-app、imp-home、write-note 與 write-topic 的 `gate.md` 與 `gate.py`（[[Task 158.3]]）。
  - `check_rsdc.md` 的規則 1 到 42（[[Task 158.7]] 與 [[Task 158.14]]）。
  - `check_md_style.py`，與 `md-style.md` 的「Checks of check_md_style.py」一節（[[Task 158.10]]）。
  - hook 的規則 13 與 14（[[Task 158.15]] 與 [[Task 158.10]]），與 `test_check_parity.py`（[[Task 158.8]]）。
  - imp-app 的 `lifecycle.md` 與 `lifecycle.py`，與 `save_step.md` 的規則 9 與 10，也就是 `--append` 與 `--next-k`（[[Task 158.16]]）。
  - 2026-11-29 的 `common` 有 18 份 rule doc，twin 不算：`scripts/` 9 份、`hooks/` 1 份、各 skill 的 `scripts/` 8 份。
- [[Task 158.16]] 之後，imp-app 的 `SKILL.md` 有更多地方叫 rule script，表也要列：
  - Step 0 的 adopted 與 5 處「Append to the lifecycle record」叫 `lifecycle.py`。
  - 7 種由 agent 數的 `{K}` 檔改由 step saver 的 `--next-k` 取號。
  - step_1、3、4、5、6 與 7 以 step saver 的 `--append` 存。

## 2. 結論

- 表 1 列出 common 的 23 支 script 由誰呼叫、哪些文件叫人執行它；表 2 列出 rule doc 開頭讀的時機，改完之後只剩一種寫法。
- 找到的三個落差都已處理：
  - common 的 11 支 test 沒有人跑：hook 的規則 16 在 commit 改到 script 時跑它的 test；Step 3 與 Step 4 的 commit 都由它跑過。
  - `replace_task_boxes.py` 沒有人用：刪掉。
  - 10 份 rule doc 與 glossary 說 check-skill 會讀 rule doc，實際不讀：拿掉那半句。
- `run_tests.md` 規則 3 的原因指名 hook 的規則 12；imp-app 的 test runner 改名成 `run_app_tests.py`，不再與 common 的 `run_tests.py` 同名。
- [[Task 158]] 的 Step 7 改 `AGENTS-tmp.md` 的「follow X.md」句子時，照表 1 的「呼叫它的」一欄。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `common` 的每支 rule script：呼叫它的 hook、Step 或 script，與叫人執行它的文件和行號。
- ✅ `common` 的每份 rule doc：叫人讀它的文件和行號，與它開頭寫的讀的時機。
- ✅ 沒有人呼叫的 script，與文件和實際不一樣的地方，例如 `run_tests.md` 規則 3。

### 收集的資料

- `common/scripts/` 有 22 支 script、`hooks/` 有 `hooks.py`，不算 test；各 skill 的 `scripts/` 另有 34 支，由各自的 SKILL.md 叫，見它們的 README。
- 誰提到每支 script，見表 1：以 `git ls-files` 的 `.md` 與 `.py` 找名字，不算 twin、task、dashboard、run 的資料與 CHANGES.md。
- 沒有人提到的：`replace_task_boxes.py`，是 [[Task 154]] 把 `[ ]` 換成圖示的一次性 script；`check_tasks.py` 的規則 22 已擋 `[ ]` 與 `[x]`。
- 沒有人跑的 test：`common/scripts/` 的 10 支與 `hooks/test_hooks.py`；只有各 rule doc 第 12 行左右叫改的人手動跑。
  `run_tests.py` 只跑 skill 目錄裡的 `test_*.py`，由 `run_skill_checks.py` 的規則 4 叫，hook 的規則 12 因此跑它。
- 18 份 rule doc 開頭讀的時機有兩種寫法（表 2）：10 份寫「改規則或 script，或執行 check-skill skill 時才讀」，8 份沒有 check-skill 那半句；glossary 的 rule doc 也寫 check-skill 會讀。
  check-skill 的 SKILL.md 沒有一步讀 rule doc，所以那半句與實際不一樣。
- 兩支 `run_tests.py`：`common/scripts/` 的跑一個 skill 的 test，imp-app 的（**test runner**）跑一個 app 的 unit test；imp-app 的只有它自己的 SKILL pair 與 README pair 提到。
- `run_tests.md` 規則 3 的原因「hook 可能在等」：對 skill 的 test 已成立，由 hook 的規則 12 經 `run_skill_checks.py` 的規則 4。

**表 1：common 的 rule script 由誰呼叫**

| Script | Rule doc | 呼叫它的 | 叫人執行它的文件 |
| --- | --- | --- | --- |
| `hooks.py` | `hooks.md` | git hook | AGENTS-tmp.md、task-rules.md、chore-rules.md |
| `check_change_tree.py` | 有 | hook 規則 4、`run_skill_checks.py` 規則 6 | AGENTS-tmp.md |
| `check_chores.py` | 有 | hook 規則 11 | AGENTS-tmp.md、chore-rules.md、6 個 chore |
| `check_md_style.py` | `md-style.md` 一節 | hook 規則 14 | AGENTS-tmp.md |
| `check_rsdc.py` | 有 | gen-rsdc-skill 的 `gate.py` | 5 個 SKILL.md |
| `check_tasks.py` | 有 | hook 規則 10 | AGENTS-tmp.md、task-rules.md、4 個 chore |
| `commit_own.py` | 有 | agent | AGENTS-tmp.md、task-rules.md、chore-rules.md |
| `depends_on.py` | — | hook 規則 8、多支 script 載入 | 9 個 SKILL.md、19 個 README |
| `run_skill_checks.py` | 有 | hook 規則 12 | AGENTS-tmp.md、19 個 README |
| `run_tests.py` | 有 | `run_skill_checks.py` 規則 4 | `run_tests.md` |
| `scripts/test_*.py`、`hooks/test_hooks.py` | 各自的 rule doc | hook 規則 16（Step 2 之後） | 各 rule doc 第 12 行 |
| `save_step.py` | 有 | 19 個 SKILL.md、imp-app 的 `resolve_session.py` | 19 個 SKILL.md |
| `new_task.py` | 有 | agent | task-rules.md |
| `gen_config.py` | — | hook 規則 6 | AGENTS-tmp.md、6 個 SKILL.md、4 個 chore |
| `scan_invisible.py` | — | hook 規則 7 | — |
| `renumber_rsdc.py` | — | `check_rsdc.py` 載入 | `check_rsdc.md`、`hooks.md` |
| `audit_keep_english.py` | — | agent | chore keep-english、chore-rules.md |
| `embed_views.py` | — | agent | gen-rsdc-app 與 gen-rsdc-skill 的 SKILL.md |
| `obsidian_link.py` | — | agent | 6 個 SKILL.md |
| `placeholders.py` | — | 7 支 script 載入 | 3 個 SKILL.md |
| `gen_agents_md.py` | — | `gen_config.py` | 2 個 chore |
| `publish_snapshot.py`、`setup_forge.py` | — | agent | chore |
| `replace_task_boxes.py` | — | —（Step 3 刪掉） | — |

**表 2：rule doc 開頭寫的讀的時機**

| 寫法 | Rule doc |
| --- | --- |
| 改規則或 script，或執行 check-skill skill 時才讀 | `hooks.md`、`check_change_tree.md`、`check_chores.md`、`check_rsdc.md`、`check_tasks.md`、`commit_own.md`、`new_task.md`、`run_skill_checks.md`、`run_tests.md`、`lint_skill.md` |
| 改規則或 script 時才讀 | `save_step.md`、6 份 `gate.md`、`lifecycle.md` |

### 要問使用者的問題

- ✅ 沒有人跑的 test 要由誰跑。
- ✅ 沒有人提到的 `replace_task_boxes.py` 怎麼處理。
- ✅ rule doc 開頭那幾句的一致寫法。
- ✅ 兩支 `run_tests.py` 要不要改名。
- ✅ 表放在哪裡。
- ✅ hook 的新規則要不要也跑 `test_hooks.py`。
- ✅ `run_tests.md` 規則 3 的原因怎麼改。

### 使用者的回答

- hook 加一條規則：commit 改到 `common/scripts/X.py` 或 `X.md` 時跑 `test_X.py`，改到 `hooks/` 或 `commit_own` 時跑 `test_hooks.py`，失敗就擋。
- 刪掉 `replace_task_boxes.py`。
- 拿掉 check-skill 那半句：表 2 第一列的 10 份 rule doc、中文版與 glossary 都改成「只在改規則或 script 時才讀」。
- imp-app 的 `run_tests.py` 改名成 `run_app_tests.py`。
- 表只放在本 task。
- 新規則也跑 `test_hooks.py`，只在改到時才跑。
- `run_tests.md` 規則 3 的原因指名 hook 的規則 12。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - hook 加規則 16：commit 改到 common 的 script 就跑它的 test。
  - 改 `hooks.py`、`hooks.md` 與中文版、`test_hooks.py`：pre-commit 對暫存的 `common/scripts/X.py`、`X.md` 或 `X-tw.md` 跑 `test_X.py`，對 `hooks/` 與 `commit_own` 跑 `test_hooks.py`；test 以清掉 `GIT_` 環境變數的子行程跑，失敗就是 FAIL。
  - 檢查：`test_hooks.py` 全過（[[Task 158.8]] 留下的 2 個規則 12 case 除外），`check_ste.py --ste` 與 `check_parity.py` 給 PASS；結果寫進「7. 日誌」。
- ✅ Step 3 - 刪掉 `replace_task_boxes.py`，改 rule doc 的開頭。
  - 刪 `common/scripts/replace_task_boxes.py`。
  - 表 2 第一列的 10 份 rule doc 與中文版、glossary 與中文版拿掉 check-skill 那半句；`run_tests.md` 與中文版的規則 3 原因指名 hook 的規則 12。
  - 檢查：`check_ste.py --ste` 給 PASS，`check_parity.py` 與 `diff_md.py --verify` 0 failure；結果寫進「7. 日誌」。
- ✅ Step 4 - imp-app 的 `run_tests.py` 改名成 `run_app_tests.py`。
  - `git mv`，改 imp-app 的 SKILL pair 與 README pair 裡的名字。
  - 檢查：`run_skill_checks.py imp-app` 0 failure；結果寫進「7. 日誌」。
- ✅ Step 5 - 驗證並結案。
  - 做「5. 驗證」的檢查；CHANGES.md 加一筆；[[Task 158]] 的清單與摘要表跟著改。
  - 結果寫進「5. 驗證」與「2. 結論」。

## 5. 驗證

- 表的每一列都對得到文件的行號或 hook 的規則；改過的 rule doc 通過 `check_ste.py`，twin 通過 `check_parity.py`。
  - 結果：通過；表 1 的 hook 一欄對到 `hooks.py` 的 `rule4`、`rule6` 到 `rule8`、`rule10` 到 `rule12`、`rule14` 與 `rule16`；Step 2 到 Step 4 改的 13 份英文檔 `check_ste.py --ste` 給 PASS，中文版 0 failure。
- 一個只改 `common/scripts/save_step.py` 的 commit，hook 跑 `test_save_step.py`；test 失敗時 commit 被擋。
  - 結果：通過；`test_hooks.py` 的兩個規則 16 案例用 `new_task.py` 做（test 通過就 commit、失敗就擋），Step 3 的 commit 由規則 16 跑了 8 支 test，約 2 分 46 秒。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-28

#### 當天摘要

- 提出
  - 使用者問 `run_tests.py` 何時被呼叫、`run_tests.md` 何時被讀之後，決定開這個 sub task；先回答 7 個問題：範圍是 `common` 全部、成果是表加改文件、[[Task 158]] 的 Step 7 等這個 task、Depends on 是 [[Task 158.5]]、`run_tests.md` 規則 3 的問題記在這裡。
- [[Task 158.5]] 結案
  - Status 改成可以開始；當時記下「規則 12 沒有呼叫 `run_tests.py`」，2026-11-29 更正，見背景。

#### 當天成果

- 狀態：尚未開始——[[Task 158.5]] 已結案，可以開始收集資料。
- commit：`7f433288` 開出本 task。

### 2026-11-29

#### 當天摘要

- 照現況更新
  - 背景更正：`run_skill_checks.py` 的規則 4 跑 skill 的 test；列出開出之後新加的 rule doc 與 rule script，其中有 [[Task 158.16]] 的 `lifecycle.md`。
- Step 1：收集資料，問完 7 題
  - 表 1 與表 2；沒有人提到 `replace_task_boxes.py`，common 的 11 支 test 沒有人跑，check-skill 不讀 rule doc。
- Step 2：hook 的規則 16
  - commit 改到 `common/scripts/X` 時跑 `test_X.py`，改到 `hooks/` 或 `commit_own` 時跑 `test_hooks.py`；`test_hooks.py` 52 個全過。
- Step 3 與 Step 4：刪 script、改 rule doc 的開頭、改名 test runner
  - `replace_task_boxes.py` 刪掉，[[Task 154]] 的連結改成 inline code；10 份 rule doc 與 glossary 拿掉 check-skill 那半句；imp-app 的 `run_tests.py` 改名成 `run_app_tests.py`，[[Task 159]] 的連結跟著改。
- Step 5：驗證並結案
  - 兩項驗證都通過；CHANGES.md 加一筆；[[Task 158]] 的清單與摘要表標成完成。

#### 當天成果

- 狀態：完成——hook 的規則 16 跑改到的 common script 的 test，`replace_task_boxes.py` 已刪，18 份 rule doc 的開頭一致，imp-app 的 test runner 改名成 `run_app_tests.py`；表 1 與表 2 給 [[Task 158]] 的 Step 7 用。
- commit：`7d9fb68f`、`74306ee1`（Step 1）、`3fc465f3`（Step 2）、`498eede5`（Step 3）、`4c7c338a`（Step 4），以及本次結案。
- 中文版：chinese run 261129.28 到 261129.39、261129.43 與 261129.44，`check_parity.py` 與 `diff_md.py --verify` 0 failure。

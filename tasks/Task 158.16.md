# Task 158.16 - imp-app 的 lifecycle record 與 {K} 編號由 script 寫

**Status**：
- 完成——imp-app 的 lifecycle record 由 `lifecycle.py` 寫，step file 的累加與 `{K}` 由 step saver 的 `--append` 與 `--next-k` 做，Run Number 的接續由 session resolver 做；完整的實跑交給 [[Task 162.1]]。

**Goal**：
- imp-app 的 lifecycle record、Run Number 的接續，以及會重複的 command 的 step file 與 `{K}` 編號的 data file，都由 script 寫。
  - imp-app 的 `SKILL.md` L254–258、L266–268、L282–297 與 L298–299 縮成指向 script 規則的一行。

**Raised**：
- 2026-11-28，[[Task 158.9]] 把 imp-app 的兩列另開成 sub task

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.9]] - run record 的共用 script | 它的表 1 有 imp-app 的兩列，使用者選了另開成本 task；共用的 step saver 目前以 `--no-step-file` 給 imp-app 用。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 已結案：imp-app 不寫 MD report，`Prompts.md` 併進 History.md，SKILL pair 與 README pair 都已改；本 task 從它改好的 imp-app 開始。 |
| [[Task 162.1]] - imp-app 拿掉 MD report 之後，實跑 vibe 到 doc 並跑 check-skill | 它的實跑也驗本 task 的 step file、`{K}` 檔與 lifecycle record，使用者選了本 task 不另外實跑。 |
| [[Task 158.3]] - 各 skill 的 Step 0 script 擋錯的輸入 | 它給 imp-app 加了 Gate，Gate 的規則 1「lifecycle 單向進行」讀 lifecycle record。 |

## 1. 背景

- 這兩列來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10，[[Task 158.9]] 的表 1 也列了它們，犯過 0 次：
  - 除了 `test`、`start` 以外的每個 command 都寫進 lifecycle record；一個 app 一個 Run Number，`--new` 才開新的 run；MD report 只建立一次；lifecycle record 與 prompt log 留在 app dir。
  - 會重複的 command，step file 每次加一筆；Working Dir 的 data file 用 `{K}` 編號、不寫第二次。
- [[Task 158.9]] 的共用 step saver 會覆寫 step file，所以 imp-app 以 `--no-step-file` 跑它，只更新 run record；`--append` 與 `{K}` 編號留給本 task。
- 2026-11-29 的 imp-app `SKILL.md`：Run Number 的接續已有一部分由 script 做。
  - session resolver `resolve_session.py` 為新的 run 叫 step saver 取號、寫 run record（L485），之後的 command 重開同一個 run，`--new` 才開新的 run（L484）。
  - Step 0 與最後一步以 `--no-step-file` 更新 run record（L496、L562）。
- [[Task 162]] 的 Step 2（`edcbfae8`）已拿掉 MD report，「MD report 只建立一次」這條規則就沒有了；prompt log 現在是 `docs/History.md`，它的規則在 L259–265。
  - 它的 Step 3 還沒做，要改 imp-app 的 README pair 與 gen-rsdc-app，不改 `SKILL.md`。

## 2. 結論

- Goal 的四件事都由 script 做了：
  - lifecycle record：新的 `lifecycle.py`（rule doc `lifecycle.md`）寫每一筆與 **phase**，SKILL.md 的 5 處與 Step 0 的 adopted 都叫它。
  - Run Number 的接續：本來就由 session resolver 做，規則只縮成一行。
  - step file 的累加：step saver 的 `--append`，同一個 key 可給多次；imp-app 不再用 `--no-step-file`。
  - `{K}`：step saver 的 `--next-k`，一個 command 的幾種檔用同一個 `{K}`；原本就由 script 取號的 3 種不變。
- `SKILL.md` 的規則各縮成粗體一句加一行指向 script；`{K}` 的檔名清單留著。
- 在暫存 workspace 模擬兩次 update 與一次兩個 target 的 deploy，結果見表 2；agent 實際照 SKILL.md 跑一輪，由 [[Task 162.1]] 驗。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ imp-app 每個 command 寫 lifecycle record、step file 與 `{K}` 檔的地方，以及 [[Task 162]] 的 Step 3 要改 README pair 的哪些節。
- ✅ session resolver 已經做到哪裡：Run Number 的接續是否都由它做，剩下的是否只有 lifecycle record、step file 的累加與 `{K}`。

### 收集的資料

- [[Task 162]] 已結案：Step 3（`94b9b25a`）改完 README pair 與 gen-rsdc-app，Step 4（`91a7c5a5`）寫了 CHANGES.md；從 `3eda9aee` 起 imp-app 的 `SKILL.md` 沒有再改，Goal 的行號仍對。
- Run Number 的接續已全由 session resolver 做（L482–488）：新的 run 由它叫 step saver 取號，之後的 command 重開同一個 run，`--new` 才開新的；L257–258 與 L266–268 只剩文字要縮。
- lifecycle record 的 `history` 與 **phase** 由 agent 手寫，有 5 處：L554 vibe、L609 reverse、L675 update、L837 deploy、L944 doc。
  - `code_hashes.py --record` 只寫 `codeHashes`、`codeHashesAt` 與 `codeHashesCommit`，`gate.py` 只讀 `history` 與 `phase`。
  - `experiment/UnitConv173/.imp-app.json` 的每筆 history 有 `command`、`at`、`run` 與 `note`。
- step file 每次加一筆的 step_1、3、4、5、6、7 由 agent 手寫；共用的 step saver 會覆寫 step file，所以這些 step 都以 `--no-step-file` 叫它。
- `{K}` 檔有 3 種已由 script 取號，7 種由 agent 自己數，見表 1。
- 以前的 run：261126.1 與 261126.2 的 reverse 檔沒有 `{K}`，例如 `reverse-parity-wireframe.txt`，261127.1 才有；261126.2 與 261127.1 在 Working Dir 留了改 run record 的臨時 script `rr.py` 與 `runrec.py`。

**表 1：imp-app 的 `{K}` 檔由誰取號**

| 檔 | Step | 取號的 |
| --- | --- | --- |
| `unit-tests-{K}.json` | 1、3、4 | `run_tests.py` |
| `deploy-{target}-{K}.json` | 6 | `deploy_app.py` |
| `code-diff-{K}.txt` | 7 | `code_hashes.py --compare --diff` |
| `vibe-{K}-probes.txt`、`vibe-{K}-server.log` | 1 | agent |
| `update-{K}-probes.txt`、`update-{K}-server.log`、`{app}-copy-{K}\` | 3 | agent |
| `dsl-draft-{K}/workspace.dsl` | 3 | agent |
| `reverse-{K}-parity-wireframe.txt` | 2 | agent |
| `doc-{K}/` | 7 | agent |
| `{command}-{K}-{what}.yaml`、`{command}-{K}-server.log` | 1–4、7 | agent |

### 要問使用者的問題

- ✅ step file 每次加一筆由哪個 script 寫。
- ✅ lifecycle record 的 `history` 與 **phase** 由哪個 script 寫。
- ✅ 由 agent 自己數的 7 種 `{K}` 檔怎麼取號。
- ✅ 取號的指令放在哪裡。
- ✅ `SKILL.md` 的規則縮到什麼程度。
- ✅ 驗證做到哪裡。
- ⊘ 等 [[Task 162]] 的 Step 3 改完 README pair 再做：不用問，[[Task 162]] 已結案。

### 使用者的回答

- 共用的 step saver 加 `--append KEY=JSON`：把一筆加到 step file 的那個 list 後面，其他 key 不動；imp-app 改用它，不再用 `--no-step-file`。
- imp-app 新增 `lifecycle.py`：加一筆 `history`、設 **phase**（deploy 不改 **phase**），其他 key 不動；附 rule doc `lifecycle.md` 與中文版、測試。
- 7 種 `{K}` 檔由一個取號的指令印出下一個 `{K}`，`SKILL.md` 每處叫它，不再自己數。
- 取號的指令是共用 step saver 的 `--next-k PATTERN`：照 run 的 Working Dir 印出下一個 `{K}`，不寫檔。
- 每條規則留粗體那一句，下面一行指向寫它的 script 與 rule doc；`{K}` 的檔名清單留著；各 step 的「Append to the lifecycle record」改成 `lifecycle.py` 的指令範例。
- 驗證：單元測試，加上在 scratchpad 的暫存 workspace 把同一個 command 的指令連跑兩次；完整的實跑由 [[Task 162.1]] 做，並寫進它的 task 檔。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - step saver 加 `--append` 與 `--next-k`。
  - 改 `common/scripts/save_step.py`、`save_step.md` 與中文版：`--append KEY=JSON` 把一筆加到 step file 的 list，`--next-k PATTERN` 印出 Working Dir 裡下一個 `{K}`；`test_save_step.py` 加這兩個的案例。
  - 檢查：`test_save_step.py` 全過，`check_parity.py` 0 failure，`check_ste.py --ste` 給 PASS；結果寫進「7. 日誌」。
- ✅ Step 3 - imp-app 新增 `lifecycle.py`。
  - 新增 `imp-app/scripts/lifecycle.py`、`lifecycle.md` 與中文版、`test_lifecycle.py`：`--append --command X --run R --note N [--target T]` 加一筆 `history`，除了 deploy 之外設 **phase**，其他 key 不動。
  - 檢查：`test_lifecycle.py` 全過，`check_parity.py` 0 failure，`check_ste.py --ste` 給 PASS；結果寫進「7. 日誌」。
- ✅ Step 4 - imp-app 的 SKILL pair 與 README pair 改叫這些 script。
  - `SKILL.md` 與中文版：L254–258、L266–268、L282–297 與 L298–299 的規則各縮成粗體一句加一行指向 script；5 處「Append to the lifecycle record」改成 `lifecycle.py` 的範例；step_1、3、4、5、6、7 改用 `--append`；7 種 `{K}` 檔改用 `--next-k`；CONFIGURATION 加 `lifecycle.py`。
  - README pair 照它的「When the Skill Is Changed」改。
  - 檢查：`run_skill_checks.py imp-app` 0 failure，`check_parity.py` 與 `diff_md.py --verify` 0 failure；結果寫進「7. 日誌」。
- ✅ Step 5 - 驗證並結案。
  - 做「5. 驗證」的檢查；在 [[Task 162.1]] 的 task 檔寫上它的實跑也驗本 task；CHANGES.md 加一筆。
  - 結果寫進「5. 驗證」與「2. 結論」。

## 5. 驗證

- imp-app 的 command 重複兩次時，step file 有兩筆、`{K}` 檔有兩份，第二次不覆寫第一次；lifecycle record 每個 command 一筆。
  - 在 scratchpad 的暫存 workspace 以 step saver 與 `lifecycle.py` 模擬；完整的實跑由 [[Task 162.1]] 做。
  - 結果：通過，見表 2。

**表 2：暫存 workspace 的模擬結果**

| 檢查 | 結果 |
| --- | --- |
| 兩次 update 的 `--next-k "Demo-copy-{K}/" --next-k "update-{K}-*"` | 第一次 1，第二次 2 |
| `Demo-copy-{K}/`、`update-{K}-probes.txt`、`update-{K}-server.log` | 各兩份，第一次的沒被覆寫 |
| 兩次 `--step 3 --append updates=...` 之後的 `step_3.yaml` | `updates` 有兩筆，`updateCount` 是 2 |
| 一次 `--step 6` 給兩個 `--append deploys=...` | `deploys` 有兩筆，照順序 |
| `lifecycle.py` 寫 vibe、update、update、deploy | `history` 四筆，**phase** 是 `update`，deploy 沒改它 |
| run record 的 `prompts` | 三項：新的 run 與兩次 update |
| `test_save_step.py`、`test_lifecycle.py` | 17 個與 7 個案例全過 |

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

- 開 task
  - [[Task 158.9]] 的使用者選擇把表 1 的 imp-app 兩列另開成本 task。

#### 當天成果

- 狀態：尚未開始——[[Task 158.9]] 開出，還沒開始收集資料；動手前先看 [[Task 162]] 的進度。
- 建立本 task 檔。

### 2026-11-29

#### 當天摘要

- 照現況更新兩次
  - Goal 的行號照 imp-app `SKILL.md` 改；[[Task 162]] 的 Step 2 拿掉 MD report 之後，「MD report 只建立一次」這條規則沒有了。
  - Related 的 [[Task 162]] 一列改成它已結案，加 [[Task 162.1]]。
- Step 1：收集資料，問完 6 題
  - Run Number 的接續已由 session resolver 做；lifecycle record 有 5 處、step file 有 6 個 step 由 agent 手寫；`{K}` 檔 3 種由 script 取號，7 種由 agent 數（表 1）。
  - 使用者選了 step saver 加 `--append` 與 `--next-k`、imp-app 新增 `lifecycle.py`、規則各縮成一行、實跑交給 [[Task 162.1]]。
- Step 2：step saver 加 `--append` 與 `--next-k`
  - `save_step.md` 與中文版加規則 9、10；`test_save_step.py` 加 4 個案例。
- Step 3：imp-app 新增 `lifecycle.py`
  - rule doc `lifecycle.md` 與中文版有 4 條規則；`test_lifecycle.py` 有 7 個案例。
- Step 4 與 Step 5：imp-app 叫這些 script，驗證並結案
  - SKILL pair 與 README pair 改叫 `lifecycle.py`、`--append` 與 `--next-k`，不再用 `--no-step-file`；deploy 要加好幾筆，所以 `--append` 的同一個 key 可給多次。
  - 暫存 workspace 的模擬通過（表 2）；[[Task 162.1]] 寫上它的實跑也驗本 task；CHANGES.md 加一筆。

#### 當天成果

- 狀態：完成——imp-app 的 lifecycle record 由 `lifecycle.py` 寫，step file 的累加與 `{K}` 由 step saver 的 `--append` 與 `--next-k` 做，Run Number 的接續由 session resolver 做；完整的實跑交給 [[Task 162.1]]。
- commit：`3eda9aee`、`c32612c2`（Step 1）、`42c53445`（Step 2）、`278829a8`（Step 3）、`ed4aa447`（Step 4），以及本次結案。
- 測試：`test_save_step.py` 17 個、`test_lifecycle.py` 7 個案例全過；SKILL pair、README pair、`save_step.md` pair 與 `lifecycle.md` pair 的 `check_parity.py` 0 failure（chinese run 261129.23 到 261129.27）。
- `run_skill_checks.py imp-app` 0 failure。

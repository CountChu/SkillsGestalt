# Task 158.5 - run_skill_checks.py 一次跑完 README 的檢查，手動測試改成 test script

**Status**：
- 完成——`run_skill_checks.py` 一次跑完 README 中程式能做的檢查，hook 的規則 12 在 commit 時對改到的 skill 執行它；rule doc 與 4 個 skill 的手動測試改成 14 支 test script，`run_tests.py` 一次跑完；19 份 README 與 template 的清單縮成一行；端對端測試仍是手動，見結論。

**Goal**：
- 寫 `run_skill_checks.py`，一次跑完 README 列的檢查；README 的手動測試改成 test script，或跑完 skill 之後驗結果的檢查。
  - 每條規則的 md 縮成一行指向檢查；檢查擋下錯時，錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- [[Task 158.1]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.4]] - check_tasks.py 加檢查 | 它的 4 個 harness 是改成 test script 的起點；它的 hook 規則 10、11 是接 hook 的做法。 |
| [[Task 158.10]] - md-style 的檢查 | 它也要在 `hooks.py` 加規則，兩個 task 一個做完再做另一個。 |

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- 共 27 條規則，找得到的犯錯共 2 次；最後五列是 [[Task 158.1]] 與 [[Task 158.4]] 完成之後加的，不在盤點表裡：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `imp-app/SKILL.md` L220–222、L235–240 | app dir 是原始碼：deploy 只往外複製；`test`、`start`、`deploy` 不改 app dir（deploy 只加自己的 lifecycle record 項目）；`vibe`、`reverse`、`update`、`doc` 不留下 server，並在結尾說出沒有觀察到的事 | deploy 與 test script 比對 app dir 的 hash；結尾的 server 檢查由 Step script 做 | 0 |
| `asd-ste/README.md` L475–476、L486–488、L492 | 改完要跑：3 對檔案的 `check_parity.py`、`depends_on.py check`、`/check-skill asd-ste`、`check_rsdc.py --tw --c4` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 1 |
| `ask-note/README.md` L167–170 | 改完要跑：`depends_on.py check`、`/check-skill ask-note` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `ask-note/README.md` L171–172 | 在系統暫存目錄做兩份 note 跑 `search_notes.py`，確認 section、行號、日期、排序、大小寫都對，而且不寫檔 | 寫 test_search_notes.py：在暫存目錄建兩份 note，assert section、行號、日期、排序、大小寫，且沒寫檔。 | 0 |
| `c4/README.md` L272–276 | 改完要跑：3 對檔案的 `check_parity.py`、`depends_on.py check`、`/check-skill c4` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `check-md-deps/README.md` L180–184 | 改完要跑：`check_parity.py` ×2、`depends_on.py check`、`/check-skill check-md-deps` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `check-md-deps/README.md` L185 | 在暫存目錄準備格式錯誤、dependency 變動、twin 有未 commit 變更的檔案，確認 Dependency Scanner 給出 `UNCHANGED`／`malformed`／`CHANGED`／`FULL` | 寫 test_scan_md_deps.py：在暫存目錄建三種 fixture，assert verdict 為 UNCHANGED／malformed／CHANGED／FULL。 | 0 |
| `check-rsdc/README.md` L368–372 | 改完要跑：`check_parity.py` ×2、`depends_on.py check`、`/check-skill check-rsdc` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 1 |
| `check-skill/README.md` L313–318 | 改完要跑：在 asd-ste、gen-skill、check-skill 上跑 `scan_skill.py`，3 對檔案的 `check_parity.py`、`depends_on.py check`、`/check-skill check-skill` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `check-wiki-doc/README.md` L207–210 | 改完要跑：`depends_on.py check`、`/check-skill check-wiki-doc` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `check-wiki-doc/README.md` L211–212 | 把架構文件複製到暫存目錄，跑一個準則，確認 Step 4 之後是 `UNCHANGED`、狀態表有結果、HTML 圖有每一條 edge | 寫 test_check_wiki_doc.py：複製 fixture 架構文件，assert Step 4 後為 UNCHANGED、狀態表有結果、HTML 圖有每條 edge。 | 0 |
| `chinese/README.md` L220–224 | 改動後跑 `check_parity.py`（兩組）、`depends_on.py check`、`/check-skill chinese` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `clean-checkpoints/README.md` L173–176 | 改動後跑 `depends_on.py check` 與 `/check-skill clean-checkpoints` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `clean-checkpoints/README.md` L177–178 | 在暫存目錄做假 workspace，跑 `list` 與 `recycle` 驗證每個 verdict | 寫 test_clean_checkpoints.py：建假 workspace，assert list 與 recycle 的每個 verdict。 | 0 |
| `compile-skill/README.md` L231–236 | 改動後跑 `check_parity.py`（四組）、`depends_on.py check`、`check_rsdc.py --rsdc`（含 `--tw`）、`/check-skill compile-skill` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `compile-skill/README.md` L237 | 改到 Compiled Script 的規格時，compile 一個暫用 skill，確認 Step 3、4 通過後刪掉 | 寫 test_compile_skill.py：compile 一個 fixture skill，assert Step 3、4 的 script 通過，再刪掉。 | 0 |
| `gen-imp-app/README.md` L231–236 | 改動後跑 `depends_on.py check`、`/check-skill gen-imp-app`，並用一個小型 owner skill 測 `check_owner_skill.py`（含三種必須失敗的情況） | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 端對端的小 skill／app 測試另見手動測試列。 [[Task 163]] 已把 gen-imp-app 搬到 `skill-groups/archived/`，`run_skill_checks.py` 只看 `skillGroups`，這一列不用做。 | 0 |
| `gen-rsdc-app/README.md` L278–283 | 改動後跑 `check_parity.py`、`depends_on.py check`、`/check-skill gen-rsdc-app`，再用一個小 app 跑一次 skill | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 端對端的小 skill／app 測試另見手動測試列。 | 0 |
| `gen-rsdc-skill/README.md` L377–382 | 改動後跑 `check_parity.py`、`depends_on.py check`、`/check-skill gen-rsdc-skill`，再用一個小 skill 跑一次，Step 9、11 沒有 `[FAIL]` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 端對端的小 skill／app 測試另見手動測試列。 | 0 |
| `gen-skill/README.md` L266–271 | 改動後跑 `check_parity.py`、`depends_on.py check`、`/check-skill gen-skill`，再產一個暫用 skill 跑 check-skill，確認它出現在 AGENTS.md 後刪掉 | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 端對端的小 skill／app 測試另見手動測試列。 | 0 |
| `imp-app/README.md` L395–396 | `depends_on.py check` 都是 UNCHANGED，否則讀過再 record；`/check-skill imp-app` 沒有問題，或對每個結果做決定 | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `imp-home/README.md` L283–284 | `depends_on.py check` 與 `/check-skill imp-home` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `imp-home/README.md` L285 | 在暫存目錄依序跑 setup、gen、update，再跑 test 與 run；確認第一次 update 後拒絕 setup 與 gen，test 顯示 link list 的每個 button | 在 test_hub.js 或新的 test_imp_home.py 加一項：第一次 update 後 assert 拒絕 setup 與 gen（拒絕 gen 目前沒有 script 查）。 | 0 |
| `reformat-md/README.md` L172–173 | `depends_on.py check` 與 `/check-skill reformat-md` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `write-note/README.md` L146–147 | `depends_on.py check` 與 `/check-skill write-note` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `write-note-new-files/README.md` L157–158 | `depends_on.py check` 與 `/check-skill write-note-new-files` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `write-topic/README.md` L143–144 | `depends_on.py check` 與 `/check-skill write-topic` | 寫 run_skill_checks.py <skill>：從 README 的 checks 清單一次跑完 check_parity.py、depends_on.py check、scan_skill.py 等 script，並在 git pre-commit hook 對改到的 skill 執行；/check-skill 仍由人跑。 | 0 |
| `check_change_tree.md` 的 5 條規則 | 每條規則的對錯例子，跑 `check_change_tree.py` 得到 rule doc 寫的訊息（[[Task 158.1]] 的 Step 5 在 scratchpad 的假 workspace 手動驗過） | 寫 test_check_change_tree.py：建假 workspace，對每個例子 assert 訊息與 rule doc 一致；改規則或 script 時跑 | 0 |
| `check_tasks.md` 的 29 條規則 | 每條規則的對錯例子，跑 `check_tasks.py` 得到 rule doc 寫的訊息（[[Task 158.4]] 在暫存目錄驗過 43 個） | 寫 test_check_tasks.py：從 `checkpoints/158.5-harness/check_tasks_examples.py` 改寫 | 0 |
| `check_chores.md` 的 20 條規則 | 每條規則的對錯例子（[[Task 158.4]] 驗過 24 個） | 寫 test_check_chores.py：從 `check_chores_examples.py` 改寫 | 0 |
| `new_task.md` 的 4 條規則 | 每條規則的對錯例子（[[Task 158.4]] 用 bare 的 origin 與兩個 clone 驗過 7 個） | 寫 test_new_task.py：從 `new_task_examples.py` 改寫 | 0 |
| `hooks.md` 的 11 條規則與 `commit_own.md` 的 5 條規則 | 每條規則的對錯例子，在裝了 hook 的 clone 實際 commit（[[Task 158.6]] 驗過 26 個，[[Task 158.4]] 驗過規則 10、11 的 6 個） | 寫 test_hooks.py：從 `hooks_1_9_examples.py` 與 `hooks_10_11_examples.py` 改寫 | 0 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。

## 2. 結論

- 做到的：
  - `run_skill_checks.py <skill>` 一次跑完 README 中程式能做的檢查：每個 twin 的 `check_parity.py`、README 的 `depends_on.py check`、skill 的 test、README 的 checks 區塊與 `check_change_tree.py`；6 條規則寫在 [run_skill_checks.md](../skill-groups/common/scripts/run_skill_checks.md)。
  - hook 的規則 12 在 commit 改到 skill 的檔時，執行 `run_skill_checks.py --index --skip 3,6`，FAIL 擋下 commit，見 [hooks.md](../skill-groups/common/hooks/hooks.md)。
  - 表 1 最後五列的 rule doc 例子與 4 個 skill 的手動測試改成 test script，放在被測的 script 旁邊；[run_tests.py](../skill-groups/common/scripts/run_tests.py) 一次跑完 14 支 test，包括 `test_*.js`。
  - 19 份 README、twin 與 `README-tmp.md` 的清單，標準的檢查縮成一行；asd-ste 與 compile-skill 有 checks 區塊；CHANGES.md 的 2026-11-28 那一筆告訴 Forge。
- 驗證：
  - 「5. 驗證」第一條：14 支 test 都 PASS，它們就是各 rule doc 的對錯例子；每支 test 都做過故意改壞的檢查，對的例子會失敗，訊息寫出修法。
  - 「5. 驗證」第二條：`run_skill_checks.py` 對 19 個 skill PASS，working tree 66 項、`--index --skip 3,6` 44 項；31 份 README 與 twin 的 `depends_on.py check` 都是 UNCHANGED；沒有要修的檔。
- 沒做到的：
  - Goal 的後半「跑完 skill 之後驗結果的檢查」沒有做；要實際跑一次 skill 的端對端測試仍是手動，例如 check-wiki-doc、compile-skill、gen-skill、write-note、write-note-new-files 與 write-topic，照 Step 1 的回答留著。
  - check-skill 的 `scan_skill.py` 要 run number、會寫檔，結果也要判斷，留在 README 手動跑。
  - 表 1 的 imp-app 那一列沒做，留給 imp-app 的 task；表 1 的 gen-imp-app 已封存。
  - imp-home「第一次 update 之後拒絕 gen」只寫在 SKILL.md；[[Task 158.3]] 的 Step 0 gate script 會做，已記在它的背景。
- `checkpoints/158.5-harness/` 的 5 個舊 harness 已被 test script 取代，留給 clean-checkpoints 清掉。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 表 1 的行號重新核對：imp-app、gen-rsdc-app、gen-rsdc-skill 的 README 與 SKILL 在本 task 開出之後又改過。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。

### 收集的資料

- [[Task 158.1]] 完成：[check_change_tree.py](../skill-groups/common/scripts/check_change_tree.py) 已經會找 README 的「When the Skill Is Changed」那一節，也會把 `common/`、skill 的名稱等路徑解析成 workspace 的路徑。
  - README 的「After a change, do the checks…」清單就在相依樹的 fenced block 下面，`run_skill_checks.py` 可以重用這兩段程式。
- [[Task 158.4]] 為 4 支 script 寫了暫時的 harness；它們與 [[Task 158.6]] 的 harness 已複製到 `checkpoints/158.5-harness/`，那裡不在 git，`README.txt` 寫了每一支怎麼跑；手動測試改成 test script 時可以照它們的做法：
  - `check_tasks.py`：在暫存目錄做 3 個 task 檔與摘要的小 workspace，每個例子改一處，比對 `[FAIL] rule N` 那一行與下面的細節行，共 43 個例子；規則 23 另外建一個有 `origin/main` 的 git repository。
  - `check_chores.py`：同樣的小 workspace 加 `config.yaml` 與另一個 agency 的目錄，24 個例子。
  - `new_task.py`：一個 bare 的 origin 與兩個 clone，7 個例子，規則 4 在同一個 process 裡改掉 `numbers()` 來模擬別的 session。
  - hook：clone 這個 repo、裝上 hook，實際 commit，6 個例子。
  - 這些例子就是 `check_tasks.md`、`check_chores.md`、`new_task.md` 與 `hooks.md` 寫的對錯例子。
- 19 個 skill 的 README 都有「After a change, do the checks that apply to it:」清單，共 81 條，是一般的英文條列，不是指令清單，見表 2。
  - 固定寫法的只有 `depends_on.py check`（19 條）與 `check_parity.py`（12 條）：有 `-tw.md` 的檔就有 `check_parity.py`，每份 README 都有 `depends_on.py check`。
  - hook 的規則 8 已對 staged 的 Markdown 檔執行 `depends_on.py check`，報 WARN；twin 只改一邊的檢查是 [[Task 158.8]] 的範圍。
  - 其他 script 的指令各有參數，asd-ste 一份就有 10 條。
- repo 已有 3 支 test script，README 都提到：imp-app 的 `test_code_hashes.py`、imp-home 的 `test_hub.js`、reformat-md 的 `test_reformat.py`。
- 表 1 的行號有 8 處移了：ask-note 167→168、gen-rsdc-app 278→294、gen-rsdc-skill 377→388、imp-app 395→405、imp-home 283→280、reformat-md 172→170、write-note 146→145、write-note-new-files 157→156；其他的沒變。
- 會影響的檔：19 份 README 與它們的 twin、`templates/README-tmp.md`（gen-skill 用它寫 README）、`hooks.md` 與 `hooks.py`，以及 Forge 的 skill；另一個 session 正在改 imp-app、gen-rsdc-app 與 gen-rsdc-skill。

**表 2：README 的檢查清單**

| 種類 | 條數 | 程式能不能自己跑 |
| --- | --- | --- |
| `depends_on.py check` | 19 | 能；hook 的規則 8 已對 staged 的檔跑 |
| `check_parity.py` | 12 | 能；從 `-tw.md` 就知道要比哪幾對 |
| `/check-skill` | 19 | 不能，要 AI 判斷 |
| 跑一次 skill 的端對端測試 | 13 | 大多不能；ask-note、clean-checkpoints 等少數是純程式 |
| 其他 script 的指令與細節 | 18 | 能，但每條的參數不同 |

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN。
- ✅ `run_skill_checks.py` 要不要也用 `--files` 給這次改的檔，跑 `check_change_tree.py`：改完 skill 就看到漏改的 WARN，不用等 commit 時的 hook；但會在 README 的 checks 清單之外多跑一個檢查。
- ✅ hook 怎麼接：表 1 寫「在 git pre-commit hook 對改到的 skill 執行」。
  建議照 [[Task 158.4]] 的規則 10、11，在 `hooks.md` 加規則 12，`hooks.py` 在 staged 有某個 skill 的檔時執行 `run_skill_checks.py`；[[Task 158.10]] 也要改 `hooks.py`，兩個 task 不同時做。
- ✅ test script 放在哪裡、怎麼一次跑完，例如 `skill-groups/common/scripts/tests/` 與一支總的 runner。

### 使用者的回答

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。
- 分兩輪問了 7 題：
  - `run_skill_checks.py` 從檔推出標準的檢查：有 `-tw.md` 就跑 `check_parity.py`，README 就跑 `depends_on.py check`；其他的指令寫進 README 的一個 checks 區塊，程式照跑。
  - hook 加規則 12，只對 commit 改到的 skill 執行；`check_parity.py` 的 FAIL 擋下 commit，`depends_on.py check` 留給規則 8；twin 由誰報，與 [[Task 158.8]] 說好。
  - 改成 test script 的：rule doc 的 5 組例子（`check_change_tree.md`、`check_tasks.md`、`check_chores.md`、`new_task.md`、`hooks.md` 與 `commit_own.md`），加上純程式的 4 個（ask-note 的 `search_notes.py`、check-md-deps 的 scanner、clean-checkpoints 的 list 與 recycle、imp-home 拒絕 gen）；要跑 skill 的端對端測試留著手動。
  - test script 放在被測的 script 旁邊，照 `test_code_hashes.py` 的做法；加一支 `run_tests.py` 一次跑完所有 `test_*.py` 與 `test_*.js`。
  - `run_skill_checks.py` 也用 `--files` 執行 `check_change_tree.py`。
  - README 的清單裡 `check_parity.py` 與 `depends_on.py check` 的那幾條改成一行「執行 `run_skill_checks.py <skill>`」，`/check-skill` 與端對端測試留著。
  - 表 1 的 imp-app 那一列不做，留給 imp-app 的 task。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - 寫 `run_tests.py` 與 rule doc 的 5 支 test script：`test_check_change_tree.py`、`test_check_tasks.py`、`test_check_chores.py`、`test_new_task.py`、`test_hooks.py`，從 `checkpoints/158.5-harness/` 改寫，放在被測的 script 旁邊。
  檢查：`run_tests.py` 全部通過；故意改壞一條規則的訊息，對的 test 會失敗。
  見日誌與表 3。
- ✅ Step 3 - 寫純程式的 4 個 test：ask-note 的 `search_notes.py`、check-md-deps 的 scanner、clean-checkpoints 的 list 與 recycle、imp-home 的 `setup_target.py`；README 的那一條改成跑 test。
  檢查同 Step 2。
  見日誌與表 4。
- ✅ Step 4 - 寫 `run_skill_checks.py` 與 rule doc `run_skill_checks.md` 和 twin：從 `-tw.md` 推出 `check_parity.py` 的對，跑 `depends_on.py check`，照 README 的 checks 區塊跑其他的指令，再用 `--files` 跑 `check_change_tree.py`。
  檢查：對 19 個 skill 各跑一次，結果與手動跑的一樣。
  見日誌與表 5。
- ✅ Step 5 - hook 的規則 12：`hooks.md` 與 twin 加一條，`hooks.py` 在 staged 有 skill 的檔時，對那些 skill 執行 `run_skill_checks.py`；先與 [[Task 158.8]] 說好 twin 由誰報，並避開 [[Task 158.10]] 同時改 `hooks.py`。
  檢查：在裝了 hook 的 clone 跑對錯例子。
  見日誌與表 6。
- ✅ Step 6 - 改 README：19 份 README 與 twin 的清單，標準的幾條改成一行，額外的指令寫進 checks 區塊；`README-tmp.md` 與 twin 跟著改；另一個 session 改完 imp-app、gen-rsdc-app 與 gen-rsdc-skill 之後再改它們。
  檢查：`check_parity.py`、`check_change_tree.py`、`run_skill_checks.py` 對每個 skill PASS。
  見日誌與表 7。
- ✅ Step 7 - 核對 CHANGES.md 的 entry：Step 5 與 Step 6 已寫了 `run_skill_checks.py`、`run_tests.py`、規則 12 與 README 的清單；照「5. 驗證」驗證並結案。
  見結論。

## 5. 驗證

- 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
- repo 現有的檔都通過新的檢查，或列出要修的檔。

## 6. 知識

### 適合寫成新 topic

- ⬜ test script 放在被測的 script 旁邊，照 rule doc 的對錯例子寫；寫完故意改壞 script 的一則訊息，確認對的例子會失敗，才知道 test 真的在檢查。
- ⬜ hook 用 `--index` 檢查 commit 裡的檔：把 index 複製到暫存目錄再跑檢查，別的 session 沒 stage 的改動就不會擋下你的 commit。

### 適合併進現有 topic

—

### 不算知識

- 規則、參數與訊息的寫法：都寫在 rule doc 裡。

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 的 Step 5 開出這個 sub task；背景的表 1 列出 27 條規則與 Step 3 的評估。
- 收到 [[Task 158.1]] 的 check_change_tree.py
  - 它讀 README 與解析路徑的程式可以重用；表 1 加 `test_check_change_tree.py` 一列，gen-imp-app 那一列已封存。
  - 加一題：`run_skill_checks.py` 要不要也跑 `check_change_tree.py`。
- 收到 [[Task 158.4]] 的 harness
  - 「收集的資料」記下 4 支 script 的暫時 harness 怎麼建 fixture、測了幾個例子。
- 表 1 補上 rule doc 的例子，保存 harness
  - 5 個 harness 複製到 `checkpoints/158.5-harness/`；表 1 加 4 列 rule doc 的例子。
  - Related 加 [[Task 158.4]] 與 [[Task 158.10]]；問題加 hook 怎麼接與 test script 放在哪裡兩題。
- Step 1：收集資料與問問題
  - 19 份 README 的檢查清單共 81 條，分類在表 2；表 1 的行號有 8 處移了；repo 已有 3 支 test script。
  - 分兩輪問了 7 題，使用者都選了建議的做法；`4. 要做的` 寫了 Step 2 到 Step 7。
- Step 2：run_tests.py 與 5 支 test script
  - 動手前問了 7 題：test 寫成純 script；`test_hooks.py` 自己做 clone；`run_tests.py` 也有 rule doc；6 份 rule doc 各加一句要跑哪支 test。
  - 4 支從 harness 改寫，`test_check_change_tree.py` 照 rule doc 重寫；`test_hooks.py` 從 clone 自己找 fixture，在 Forge 印 `[SKIP]`。
  - `run_tests.md` 與 twin 有 4 條規則；twin 用 chinese skill 的 run 261127.18 到 261127.24。
  - 檢查：`run_tests.py` 全部 PASS，約 42 秒；6 支 script 各改壞一則訊息，對的 test 都失敗。

#### 當天成果

- 狀態：進行中——Step 2 完成：`run_tests.py` 與它的 rule doc、5 支 test script 寫好，7 支 test 共 122 個例子都通過；下一步是 Step 3。
- `run_tests.py`、`run_tests.md` 與 twin，加上表 3 的 5 支 test script；6 份 rule doc 與 twin 各加一句。

**表 3：Step 2 的 test**

| test | 在哪裡 | 例子 | 改壞的訊息 | 失敗的例子 |
| --- | --- | --- | --- | --- |
| `test_check_change_tree.py` | `scripts/` | 16 | rule 5 的 `add` 改成 `write` | rule 5 incorrect: no cause |
| `test_check_tasks.py` | `scripts/` | 43 | rule 23 的 `or more` 改成 `or larger` | rule 23 incorrect |
| `test_check_chores.py` | `scripts/` | 24 | rule 8 的 `no When line` 改成 `no When row` | rule 8 incorrect |
| `test_new_task.py` | `scripts/` | 7 | rule 1 的 `with no` 改成 `without` | rule 1 incorrect |
| `test_hooks.py` | `hooks/` | 32 | hooks rule 2 的 `permitted` 改成 `allowed`；commit_own rule 1 的 `try again` 改成 `do it again` | hooks 2 incorrect；commit_own 1 incorrect |
| `test_code_hashes.py`（已有） | `imp-app/scripts/` | — | — | — |
| `test_reformat.py`（已有） | `reformat-md/scripts/` | — | — | — |

### 2026-11-28

#### 當天摘要

- Step 3：4 個 skill 的 test script
  - ask-note、check-md-deps、clean-checkpoints 與 imp-home 各一支 test，README 那一條改成跑 test；`setup_target.py` 照使用者的選擇移進 `scripts/`。
  - check-md-deps 的 README 寫的 `FULL` 與 `diff_md.py` 的行為不同，test 照 script 寫；check-md-deps 的改壞第一次沒抓到，補了例子。
- Step 4：run_skill_checks.py
  - 6 條規則、checks 區塊的格式、`--files` 預設用 `git status`；`run_tests.py` 補上 `test_*.js`，兩支 script 都有 test。
  - 對 19 個 skill 的結果與手動跑的一樣。
- Step 5：hook 的規則 12
  - `run_skill_checks.py` 加 `--index` 與 `--skip`；規則 12 跳過規則 3 與 6，只檢查 commit 裡的檔。
  - skill 目錄裡的 twin 由規則 12 報，記進 [[Task 158.8]]；CHANGES.md 這次就加了 entry。
- Step 6：README 的檢查清單
  - 19 份 README、twin 與 template 的清單縮成一行，asd-ste 與 compile-skill 有 checks 區塊，31 份重記 `README-tmp.md`。
- Step 7：核對與結案
  - 動手前分兩輪問了 7 題：imp-home 拒絕 gen 交給 [[Task 158.3]]；端對端測試與 imp-app 那一列只寫在結論；舊 harness 留給 clean-checkpoints；「6. 知識」兩項適合寫成新 topic；compile-skill 的 README 加回「讓 compile SOP 跟著改」，twin 用 chinese skill 的 run 261128.23。
  - CHANGES.md 那一筆的重記指令改成用 header quote 裡的連結路徑，因為 Forge 的路徑不同。
  - 照「5. 驗證」再跑一次：14 支 test、19 個 skill 的 working tree 與 index 都 PASS。
- 結案之後：規則 12 遇到沒有值的 skill group 就崩潰
  - LineForge 照 `config-forge-tmp.yaml` 寫的 `external:` 沒有值，`inside(root, None)` 讓 hook 以 `TypeError` 結束，每個 commit 都被擋下。
  - 規則 12 跳過沒有值的 skill group；`hooks.md` 與 twin 的例外多一項；`test_hooks.py` 多一個 case，拿掉修正時這個 case FAIL，40 個 case 都 PASS；CHANGES.md 加一筆。

#### 當天成果

- 狀態：完成——`run_skill_checks.py` 一次跑完 README 中程式能做的檢查，hook 的規則 12 在 commit 時對改到的 skill 執行它；rule doc 與 4 個 skill 的手動測試改成 14 支 test script，`run_tests.py` 一次跑完；19 份 README 與 template 的清單縮成一行；端對端測試仍是手動，見結論。
- 結案之後修了規則 12：沒有值的 skill group 不再讓 hook 崩潰。
- 新的 test script 4 支、`run_skill_checks.py` 與它的 rule doc、twin 與 test、`test_run_tests.py`、hook 的規則 12；commit `1155a749`、`9831dcef`、`b20bae64`、`b58dc21a` 與這次的結案。
- twin 用 chinese skill 的 run 261128.1 到 261128.3、261128.5 到 261128.8、261128.10 到 261128.23。

**表 4：Step 3 的 test**

| test | 在哪裡 | 例子 | 改壞的地方 | 失敗的例子 |
| --- | --- | --- | --- | --- |
| `test_search_notes.py` | `ask-note/scripts/` | 12 | 排序的 `reverse=True` 改成 `False` | 新的 note 排前面 |
| `test_scan_md_deps.py` | `check-md-deps/scripts/` | 11 | header quote 的 `malformed` 改成 `bad` | record 不是日期與 fingerprint |
| `test_clean_checkpoints.py` | `clean-checkpoints/scripts/` | 14 | `keep` 的判斷拿掉 | imp-app/old 是 keep；clean 的數量 |
| `test_setup_target.py` | `imp-home/scripts/` | 11 | 有 lifecycle record 時不拒絕 | 第二次 setup；update 之後的 setup |

**表 5：Step 4 的 script 與 test**

| 檔 | 在哪裡 | 例子 | 改壞的訊息 | 失敗的例子 |
| --- | --- | --- | --- | --- |
| `run_skill_checks.py` 與 `test_run_skill_checks.py` | `scripts/` | 16 | rule 2 的修法、rule 6 的修法 | rule 2 incorrect；rule 6 incorrect |
| `run_tests.py` 與 `test_run_tests.py` | `scripts/` | 10 | rule 1 的 node 修法、rule 3 的修法 | rule 1 node；rule 3 incorrect |

**表 6：Step 5 的例子**

| test | 例子 | 改壞的地方 | 失敗的例子 |
| --- | --- | --- | --- |
| `test_hooks.py` | 35，新加 3 個：SKILL.md 與 twin 一起改、只改 SKILL.md、沒 stage 的 twin 壞了 | 拿掉 `--index`；訊息不標 `run_skill_checks.md` | 沒 stage 的 twin；只改 SKILL.md |
| `test_run_skill_checks.py` | 20，新加 4 個：`--skip 3,6`、`--skip 7`、`--index` 不看沒 stage 的改動、`--index` 看 staged 的改動 | — | — |

**表 7：Step 6 改的清單**

| 改法 | skill |
| --- | --- |
| `check_parity.py` 與 `depends_on.py check` 縮成一行 | 有 twin 的 12 個：asd-ste、c4、check-md-deps、check-rsdc、check-skill、chinese、compile-skill、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home |
| `depends_on.py check` 縮成一行 | 沒有 twin 的 7 個：ask-note、check-wiki-doc、clean-checkpoints、reformat-md、write-note、write-note-new-files、write-topic |
| 跑 test 的那一條併進那一行 | ask-note、check-md-deps、clean-checkpoints、imp-app、imp-home、reformat-md |
| checks 區塊 | asd-ste：`check_ste.py --ste` 對 DFD.md、`check_rsdc.py` 對 ReviewPage-RSDC；compile-skill：`check_rsdc.py` 對 SkillCompiler-RSDC，單獨與加 `--tw` |

# Test Run Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：hook、rule doc、rule script、test script、working tree。

這些規則說明 `run_tests.py` 怎麼執行各 skill group 的 test script。
`run_tests.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_run_tests.py`：它照本檔的例子檢查 script。

test script 照它的 rule doc 的對錯例子，或照它自己的例子，檢查一支 script。
test script 與它檢查的 script 在同一個目錄，檔名是 `test_` 加上那支 script 的檔名。
例如 `test_check_tasks.py` 照 `check_tasks.md` 檢查 `check_tasks.py`。
改了有 test script 的 script，或改了它的 rule doc 之後，執行 `run_tests.py`。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 對每支 test script 給一行：`[PASS]` 加上路徑與時間，或一則訊息。
`[FAIL]` 之後，它給出 test script 最後的幾行。
最後一行是 verdict。
WARN 不改 exit status，FAIL 讓它成為 1。

## 1. The Script Finds Each Test Script

- **規則**：script 執行 `config.yaml` 的 `skillGroups` 每個 skill group 裡的每個 `test_*.py` 檔與每個 `test_*.js` 檔。
  它用自己的 Python 執行 `test_*.py` 檔，用 `node` 執行 `test_*.js` 檔。
  你給一個路徑時，script 只執行那支 test script，或只執行那個目錄裡的 test script。
- **原因**：skill group 裡有新的 test script 時，script 會執行它，你不用改清單。
- **例外**：
  - 不在這個 workspace 裡的 skill group，例如 Forge 的 `common`，不在這次執行裡。
    由那個 skill group 的 workspace 執行它的 test script。
  - script 不執行 `experiment/` 裡的測試，因為 `experiment/` 不是 skill group。
- **結果**：script 找不到 test script，或你給的路徑不是檔也不是目錄時，FAIL。
  `test_*.js` 檔要用的 `node` 不在 PATH 上時，也是 FAIL。
- **對**：`python run_tests.py skill-groups/common/scripts/test_check_tasks.py`。
- **錯**：`python run_tests.py skill-groups/common/scripts/test_check_task.py`，檔名不對。
- **訊息**：
  - `[FAIL] rule 1: skill-groups/common/scripts/test_check_task.py - there is no such file: give the path of a test script`。
  - `[FAIL] rule 1: skill-groups/common/skills/imp-home/scripts/test_hub.js - node is not on the PATH: install Node, or run the test on a computer that has it`。

## 2. Each Test Script Ends with Exit Status 0

- **規則**：每支 test script 的 exit status 是 0。
- **原因**：例子給出不對的結果時，每支 test script 都給 exit status 1。
  script 不可以讀每支 test script 的文字，因為每支 test script 給的文字格式都不一樣。
- **例外**：不適用於這個 workspace 的 test script 給出 `[SKIP]` 與 exit status 0。
  例如 `test_hooks.py` 在 Forge 裡這樣做。
- **結果**：FAIL。
- **對**：`test_check_tasks.py` 給出 `43 of 43 cases passed` 與 exit status 0。
- **錯**：你改了 `check_tasks.py` 的一則訊息，沒有改 `check_tasks.md`。
  `test_check_tasks.py` 給出 `[FAIL] rule 23 incorrect` 與 exit status 1。
- **訊息**：`[FAIL] rule 2: skill-groups/common/scripts/test_check_tasks.py - exit 1 in 5.4 s: run it alone, and read its [FAIL] lines`。

## 3. Each Test Script Ends in the Time Limit

- **規則**：每支 test script 在 `--timeout` 給的時間內結束。
  預設是 600 秒。
- **原因**：不結束的 test script 會卡住這次執行，而 commit 會等這次執行。
  hook 的規則 12 經 `run_skill_checks.py` 的規則 4 執行它。
- **例外**：無。
- **結果**：FAIL。
  script 停下那支 test script，接著執行下一支。
- **對**：`test_hooks.py` 做一個 workspace 的 clone，約 30 秒結束。
- **錯**：test script 的一個例子在等一個不會來的輸入。
- **訊息**：`[FAIL] rule 3: skill-groups/common/hooks/test_hooks.py - it did not end in 600 s: find the case that stops, or give a larger --timeout`。

## 4. A Test Script Does Not Change the Working Tree

- **規則**：test script 只寫進它自己做出的暫存目錄。
  script 比對每支 test script 執行前後 `git status` 給的路徑。
  第二份清單才有的路徑，是 test script 的改動。
- **原因**：working tree 裡有使用者與別的 session 的工作。
  test script 改了一個檔，那個改動可能進到 commit 裡。
- **例外**：test script 執行時，別的 session 可能改了一個檔。
  所以結果是 WARN，你要找出是誰改了那個檔。
- **結果**：WARN。
- **對**：`test_new_task.py` 在暫存目錄做它的 git repository，結束時刪掉那個目錄。
- **錯**：test script 在 working tree 做出 `tasks/Task 6.md`。
- **訊息**：`[WARN] rule 4: skill-groups/common/scripts/test_new_task.py - tasks/Task 6.md changed while the test ran: make the test write only in a temporary directory, or, if a different session changed it, do not change the test`。

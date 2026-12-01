# Git Hook Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：AI assistant、branch、category、change tree、dependency、hook、index、line ending、line endings、rule doc、rule script、snapshot、staged、tree、chinese、parity check。

這些規則說明本目錄的 git hook 在 git 做 commit 之前做哪些檢查。
`commit-msg` hook 與 `pre-commit` hook 是這些規則的 rule script，本檔是它們的 rule doc。
只在改規則或改 hook 時，才讀本檔。
改了規則或 hook 之後，執行 `test_hooks.py`。
它照本檔與 `commit_own.md` 的例子，檢查 hook 與 `commit_own.py`。

`gen_config.py` 把 git 的 `core.hooksPath` 設成本目錄。
所以每個 agency 的每個 clone 都用這些 hook，改了一個 hook，每個 agency 都跟著改。

`pre-commit` hook 在 git 拿到 commit message 之前執行。
`commit-msg` hook 在 commit message 寫好之後執行，所以只有它讀得到 message。
`publish_snapshot.py` 用的 `git commit-tree`，以及 `git rebase` 重新放上 branch 的 commit，git 都不執行 hook。

每條規則寫出編號、規則、原因、例外、結果與例子。
hook 找到問題時，寫出規則的編號、那一行，以及怎麼改。
結果是 WARN 或 FAIL。
WARN 不擋 commit，FAIL 擋下 commit。
`git commit --no-verify` 不執行 hook。
只在使用者叫你用時才用它。

## The commit-msg Hook

### 1. The Subject Starts with the Name of a Task, a Chore or a Spike

- **規則**：commit message 的第一行以下面其中一種開頭：
  - task 用 `task N: `，sub task 用 `task N.M: `。
    `tasksDir` 的 `Task N.md` 或 `Task N.M.md` 在 index 裡。
  - chore 的一次執行用 `chore <name>: `。
    `chores/<name>.md` 在 index 裡。
  - spike 用 `spike {yymmdd}.{N}: `。
    `spikesDir` 裡它那一天的檔在 index 中，而且有標題 `## {yymmdd}.{N} - `。
    這個 commit 只含 `spikesDir` 的檔。
  - 一個 commit 屬於多個 task 時，只寫主要的那個。
- **原因**：task 的名稱寫出 commit 的原因。
  這樣人就能找到每個 commit 的 task 檔。
- **例外**：
  - Forge 會做別的 agency 的 chore，例如 SkillsGestalt 的 follow-gestalt chore。
    它的 `chores/` 沒有這些 chore 的檔。
    這種 chore 由 `config.yaml` 的 `agencies` 給出每個 agency 的根目錄，並且要符合下面三個條件：
    - 有一個、而且只有一個 agency 有 `chores/<name>.md`。
    - 那個檔沒有 `**Private**：` 這一行。
    - index 裡的 chore 摘要表有一列以文字寫出 `<name>`。
  - `config.yaml` 的 `tasksDir` 給出 task 的目錄。
    `tasksDir` 在 repository 裡時，task 檔在 index 裡。
    `tasksDir` 不在 repository 裡時，例如在 Forge 的 vault 裡，task 檔不在 git 裡。
    這時 hook 只檢查 `<tasksDir>/Task N.md` 這個檔存在。
  - `mods/` 的工作，以及其他不在 task 裡的工作，也要開 task。
- **結果**：FAIL。
- **對**：`task 158.6: Step 2, the rule doc of the hooks`、`spike 261129.1: diff_md 的增量模式`，以及在 `agencies` 有 SkillsGestalt 的 Forge 裡的 `chore follow-gestalt: the entries of 2026-11-28`。
  還有在 `tasksDir` 位於 vault 的 Forge 裡、vault 有 `Task 35.md` 時的 `task 35: suts.yaml after the lab IP change`。
- **錯**：`mods: task-band shows the full title`、`task 165, task 163: back in table 2`，以及 `chore no-such-chore: a test`。
  還有在 `tasksDir` 位於 vault 的 Forge 裡、vault 沒有 `Task 99999.md` 時的 `task 99999: x`。
- **訊息**：
  - `[FAIL] rule 1: commit message L1 - the subject does not start with "task N: ", "task N.M: ", "chore <name>: " or "spike yymmdd.N: ": start it with the primary task`。
  - `[FAIL] rule 1: commit message L1 - tasks/Task 99999.md is not in the index: give a task or a chore that has a file`。
  - `[FAIL] rule 1: commit message L1 - C:/Vault/tasks/Task 99999.md does not exist: give a task or a chore that has a file`。
  - `[FAIL] rule 1: commit message L1 - spikes/261129.md in the index has no heading "## 261129.2 - ": give the number of the spike that the commit records`。
  - `[FAIL] rule 1: commit message L1 - a spike commit has only the files of spikes/, and this one also has tasks/Task 5.md: commit a change of the repository with "task N: "`。
  - `[FAIL] rule 1: commit message L1 - chores/no-such-chore.md is not in the index, and no agency of config.yaml has it: give a task or a chore that has a file`。
  - `[FAIL] rule 1: commit message L1 - chores/zz-agency.md is a chore of the agency Other, and dashboard/chore-summary.md has no row zz-agency: add its row, as chore-rules.md tells`。
  - `[FAIL] rule 1: commit message L1 - chores/zz-agency.md of the agency Other is private: only Other does it`。

### 2. The Commit Message Has No Co-Authored-By Line

- **規則**：commit message 沒有一行以 `Co-Authored-By:` 開頭。
  hook 不分 `A` 與 `a`。
- **原因**：本 agency 的 commit 不在 commit message 裡寫 AI assistant 的名字。
- **例外**：無。
- **結果**：FAIL。
- **對**：只有 subject 與底下文字的 commit message。
- **錯**：有 `Co-Authored-By: Claude <noreply@anthropic.com>` 這一行的 commit message。
- **訊息**：`[FAIL] rule 2: commit message L5 - "Co-Authored-By:" is not permitted: remove the line`。

### 3. A Change to common Has an Entry in CHANGES.md, or a No Forge Change Line

- **規則**：commit 改了 `skill-groups/common/` 裡的檔時，也要改 `skill-groups/common/CHANGES.md`。
  改動不會讓 Forge 有工作時，在 commit message 寫這一行：`No Forge change: <cause>`。
- **原因**：每個 Forge 都用 `common` skill group。
  改了它，可能讓 Forge 有工作，或讓 Forge 的檢查出現 `FAIL`。
  `CHANGES.md` 把這種改動告訴每個 Forge。
- **例外**：無。
- **結果**：WARN，因為只有人判斷得出改動會不會讓 Forge 有工作。
- **對**：commit 改了 `skill-groups/common/rules/task-rules.md`，並有 `No Forge change: the change corrects one word` 這一行。
- **錯**：commit 改了 `skill-groups/common/rules/task-rules.md`，沒改 `CHANGES.md`，也沒有 `No Forge change:` 那一行。
- **訊息**：`[WARN] rule 3: skill-groups/common/ changed, CHANGES.md did not: add an entry, or add "No Forge change: <cause>" to the commit message`。

### 4. The Change Trees of the Skills Hold

- **規則**：hook 帶著 commit message 執行 `check_change_tree.py`。
- **原因**：skill 的一個檔改了，它 change tree 上的檔也要跟著改。
- **例外**：`check_change_tree.py` 的 rule doc 寫出它的例外。
  依它的規則 6，script 從 index 讀檔，只檢查 commit 改到的 skill 的 change tree。
- **結果**：`check_change_tree.py` 給的結果。
- **訊息**：`check_change_tree.py` 給的訊息。

### 13. A Changed Twin Has a Run of the chinese Skill

- **規則**：每一份暫存的 `-tw.md` 檔，都有一次完成的 chinese skill 的 run 指名它的 source file。
  這次 run 不在 twin 的最後一次 commit 之前。
  source file 是 twin 的路徑拿掉 `-tw`，這次 run 的 run record 給出 prompt。
- **原因**：chinese skill 只翻譯改過的文字，它的 parity check 檢查每一份 twin。
  不經這個 skill、由人或 script 改的 twin，沒有經過這道檢查。
- **例外**：commit message 裡的一行 `No chinese run: <path of the twin> - <cause>` 讓那份 twin 通過。
  一次性的 script 改了許多 twin，而 `check_parity.py` 檢查過每一份時，用這一行。
  這條規則不檢查 commit 刪掉的 twin。
  只改了檔頭引用區的行的 twin，它也不檢查：那些行由 `depends_on.py record` 寫出。
  run record 在 git 忽略的 `database/skill-runs/chinese/`：這條規則讀這台電腦上的 run record。
  在 `config.yaml` 的 `archiveDirs` 的目錄裡的 twin，這條規則不檢查，如規則 14 與 15 所說。
- **結果**：FAIL。
- **對**：`SKILL-tw.md` 改了，而 chinese 的 run `261128.4` 的 prompt 指名 `SKILL.md`。
- **對**：`.github/dedi-arc/skills/old/SKILL-tw.md` 改了而沒有 chinese 的 run，而 `archiveDirs` 給出 `.github/dedi-arc`。
- **錯**：`SKILL-tw.md` 改了，而它最後一次 commit 之後，沒有任何一次 chinese 的 run 指名 `SKILL.md`。
- **訊息**：`[FAIL] rule 13: skills/demo/SKILL-tw.md - no completed run of the chinese skill after its last commit names skills/demo/SKILL.md: run /chinese skills/demo/SKILL.md, or add "No chinese run: skills/demo/SKILL-tw.md - <cause>" to the commit message`。

### 15. A Changed File Outside the Skills Changes with Its Twin

- **規則**：這條規則檢查不在 skill 目錄裡的 Markdown 檔。
  - 暫存的檔 `X.md` 在 index 裡有 twin `X-tw.md` 時，它的 twin 也暫存了。
  - 對暫存的 twin，`check_parity.py --keep` 檢查 twin 與它的英文檔，結束碼是 0。
- **原因**：規則 12 只檢查 skill 目錄裡的 twin。
  `rules/`、`references/`、`templates/`、`scripts/` 與 `experiment/` 裡的 twin，commit 時沒有任何檢查。
- **例外**：
  - commit message 裡的一行 `No twin change: <path of the twin> - <cause>` 讓那份英文檔通過。
    小的改動用這一行，例如檔尾多一個換行。
  - 只改了檔頭引用區的行的 twin，這條規則不檢查。
  - 在 `config.yaml` 的 `archiveDirs` 的目錄裡的檔，這條規則不檢查。
    Forge 在那裡給出它封存的 skill 的目錄，例如 `.github/dedi-arc`。
    那裡的 skill 不會執行，它們的檔也不會再照新的規則改。
    `archiveDirs` 的路徑從 workspace 的根目錄算起。
- **結果**：英文檔沒有連同 twin 一起改時給 WARN，因為小的改動可能不必改 twin。
  `check_parity.py` 的結束碼是 1 時，twin 給 FAIL。
- **對**：`rules/task-rules.md` 與 `rules/task-rules-tw.md` 在同一個 commit 裡改，`check_parity.py` 的結束碼是 0。
- **對**：`.github/dedi-arc/skills/old/README-tw.md` 改了，`check_parity.py` 的結束碼是 1，而 `archiveDirs` 給出 `.github/dedi-arc`。
- **錯**：`rules/task-rules.md` 改了，`rules/task-rules-tw.md` 沒改。
- **錯**：`.github/dedi-arc/skills/old/README-tw.md` 改了，`check_parity.py` 的結束碼是 1，而 `archiveDirs` 沒有給出 `.github/dedi-arc`。
- **訊息**：`[WARN] rule 15: skill-groups/common/rules/task-rules.md changed, and skill-groups/common/rules/task-rules-tw.md did not: put the change into the twin through the chinese skill, or add "No twin change: skill-groups/common/rules/task-rules-tw.md - <cause>" to the commit message`。

## The pre-commit Hook

### 5. The Commit Is on the Work Branch

- **規則**：commit 的 branch 是 workspace 根目錄 `config.yaml` 的 `workBranch`。
  它不是 `main`。
- **原因**：agency 的每個 clone 有自己的 work branch。
  本地的 `main` 只有要送到 GitHub 的 snapshot，由 `publish_snapshot.py` 做出來。
- **例外**：無。
- **結果**：FAIL。
- **對**：`workBranch` 是 `m1` 時，在 `m1` 上 commit。
- **錯**：在 `main`，或在不是 `workBranch` 的 branch 上 commit。
- **訊息**：`[FAIL] rule 5: the branch is main, not m1: do "git switch m1", then commit again`。

### 6. AGENTS.md Is Not Stale

- **規則**：commit 改了 `config.shared.yaml`、`AGENTS.shared.md` 或 `AGENTS-tmp.md` 時，`gen_config.py --check` 沒有差異。
- **原因**：`gen_config.py` 從這些檔做出 `AGENTS.md`。
  不執行它，`AGENTS.md` 就給每個 agent 錯的規則。
- **例外**：加入或刪除 skill 的 commit 不會改 `AGENTS.md`，因為 agent 用 `locate.py` 找 skill。
- **結果**：FAIL。
- **對**：改了 `AGENTS-tmp.md`，並帶有 `gen_config.py` 做出的新 `AGENTS.md` 的 commit。
- **錯**：改了 `AGENTS-tmp.md`，而 `AGENTS.md` 沒有這個改動的 commit。
- **訊息**：`[FAIL] rule 6: AGENTS.md is stale: do "python skill-groups/common/scripts/gen_config.py", then add AGENTS.md`。

### 7. A Staged File Has No Invisible Character

- **規則**：staged 的文字檔沒有 Unicode category Cf、Zl 或 Zp 的字元，也沒有不是 ASCII 的空白字元。
  在 script 裡要用這種字元時，寫 `\u` 加它的號碼，例如 `\ufeff`。
- **原因**：人看不見這些字元。
  它們會改變 script 或檢查的結果，而人找不到原因。
- **例外**：`U+3000 IDEOGRAPHIC SPACE` 是中文裡看得見的空白。
- **結果**：FAIL。
- **對**：Python script 裡的 `BOM = '\ufeff'`。
- **錯**：`BOM = '<U+FEFF>'`，引號之間是字元本身，不是 `\ufeff`。
- **訊息**：`[FAIL] rule 7: skill-groups/common/scripts/renumber_rsdc.py L54 col 8 - U+FEFF ZERO WIDTH NO-BREAK SPACE: write \ufeff, or remove it`。

### 8. The Header Quote of a Staged File Is Not Changed

- **規則**：每個有 header quote 的 staged Markdown 檔，`depends_on.py check` 對每個 dependency 都給 `UNCHANGED`。
- **原因**：header quote 的日期與 fingerprint 只由 `depends_on.py record` 寫。
  fingerprint 不對，可能是人手寫的，也可能是 dependency 在記錄之後改了。
  人手寫的 fingerprint 表示檢查通過了，但可能根本沒有做檢查。
- **例外**：無。
- **結果**：WARN，因為 hook 分不出是哪一種。
- **對**：staged 的檔，它的 dependency 在 `depends_on.py record` 記錄之後沒有改。
- **錯**：staged 的檔有人手寫的 fingerprint。
- **訊息**：`[WARN] rule 8: skill-groups/common/references/glossary.md - [[ste-custom]] is CHANGED: read the change, then do "depends_on.py record"`。

### 9. The Line Endings of a Staged File Do Not Change

- **規則**：HEAD 裡已有的 staged 檔，保留 HEAD 的 line ending：CRLF 還是 CRLF，LF 還是 LF。
- **原因**：把檔當文字讀進來再寫回去的 script，可能把 CRLF 改成 LF。
  這樣 git 會把檔的每一行都顯示成改過。
- **例外**：故意改 line ending 的 commit。
- **結果**：WARN。
- **對**：HEAD 是 CRLF 的檔，在 index 裡還是 CRLF。
- **錯**：HEAD 是 CRLF 的檔，在 index 裡變成 LF。
- **訊息**：`[WARN] rule 9: skill-groups/common/scripts/check_tasks.py - the line endings change from CRLF to LF: stage it again from the bytes of HEAD`。

### 10. The Task Files and Their Summary Agree

- **規則**：commit 改到 task 檔或 task 摘要時，hook 執行 `check_tasks.py --index`。
  路徑是 `config.yaml` 的 `tasksDir` 與 `taskSummary`，沒設就是 `tasks` 與 `dashboard/task-summary.md`。
- **原因**：`task-rules.md` 叫你每次改完都執行 `check_tasks.py`，但沒有檢查確認你做了。
  加了 `--index`，script 讀的是 commit 裡的 task 檔與摘要。
  所以別的 session 還沒 stage 的改動，不會擋下你的 commit。
- **例外**：`config.yaml` 的路徑在 repository 之外時，hook 不檢查這條規則。
  你沒改的檔有問題，也會擋下 commit，因為 task 必須一直一致。
- **結果**：`check_tasks.py` 給的結果。
- **對**：commit 加了一張表格，前面有 `**表 1：資料**` 這一行。
- **錯**：commit 加了一張表格，前面沒有粗體行。
- **訊息**：`check_tasks.py` 給的訊息，加上它的 rule doc 的名稱，例如 `[FAIL] check_tasks.md rule 28: …`，下面是 `Task 2: line 20 - no "**表 1：<name>**" line before the table`。

### 11. The Chore Files and Their Summary Agree

- **規則**：commit 改到 `chores/` 裡的檔或 chore 摘要時，hook 執行 `check_chores.py --index`。
  摘要的路徑是 `config.yaml` 的 `choreSummary`，沒設就是 `dashboard/chore-summary.md`。
- **原因**：與規則 10 相同，對象是 chore。
- **例外**：摘要的路徑在 repository 之外時，hook 不檢查這條規則。
  你沒改的檔有問題，也會擋下 commit。
- **結果**：`check_chores.py` 給的結果。
- **對**：commit 改了一個 chore 檔，摘要裡它那一列的標題相同。
- **錯**：commit 改了 chore 檔的標題，沒改摘要裡它那一列。
- **訊息**：`check_chores.py` 給的訊息，加上它的 rule doc 的名稱，例如 `[FAIL] check_chores.md rule 7: …`，下面是 `alpha: row "第一個 chore", heading "第 1 個 chore"`。

### 12. The Checks of Each Changed Skill Pass

- **規則**：commit 改到一個 skill 的檔時，hook 對那個 skill 執行 `run_skill_checks.py --index --skip 3,6`。
  那個 skill 在 `config.yaml` 的 `skillGroups` 的一個 skill group 裡，而且那個 skill group 在 repository 裡。
- **原因**：每個 skill 的 README.md 列出改動之後要做的檢查，但沒有檢查確認你做了。
  有 `--index` 時，script 檢查 commit 裡的檔。
  所以別的 session 沒 stage 的改動，不會擋下你的 commit。
  `run_skill_checks.md` 的規則 3 與規則 6 不在這條規則裡，因為規則 8 與規則 4 做同樣的檢查。
- **例外**：
  - 不在 repository 裡的 skill group，例如 Forge 的 `common`，不在這條規則裡。
  - 沒有值的 skill group，例如空的 `external`，不在這條規則裡。
  - 這條規則只檢查 skill 目錄裡的 twin。
    `rules/`、`references/` 與 `templates/` 裡的 twin 不在這條規則裡：規則 15 檢查它們。
- **結果**：`run_skill_checks.py` 給的結果。
  twin、test script、checks block 的指令或 `lint_skill.py` FAIL 時，擋下 commit。
- **對**：commit 在 `SKILL.md` 與 `SKILL-tw.md` 都加了一個 step。
- **錯**：commit 在 `SKILL.md` 加了一個 step，沒加進 `SKILL-tw.md`。
- **訊息**：`run_skill_checks.py` 給的訊息，加上它的 rule doc 的名稱，例如 `[FAIL] run_skill_checks.md rule 2: skill-groups/common/skills/imp-home/SKILL-tw.md - check_parity.py gives exit 1: correct the twin through the chinese skill`。

### 14. The Staged Markdown Files Follow md-style.md

- **規則**：commit 新增或修改 Markdown 檔時，hook 執行 `check_md_style.py --index`。
  script 檢查每一份 Markdown 檔暫存的版本，`md-style.md` 的「Checks of check_md_style.py」一節給出它的規則。
- **原因**：人或 agent 寫的檔可能一行有兩句，或有其他不合樣式的地方。
- **例外**：`skill-groups/external/` 與 `skill-groups/archived/` 裡的檔不在這條規則內。
  在 `config.yaml` 的 `archiveDirs` 的目錄裡的檔，也不在這條規則內。
  hook 以 `--skip` 把這些目錄一一交給 `check_md_style.py`。
- **結果**：`check_md_style.py` 給出的結果。
  FAIL 擋下 commit，WARN 不擋。
- **對**：一份每一行一句的 Markdown 檔的 commit。
- **對**：`.github/dedi-arc/skills/old/README.md` 一行有兩句的 commit，而 `archiveDirs` 給出 `.github/dedi-arc`。
- **錯**：一份有一行兩句的 Markdown 檔的 commit。
- **訊息**：`check_md_style.py` 給出的訊息，加上它的 rule doc 的名稱，例如 `[FAIL] md-style.md rule 1: a.md - reformat_md.py --mode clean changes the lines 3: ...`。

### 16. The Hook Operates the Test of a Changed Script of common

- **規則**：commit 改到 `common/scripts/` 或 `common/hooks/` 的檔時，hook 執行那個檔的 test，而且 test 給出 PASS。
  `scripts/` 裡的 `X.py`、`X.md` 或 `X-tw.md`，test 是 `scripts/test_X.py`；改到的是 test 時，hook 執行那個 test。
  `hooks/` 裡的檔，以及 `commit_own.py`、`commit_own.md` 與它的中文版，test 是 `hooks/test_hooks.py`。
- **原因**：rule doc 叫改規則或 script 的人執行它的 test，但沒有任何 hook、skill 或 chore 這樣做。
  規則 12 執行改到的 skill 的 test，這條規則執行不在 skill 裡的 script 的 test。
- **例外**：沒有 test 的檔，例如 `depends_on.py`。
  這條規則執行的 test，不會再執行這條規則。
  `test_hooks.py` 在同一個 HEAD、`hooks/` 與 `scripts/` 的檔都相同時已經給出 PASS，hook 就不再執行它。
  `test_hooks.py` 每次給出 PASS，都把它的 key 寫進 git 目錄裡的 `test_hooks.pass` 檔。
  key 是 HEAD，以及工作目錄裡 `hooks/` 與 `scripts/` 每個檔的內容。
- **結果**：test 給出 FAIL 時是 FAIL。
  test 檢查你改的檔，不是暫存的檔，`test_hooks.py` 約要執行 4 分鐘。
  所以在 commit 之前先執行 `test_hooks.py`：commit 時就不會再執行它。
- **對**：一個改到 `scripts/save_step.py` 的 commit，而 `test_save_step.py` 給出 PASS。
- **對**：`test_hooks.py` 以這個 `hooks.py` 給出 PASS 之後，一個改到 `hooks/hooks.py` 的 commit。
  hook 寫出 `[SKIP] rule 16: test_hooks.py passed on this HEAD with these hooks/ and scripts/`。
- **錯**：一個改到 `scripts/new_task.py` 的 commit，而 `test_new_task.py` 給出 FAIL。
- **訊息**：`[FAIL] rule 16: skill-groups/common/scripts/test_new_task.py fails: [FAIL] rule 1 correct - correct the script or its test, and commit again`。

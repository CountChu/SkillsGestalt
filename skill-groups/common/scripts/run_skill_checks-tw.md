# Skill Check Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：change tree、checks block、comment、header quote、hook、forward reference、gate、rule doc、rule script、staged、test script、twin、working tree。

這些規則說明 `run_skill_checks.py` 怎麼做一個 skill 中可以由程式做的檢查。
`run_skill_checks.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_run_skill_checks.py`：它照本檔的例子檢查 script。

每個 skill 的 README.md 列出改動之後要做的檢查。
其中有些檢查每個 skill 都一樣，有些是只屬於一個 skill 的指令。
給 script 一個 skill 的名稱，或它的目錄路徑：

```
python run_skill_checks.py imp-app check-md-deps
```

script 對每個 skill 依序做規則 2 到 7。
`--skip 3,6` 讓 script 不做規則 3 與規則 6。
有 `--index` 時，script 檢查 commit 裡的檔，不檢查 working tree。
它把 staged 的檔與 `config.yaml` 複製到一個新的暫存目錄，在那裡做檢查，然後刪掉那個目錄。
`hooks.md` 的規則 12 用 `--index --skip 3,6`。
不是給程式做的檢查，例如 `/check-skill`，留在 README.md。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 對每項檢查給一行：`[PASS]` 加上那項檢查，或一則訊息。
`[FAIL]` 之後，它給出那項檢查最後的幾行。
最後一行是 verdict。
WARN 不改 exit status，FAIL 讓它成為 1。

## 1. The Skill Is in a Skill Group

- **規則**：你給的每個名稱是一個 skill 的名稱，或一個 skill 的目錄路徑。
  那個 skill 在 `config.yaml` 的 `skillGroups` 的一個 skill group 裡。
  skill 的目錄有 `README.md`。
- **原因**：script 從 skill 的 `README.md` 找出它的檢查。
- **例外**：script 略過 `skillGroups` 裡沒有路徑的 skill group，例如空的 `external:`。
- **結果**：FAIL。
  script 接著做下一個 skill。
- **對**：`python run_skill_checks.py imp-app`。
- **錯**：`python run_skill_checks.py imp-hom`，名稱不對。
- **訊息**：`[FAIL] rule 1: imp-hom - no skill group of skillGroups has this skill: give the name of a skill, or the path of its directory`。

## 2. Each Twin Passes check_parity.py

- **規則**：skill 目錄裡的每個 `X-tw.md` 檔，旁邊都有 `X.md`，而且 `check_parity.py --en X.md --tw X-tw.md --keep` 給出 exit status 0。
  `--keep` 給出清單 `skill-groups/common/references/tw-keep-english.md`。
- **原因**：檔名就說明它是 twin。
  所以 README.md 不用列出 twin，script 也會找到每個 twin。
- **例外**：script 不檢查 `__pycache__` 或 `node_modules` 裡的檔。
- **結果**：FAIL。
  `check_parity.py` 給出 exit status 0 又有 `[WARN]` 行時，結果是 WARN，附上 warning 的個數與第一個 warning。
- **對**：`SKILL-tw.md` 的行、標題與程式碼和 `SKILL.md` 一樣。
- **錯**：你在 `SKILL.md` 加了一個 step，沒有加進 `SKILL-tw.md`。
- **訊息**：`[FAIL] rule 2: skill-groups/common/skills/imp-app/SKILL-tw.md - check_parity.py gives exit 1: correct the twin through the chinese skill`。

## 3. The Header Quote of the README Has No Change

- **規則**：對 skill 的 `README.md` 執行 `depends_on.py check --config config.yaml`，給出 exit status 0。
  這時這項檢查對 header quote 的每個檔都給出 UNCHANGED。
- **原因**：header quote 的一個檔改了，skill 就可能不對。
  有了 `--config`，header quote 可以寫出 `config.yaml` 的值，例如 Forge 的 skill 裡的 `{skillGroups.common}`。
  你要先讀過改動，再重新 record 那個檔。
- **例外**：無。
- **結果**：一個檔改了或沒有 record 時，WARN。
  header quote 有錯，`depends_on.py check` 給出 exit status 2 時，FAIL。
  `hooks.md` 的規則 8 也在 commit 時檢查 header quote。
- **對**：`depends_on.py check` 給出的每一行都以 `[UNCHANGED]` 開頭。
- **錯**：README.md record 了 `skill-writing.md` 之後，`skill-writing.md` 改了。
- **訊息**：`[WARN] rule 3: skill-groups/common/skills/imp-app/README.md - 1 dependency(ies) changed or have no record: read each change, and then record it with depends_on.py record`。

## 4. The Test Scripts of the Skill Pass

- **規則**：skill 的目錄有 `test_*.py` 檔或 `test_*.js` 檔時，對那個目錄執行 `run_tests.py`，給出 exit status 0。
- **原因**：test script 檢查 skill 的一支 script。
  `run_tests.md` 寫出 `run_tests.py` 的規則。
- **例外**：沒有 test script 的 skill，這條規則沒有那一行。
- **結果**：`run_tests.py` 給出 FAIL 時，FAIL。
  它給出 WARN 時，WARN。
- **對**：`test_setup_target.py` 給出 `11 of 11 cases passed`。
- **錯**：你改了 `setup_target.py` 的一則訊息，沒有改它的 test script。
- **訊息**：`[FAIL] rule 4: skill-groups/common/skills/imp-app - run_tests.py gives exit 1: run it alone, and read its [FAIL] lines`。

## 5. Each Command of the Checks Block Ends with Exit Status 0

- **規則**：skill 的 `README.md` 可以有一個 checks block：以 ` ```checks ` 這一行開頭的 code block。
  block 的每一行是一個指令，script 從 workspace 的根目錄執行它。
  指令裡的 `{python}` 是 script 的 Python，`{skill}` 是 skill 的目錄。
  以 `#` 開頭的一行是 comment。
  每個指令給出 exit status 0。
- **原因**：有些檢查只屬於一個 skill，例如對它的設計文件執行 `check_rsdc.py`。
  指令寫在 block 裡，script 就會執行它，你不用自己打。
- **例外**：沒有 checks block 的 skill，這條規則沒有那一行。
- **結果**：指令給出別的 exit status，或沒在 `--timeout` 給的時間內結束時，FAIL。
  README.md 有兩個 checks block，或一個 block 沒有最後一行 ` ``` ` 時，也是 FAIL。
- **對**：`{python} skill-groups/common/scripts/check_rsdc.py --rsdc {skill}/references/ReviewPage-RSDC.md` 給出 exit status 0。
- **錯**：指令給的檔案路徑不存在，給出 exit status 2。
- **訊息**：`[FAIL] rule 5: skill-groups/common/skills/asd-ste/README.md:290 - the command gives exit 2: {python} skill-groups/common/scripts/check_rsdc.py --rsdc {skill}/references/Review-RSDC.md`。

## 6. The Change Tree Has No Missing File

- **規則**：用改過的檔執行 `check_change_tree.py --files`，不給出 FAIL，也不給出 WARN。
  改過的檔是你用 `--files` 給的檔。
  沒有 `--files` 時，是 `git status` 在 skill 目錄裡給出的檔。
  有 `--index` 時，是 skill 目錄裡 staged 的檔。
- **原因**：你改了 change tree 上的一個檔，也要改跟它一起改的檔。
  這項檢查在改的當下就告訴你，不用等 commit 的 hook 擋下。
- **例外**：
  - skill 沒有改過的檔時，script 給出 `[INFO]`，不執行 `check_change_tree.py`。
  - `git status` 也會給出別的 session 的改動。
    所以別的 session 也在改同一個 skill 時，要給 `--files`。
- **結果**：`check_change_tree.py` 給出 WARN 時，WARN。
  它給出 FAIL 時，FAIL。
- **對**：你改了 `setup_target.py`，也改了 README.md 的 Dataflow 裡執行它的那一行。
- **錯**：你改了一個有 twin 的 skill 的 `SKILL.md`，沒有改 `SKILL-tw.md`。
- **訊息**：`[WARN] rule 6: skill-groups/common/skills/imp-app - check_change_tree.py gives a WARN for 1 changed file(s): change each file that it names, or tell why not in the commit message`。

## 7. The Lint Rules of check-skill Pass

- **規則**：check-skill skill 的 `lint_skill.py` 對這個 skill 不給出 FAIL。
  `lint_skill.md` 寫出 `lint_skill.py` 的規則。
- **原因**：`lint_skill.py` 檢查一個 skill 中程式能檢查的規則，例如 commit 卻沒有 gate 的 step。
  script 執行它時，改到 skill 的 commit 也會透過 `hooks.md` 的規則 12 執行它。
- **例外**：`lint_skill.py` 可能給出很多 WARN 行，例如每個 forward reference 一行。
  所以 script 只給一行 WARN 寫出它們的數目，你只執行 `lint_skill.py` 來讀它們。
- **結果**：`lint_skill.py` 的每個 FAIL 都是 FAIL。
  `lint_skill.py` 給出 WARN 時，WARN。
- **對**：`lint_skill.py imp-app` 對每條規則都給出 `[PASS]`。
- **錯**：skill 的一個 step 提到只有一個 agent 才有的 tool `AskUserQuestion`。
- **訊息**：
  - `[FAIL] rule 7: lint_skill.md rule 11: skill-groups/common/skills/imp-app/SKILL.md:80 - AskUserQuestion is a tool of one agent: write the action, for example "ask the user"`。
  - `[WARN] rule 7: skill-groups/common/skills/imp-app - lint_skill.py gives 2 WARN: run it alone, and read them`。

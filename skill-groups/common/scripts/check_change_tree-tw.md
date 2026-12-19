# Change Tree Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：change tree、hook、rule doc、rule script、tree。

這些規則說明 `check_change_tree.py` 怎麼拿各 skill 的 change tree 檢查一個 commit。
一個 skill 的 change tree 是它的 `README.md` 裡「When the Skill Is Changed」那一節的 fenced block。
`check_change_tree.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_check_change_tree.py`：它照本檔的例子檢查 script。

script 在 `commit-msg` hook 裡執行，因為規則 5 要讀 commit message。
在 `pre-commit` hook 裡，那時還沒有 commit message。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 找到問題時，寫出規則的編號、那一行，以及怎麼改那一行。
結果是 WARN 或 FAIL。
WARN 不擋 commit，FAIL 擋下 commit。

## 1. A Root and Each File of Its ⇄ Lines Change Together

- **規則**：commit 改了一個根的檔時，也要改這個根底下每一行 `⇄` 寫的檔。
- **原因**：`⇄` 那一行說明兩個檔一起改。
  只改其中一個，另一個檔就不對了。
- **例外**：
  - `─▶` 那一行，或沒有箭頭的 `└─` 那一行，不給要改的檔。
  - 是文字而不是路徑的根，例如「outputs already written」，不給要檢查的檔。
  - 在一行 `⇄` 底下的 `⇄` 那一行，以上面那一行為根。
  - commit message 裡的 `No change:` 那一行，照規則 5，取消它那個檔的 WARN。
- **結果**：WARN，因為有些改動不影響另一個檔，例如改正一個字。
- **對**：commit 改了 `c4/SKILL.md` 與 `c4/SKILL-tw.md`。
- **錯**：commit 改了 `c4/SKILL.md`，沒有改 `c4/SKILL-tw.md`。
- **訊息**：`[WARN] rule 1: c4/README.md L230 - c4/SKILL.md changed, c4/SKILL-tw.md did not: change it, or add "No change: c4/SKILL-tw.md - <cause>" to the commit message`。

## 2. Each ⇄ Line Can Be Read

- **規則**：一行 `⇄` 在第一個 `: ` 之前的部分，寫出一個或多個檔。
  - 以 `, ` 或 ` and ` 分開各個檔。
  - 沒有 `/` 的名稱，和這一行的第一個檔在同一個目錄。
  - `: ` 之後的文字，以及這一行底下的行，都是說明。
  - 路徑後面 `(` 與 `)` 之間的文字是說明，例如 `asd-ste/scripts/review_server.js (Node.js)`。
- **原因**：script 要找到每個檔，才能和 commit 的檔比對。
- **例外**：規則 6 寫出 script 檢查哪些 tree。
- **結果**：FAIL，因為 script 無法對那一行做規則 1。
- **對**：`├─⇄ c4/README.md and README-tw.md`，寫出 `c4/README.md` 與 `c4/README-tw.md`。
- **錯**：`├─⇄ the model file`，沒有寫出路徑。
- **訊息**：`[FAIL] rule 2: c4/README.md L244 - "the model file" is not a path: write the path, or make the line a note with no arrow`。

## 3. Each File of a ⇄ Line Is in the Repository

- **規則**：一行 `⇄` 寫的每個檔，都在 repository 裡。
  路徑的第一段說明從哪裡算起：
  - `common/`：`common` skill group 的根目錄。
  - skill 的名稱：那個 skill 的目錄。
  - 寫了「at the root of SkillsGestalt」的路徑：SkillsGestalt 的 workspace 的根目錄。
  - 指向目錄的路徑：那個目錄裡的每個檔。
- **原因**：一個檔搬走或改名時，tree 要跟著改。
  tree 沒有改，規則 1 就找不到那個檔。
- **例外**：script 只讀 `config.yaml` 的 `skillGroups` 寫出的 skill group。
  所以它不讀 `skill-groups/archived/` 的 skill。
  規則 6 寫出 script 檢查哪些 tree。
- **結果**：FAIL，因為 tree 不對。
- **對**：`├─⇄ common/scripts/check_rsdc.py`，而這個檔在 `skill-groups/common/scripts/`。
- **錯**：`├─⇄ common/skills/del-tags/SKILL.md`，而那個 skill 已經搬到 `skill-groups/archived/skills/`。
- **訊息**：`[FAIL] rule 3: add-tags/README.md L131 - common/skills/del-tags/SKILL.md is not in the repository: write its new path, or remove the line`。

## 4. The Script Reads the Change Tree of Each Skill

- **規則**：script 讀 `skillGroups` 的每個 skill group 裡，每個 skill 的 `README.md`。
  它讀 `# When the Skill Is Changed` 標題之後的第一個 fenced block。
  不以空白、`│`、`├` 或 `└` 開頭的行是根。
  根的路徑後面 `(` 與 `)` 之間的文字是 note，與 `⇄` 那一行一樣。
- **原因**：每個 skill 在它的 `README.md` 寫出哪些檔一起改。
- **例外**：沒有這個標題的 `README.md` 沒有 change tree。
  script 不檢查那個 skill，也不為它寫出 WARN 或 FAIL。
  script 略過 `skillGroups` 裡沒有路徑的 skill group，例如空的 `external:`。
- **結果**：無。
  script 寫出它讀了幾個 change tree。
- **對**：有 `# When the Skill Is Changed` 標題，底下有一個 fenced block 的 `README.md`。
  根 `asd-ste/references/ReviewPage-RSDC.md (the design of the review page)` 給出 `asd-ste/references/ReviewPage-RSDC.md`。
- **錯**：不在 fenced block 裡的 change tree。
  script 找不到它。

## 5. A No Change Line Tells That a File Does Not Change

- **規則**：規則 1 的檔沒有改時，在 commit message 為那個檔寫一行：`No change: <path> - <cause>`。
  - 路徑照 change tree 的寫法。
  - 一定要寫原因。
- **原因**：每次 commit 都出現同一個 WARN，過一陣子使用者就不看了。
  git 留著 commit message，所以 commit 之後，人還讀得到原因。
- **例外**：無。
- **結果**：那一行沒有原因，或它的路徑不是這個 commit 裡規則 1 的檔時，FAIL。
- **對**：`No change: c4/SKILL-tw.md - the change in SKILL.md is the correction of one letter in an English word`。
- **錯**：`No change: c4/SKILL-tw.md`，沒有原因。
- **訊息**：`[FAIL] rule 5: commit message L3 - "No change: c4/SKILL-tw.md" has no cause: add " - <cause>"`。

## 6. The Script Examines Only the Trees of the Commit

- **規則**：規則 2 與 3 只為 commit 改到的 skill 的 change tree 寫出 FAIL。
  - commit 改了一個 skill 的 `README.md`，或那個 skill 目錄裡的別的檔，就是改到那個 skill。
  - 一個 tree 寫出的檔被 commit 刪掉時，規則 3 也為那個 tree 寫出 FAIL。
  - 沒有 `--files` 時，script 從 index 讀 repository 的每個檔，或從 `--commit` 的 commit 讀。
    它不讀 working tree。
  - 有 `--files` 時，script 讀 working tree。
- **原因**：兩個或更多 session 可以同時改同一個 working tree。
  別的 session 沒有 stage 的檔不在這個 commit 裡，hook 不能因為它擋下 commit。
- **例外**：repository 外的檔，script 從磁碟讀，例如 Forge 的 `common` skill group。
- **結果**：FAIL，照規則 2 或規則 3。
- **對**：commit 改了 `c4/SKILL.md` 與 `c4/SKILL-tw.md`。
  working tree 裡，別的 session 寫了 `wip/README.md` 但沒有 stage，它的 tree 寫出 `wip/README-tw.md`，而這個檔不在 repository 裡。
  script 不寫出 FAIL。
- **錯**：commit 加入 `wip/README.md`，它的 tree 寫出 `wip/README-tw.md`，而這個檔只在 working tree 裡。
- **訊息**：`[FAIL] rule 3: wip/README.md L7 - wip/README-tw.md is not in the repository: write its new path, or remove the line`。

# Own Commit Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：blob、branch、byte、bytes、hook、index、line ending、line endings、rule doc、rule script、snapshot、snapshots、staged、working tree。

這些規則說明，別的 session 也在改同一個 working tree 時，怎麼只 commit 自己的改動。
`commit_own.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `hooks` 目錄裡的 `test_hooks.py`。
它照本檔的例子檢查 script。
`task-rules.md` 與 `chore-rules.md` 叫你用 `commit_own.py` commit。

別的 session 可能同時改同樣的檔。
你準備 commit 時，它們也可能 stage 自己的檔，或做一個 commit。
`commit_own.py` 為你的每個檔 stage 一個 blob，再用 `git commit` commit，所以 `hooks/hooks.md` 的 git hook 會檢查這個 commit。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 停下時，寫出規則的編號，以及接下來怎麼做。
每個結果都是 FAIL：script 不做 commit，index 也不留下你的 path。

## 1. The Index Is Empty Before the Commit

- **規則**：script stage 你的檔之前，index 沒有 staged 的檔。
- **原因**：別的 session 可能 stage 了它的檔。
  這樣 commit 就把它們和你的檔一起放進去。
- **例外**：無。
- **結果**：FAIL。
  等別的 session commit 完，再執行一次 script。
- **對**：index 是空的，script 只 stage 你的檔。
- **錯**：別的 session stage 了 `dashboard/skills.md`，你的 commit 把它放進去了。
- **訊息**：`[FAIL] rule 1: the index is not empty - a different session staged dashboard/skills.md: wait for its commit, then try again`。

## 2. The Commit Is on the Work Branch

- **規則**：commit 的 branch 是 workspace 根目錄 `config.yaml` 的 `workBranch`。
- **原因**：agency 的每個 clone 有自己的 work branch，本地的 `main` 只有 snapshot。
  `hooks/hooks.md` 的規則 5 也會擋下這種 commit，但這個 script 在 stage 任何檔之前就停下。
- **例外**：無。
- **結果**：FAIL。
- **對**：`workBranch` 是 `m1` 時，在 `m1` 上 commit。
- **錯**：在 `main` 上 commit。
- **訊息**：`[FAIL] rule 2: the branch is main, not m1: do "git switch m1"`。

## 3. Give Each of Your Files with --file or with --edits

- **規則**：每個檔用 `--file` 或 `--edits` 給：
  - working tree 裡的檔只有你的改動時，用 `--file PATH`。
    例如新的檔、只有你在改的檔，或你刪掉的檔。
  - 別的 session 也可能改這個檔時，用 `--edits FILE`。
    JSON 檔寫出你的改動，每一組是 HEAD 裡的一段文字，以及取代它的文字。
    script 拿 HEAD 的檔，只套上這些改動，做出 blob。
  - `dashboard/task-summary.md`、`dashboard/chore-summary.md` 與有 sub task 的 task 檔，一律用 `--edits`。
  - 在還沒有 commit 的 repository 裡，每個檔都是新的：每個檔都用 `--file` 給。
- **原因**：你 commit 之前，別的 session 可能在這種檔加了一列。
  用 `--file`，你的 commit 就會把那一列放進去。
  script 從檔的 bytes 做出每個 blob，所以 line ending 保持原樣。
- **例外**：無。
- **結果**：同一個 path 同時用 `--file` 與 `--edits` 時，FAIL。
  `--file` 的 path 不在 working tree，也不在 HEAD 時，也是 FAIL。
  在還沒有 commit 的 repository 裡用 `--edits` 時，也是 FAIL。
- **對**：`dashboard/task-summary.md` 用 `--edits`，只有你那個 task 的一列。
- **錯**：別的 session 改了 `dashboard/task-summary.md` 的一列，你卻用 `--file dashboard/task-summary.md`。
- **訊息**：`[FAIL] rule 3: dashboard/task-summary.md: give a path with --file or with --edits, not with the two`，或 `[FAIL] rule 3: a.txt: the repository has no commit yet, thus each path is new: give it with --file, not with --edits`。

## 4. Each Edit Is Found Once, and Is in the Working Tree

- **規則**：每一組的第一段文字，在 HEAD 的檔裡剛好出現一次。
  每一組的第二段文字，在 working tree 的檔裡。
- **原因**：第一段文字出現不只一次時，script 分不出要改哪一處。
  第二段文字不在 working tree 時，是你還沒做這個改動，或那一組的文字不對。
- **例外**：無。
- **結果**：FAIL。
  多給一些改動前後的文字，或先做改動。
- **對**：`["| [[Task 158.6]] | ... | ⬜ | — |", "| [[Task 158.6]] | ... | 🔄 | — |"]`，只出現一次。
- **錯**：`["⬜", "🔄"]`，出現很多次。
- **訊息**：`[FAIL] rule 4: dashboard/task-summary.md: edit 1: its first text is 12 times in the file at HEAD, not once: give more of the text around it`。

## 5. The Commit Comes Directly after the Check of HEAD

- **規則**：script stage blob 之前記下 HEAD。
  只有 HEAD 沒變、而且 index 只有你的 path 時才 commit。
  在還沒有 commit 的 repository 裡沒有 HEAD：script 只在仍然沒有 HEAD 時才 commit。
  HEAD 變了、index 有別的 path，或 `git commit` 沒有完成時，script 把你的 path 從 index 拿掉。
- **原因**：別的 session 可能在你的檢查與你的 commit 之間做了一個 commit。
  這樣你的 blob 就不是從你檢查過的 HEAD 開始。
  你在另一行下的指令，擋不住它後面的指令。
  別的 session 也可能在規則 1 的檢查之後 stage 一個檔，而 `git commit` 會 commit 整個 index。
- **例外**：無。
- **結果**：FAIL。
  再執行一次 script。
- **對**：script stage blob 並 commit，HEAD 沒變。
- **錯**：別的 session 在檢查之後做了一個 commit，你的 commit 把它的改動拿掉了。
- **訊息**：`[FAIL] rule 5: HEAD moved while the blobs were staged: try again`，或 `[FAIL] rule 5: a different session staged zz-other.txt while the blobs were staged: wait for its commit, then try again`。

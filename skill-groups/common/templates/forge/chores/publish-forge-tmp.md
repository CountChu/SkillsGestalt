# publish-forge - 發佈 {FORGE} 的快照

**Status**：使用中——每次發佈先跑 `check`，使用者看過變動、同意之後才 `publish`。
**Started**：{DATE}，{FORGE} 和 SkillsGestalt 一樣，遠端只放快照、work branch 不推；setup_forge.py 從 SkillsGestalt 的 template 建立本 chore（Task 166 @ SkillsGestalt）。
**When**：使用者要求發佈 {FORGE} 時
**Private**：只有 {FORGE} 做——它把本 repo 的 work branch 發佈到 {FORGE} 自己的 remote，分支與掃描的值寫在根目錄 `config.yaml` 的 `publish:`。

## 1. 目的

把本機 work branch 目前的內容發佈到 Forge 的遠端分支，而不推 work branch 的歷史，也不推不進 git 的檔與不能公開的資訊。
本 chore 的值都在 Forge 根目錄 `config.yaml` 的 `publish:` 與 `identity:`；下面以 `publish.<key>` 寫它們，例如 `publish.remoteBranch`。
命令裡的 `{publish.<key>}` 換成那個值，例如 `{publish.remote}` 換成 `origin`。
本機有兩種分支：

- work branch：平常工作的分支，`config.yaml` 的 `workBranch`，例如 `m1`。
  不推，要設 `branch.<work>.pushRemote no_push`，在它上面 `git push` 會失敗。
- 快照分支 `publish.branch`：只放發佈的快照，不在上面 commit；每次發佈加一個快照 commit，推到 `publish.remote` 的 `publish.remoteBranch`。

每次發佈之後，work branch 從新的快照重新開始：舊的歷史存成 tag `archive/<work>-<yymmdd>`，同一天再發佈就是 `-1`、`-2`，已有的 tag 不改指，不推。
程式不切換分支、也不動工作區，所以其他 session 可以照常在 work branch 上工作。

## 2. 何時要做

使用者說要發佈、或要更新遠端時。
不自己定期發佈：每次發佈都會換掉遠端的內容，要由使用者確認。
要看有沒有東西可以發佈，從根目錄執行 `python {skillGroups.common}/scripts/publish_snapshot.py check`：印出 `no change since the last release` 就不必發佈。

## 3. 怎麼做

### 準備

- 先做 pull-forge：本機的快照分支落後遠端時，push 會被拒絕，或蓋掉另一台電腦發佈的快照。
- 在 work branch 上，`git status` 沒有任何變動；要發佈的改動都已 commit。
- 根目錄要有關鍵字檔 `publish.keywords`（沒寫時是 `publish-keywords.local.txt`）：一行一個不能公開的組織、專案或產品名稱，不進 git；`publish.scans` 有 `keyword` 而沒有這個檔時，程式以 `2` 結束。
- 從根目錄跑 `python {skillGroups.common}/scripts/gen_config.py --check`，要 PASS。
- {FORGE} 只有自己才有的準備，寫在它的 `AGENTS.shared.md`；照它做，或直接寫進本 chore。

### 步驟

1. 從根目錄執行 `git fetch {publish.remote}`，再執行 `python {skillGroups.common}/scripts/publish_snapshot.py check`；不在 work branch 上就加 `--work <work>`。
   它印出 `work`、`source`、`tree`、`config` 與 `singleBranch: …; bundle: …`，掃描每個檔（`publish.scans`），檢查不該在 tree 裡的路徑（`publish.privatePaths`），再列出和上次發佈相比的變動與 commit；它不寫入任何東西。
   遠端分支還有不是快照的歷史時，要加 `--orphan`，見「第一次發佈」。
2. 有 `[FIND]` 就以 `1` 結束：在 work branch 上改掉那些內容並 commit，再回到第 1 步。
   是誤報的話，把網域加進 `publish.emailAllowed`，不要為了通過掃描而改內容。
3. 依 `check` 列出的 commit 寫這次改動的摘要，摘要用英文，一段或幾段，段落之間空一行，寫進 repo 外的一個 UTF-8 檔，例如 scratchpad。
   多行的摘要不要用 `--summary`：Windows 上 python 的 `.bat` shim 會在換行處切斷參數。
   把變動清單與摘要給使用者看，問要不要發佈；使用者同意之前不推。
4. 執行 `python {skillGroups.common}/scripts/publish_snapshot.py publish --work <check 印出的 work> --source <check 印出的 source> --tree <check 印出的 tree> --summary-file <摘要檔>`。
   不加 `--co-author`。
   它重做一次 tree，和 `check` 那次不同就以 `2` 結束，要回到第 1 步。
   相同的話，它再掃描一次，在快照分支上建一個快照 commit，推到遠端分支，再讓 work branch 從新的快照重新開始，commit 以 `chore {publish.chore}: ` 開頭。
   push 失敗時，快照分支移回原位、work branch 不動，以 `2` 結束：先做 pull-forge，再回到第 1 步。
   快照的作者與 committer 是 `config.yaml` 的 `identity`，不受這台電腦的 git 設定影響。
5. 確認遠端：`git fetch {publish.remote}`，`git rev-parse {publish.remote}/{publish.remoteBranch}` 等於本機的快照分支，`git log --oneline -3 {publish.remote}/{publish.remoteBranch}` 最上面是新的快照。
6. 在摘要表 `## 執行紀錄` 的 `### publish-forge` 下記下這次發佈，並更新摘要表的「上次執行」；commit 以 `chore publish-forge: ` 開頭。
7. `check` 印出的 `bundle` 不是 `none` 時，從根目錄跑 `git bundle create <bundle>.tmp --all && git bundle verify -q <bundle>.tmp && mv -f <bundle>.tmp <bundle>`，`<bundle>` 是那個路徑。
   這是給 `.git` 沒有別的備份的 Forge，例如放在 Dropbox、而 `.git` 不同步的；先寫暫存檔，驗證過再換掉。
   Windows 上在 Git Bash 跑這一行。

### 第一次發佈

遠端分支已經有 work branch 的歷史、不是一串快照時，第一次發佈的第 1 步與第 4 步都加 `--orphan`：快照沒有 parent，push 以 `--force-with-lease` 換掉遠端分支原本的 commit；`check --orphan` 會印出要換掉幾個 commit。
force push 之前，要再和使用者確認一次，並確認舊的歷史還在本機：work branch 與 `archive/*` tag，有 `bundle` 時也在備份檔。
之後的發佈不加 `--orphan`。

## 4. 驗證

- `check` 與 `publish` 的掃描都是 `nothing found`。
- 遠端分支最新的 commit 是新的快照，只比上次多一個 commit（第一次發佈後只有一個 commit），沒有 work branch 的歷史。
- `git diff --name-status {publish.branch} <work>` 只有 `publish.excluded` 的路徑與還沒發佈的改動。
- 有 `bundle` 時，`git bundle verify -q <bundle>` 印出 `is okay`。

## 5. 與其他 task、chore 的關係

- Task 166 @ SkillsGestalt：建立本 chore、install-forge 與 pull-forge。
- Task 102 @ SkillsGestalt：讓 `publish_snapshot.py` 由 `publish:` 設定，並加上 `--orphan`。
- publish-gestalt：SkillsGestalt 自己的發佈，本 chore 照它的做法寫；它是 private，Forge 不做。
- pull-forge：發佈之前先做。
- install-forge：新電腦先做它。

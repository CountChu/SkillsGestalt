# publish-gestalt - 發佈到 GitHub

**Status**：使用中——每次發佈先跑 `check`，使用者看過變動、同意之後才 `publish`。
**Started**：2026-10-30，SkillsGestalt 公開到 GitHub 之後，發佈要重複做；做法由 [[Task 78]] 定下，也由它建立本 chore。
**When**：使用者要求發佈到 GitHub 時
**Private**：只有 SkillsGestalt 做——它發佈的是本 repo 的工作分支到它自己的 GitHub repo，第 5 步用 `gh` 讀這個 GitHub repo。
`publish_snapshot.py` 的分支、remote、排除的路徑與掃描可以由根目錄 `config.yaml` 的 `publish:` 改，所以 Forge 用它寫自己的 chore；本 chore 不寫 `publish:`，用 script 裡 SkillsGestalt 的值。

## 1. 目的

把本機 work branch 目前的內容發佈到公開的 repo <https://github.com/CountChu/SkillsGestalt>，而不公開 work branch 的歷史、本機專用的檔案與公司內部資訊。
本機有兩種分支：work branch 是平常工作的分支，`main` 只放發佈的快照。
work branch 不寫死：程式用 `--work` 指定的分支，沒指定就用目前 checkout 的分支。
每個 clone 的 work branch 不同，例如 `m1`、`countdell`、`devbox`：`config.local.yaml` 的 `workBranch` 寫這台的，`config.shared.yaml` 的 `workBranches` 列出全部（[[Task 111]]）。
`check` 與 `publish` 沒有 `--work` 時用 `workBranch`；`--work` 和它不同、它不在 `workBranches` 裡，或沒有設 `pushRemote no_push`，都以 `2` 結束。
work branch 不能是 `main`，HEAD 也不能是 detached。
work branch 不推，要設 `branch.<work branch>.pushRemote no_push`，在它上面 `git push` 會失敗；每次發佈是 `main` 上的一個快照 commit，只把 `main` 推到 GitHub 的 `main`。
不要在本機的 `main` 上 commit。
每次發佈之後，work branch 從新的快照重新開始：舊的歷史存成 tag `archive/<work branch>-<yymmdd>`，日期是發佈當天；同一天再發佈，程式依序存成 `-1`、`-2`，已有的 tag 不改指；work branch 變成快照上的一個 commit，放回不公開的路徑，所以 `git diff main <work branch>` 只有那些路徑和還沒發佈的變動。
程式不切換分支、也不動工作區，所以其他 session 可以照常在 work branch 上工作。

## 2. 何時要做

使用者說要發佈、或要更新 GitHub 時。
不自己定期發佈：每次發佈都會公開新的內容，要由使用者確認。
要看有沒有東西可以發佈，執行 `python {skillGroups.common}/scripts/publish_snapshot.py check`：它最後列出和上次發佈相比的變動，印出 `no change since the last release` 就不必發佈。

## 3. 怎麼做

### 準備

- 先做 [[pull-gestalt]]：本機的 `main` 落後 GitHub 的 `main` 時，push 會被拒絕，或蓋掉另一台電腦發佈的快照。
- 根目錄要有本機的關鍵字檔 `publish-keywords.local.txt`：一行一個不能公開的組織、專案或產品名稱。
  [.gitignore](../.gitignore) 排除它，因為這些名稱本身就不能公開；沒有它，程式不掃描，以 `2` 結束。
  新發現不能公開的名稱，就加進這個檔。

### 步驟

1. 在 work branch 上，從根目錄執行 `python {skillGroups.common}/scripts/publish_snapshot.py check`；不在 work branch 上就加 `--work <work branch>`。
   它先印出用的 `work`，再做出要公開的 tree，也就是 work branch 的內容拿掉 `external/`、`skill-groups/external/` 與 `skill-groups/archived/`，掃描每個檔，再列出和上次發佈相比的變動；它不寫入任何東西。
   掃描找的是：email、私有 IP、Azure DevOps 的組織、使用者的家目錄、token 與私鑰、關鍵字檔裡的名稱，以及不該在 tree 裡的路徑。
2. 有 `[FIND]` 就以 `1` 結束：在 work branch 上改掉那些內容並 commit，再回到第 1 步。
   是誤報的話，改 [publish_snapshot.py](../skill-groups/common/scripts/publish_snapshot.py) 的允許清單（`EMAIL_ALLOWED`、`ADO_ALLOWED`；只和一個 workspace 有關的 email 網域，寫在它的 `publish.emailAllowed`），不要為了通過掃描而改內容。
   `secret` 的誤報不改 script：逐行看過、確定都不是密碼之後，執行 `check --allow-secrets`，它把這些值的 SHA-1 寫進根目錄的 `secrets-allow.shared.json`，再 commit 這個檔。
   這個檔不進快照，所以每台電腦第一次發佈時都要做一次（[[Task 258]]）。
3. 依 `check` 列出的 commit 寫這次改動的摘要，摘要用英文，一段或幾段，段落之間空一行。
   把摘要寫進 repo 外的一個 UTF-8 檔，例如 scratchpad；只有一行時也可以用 `--summary "<摘要>"`。
   多行的摘要不要用 `--summary`：Windows 上 python 的 `.bat` shim 會在換行處切斷參數。
   把變動清單與摘要給使用者看，問要不要發佈；使用者同意之前不推。
4. 執行 `python {skillGroups.common}/scripts/publish_snapshot.py publish --work <check 印出的 work> --source <check 印出的 source> --tree <check 印出的 tree> --summary-file <摘要檔>`。
   不加 `--co-author`：使用者決定快照與 work branch 重新開始的 commit 都不寫 `Co-Authored-By`（[[Task 106]]）。
   它重做一次 tree，和 `check` 那次不同就以 `2` 結束，表示 work branch 在這之間有了新的 commit，要回到第 1 步。
   相同的話，它再掃描一次，建一個快照 commit 接在本機的 `main` 後面，推到 `origin` 的 `main`。
   最後它讓 work branch 從新的快照重新開始，commit 以 `chore publish-gestalt: ` 開頭；work branch 在這之間有了新的 commit 時，它不動 work branch，只印出來，work branch 留著原本的歷史，到下次發佈再重新開始。
   快照的作者與 committer 是根目錄 `config.yaml` 的 `identity`（`name` 與 `email` 兩個都要寫），沒有就是 `publish_snapshot.py` 的 `IDENTITY`，不受這台電腦的 git 設定影響；讓 work branch 重新開始的那個 commit 不推出去，仍用 git 的 `user.name` 與 `user.email`。
5. 到 GitHub 確認：`gh api "repos/CountChu/SkillsGestalt/commits?sha=main" --jq '.[0].sha'` 是新的快照，`gh api "repos/CountChu/SkillsGestalt/git/trees/main?recursive=1"` 裡沒有排除的路徑。
6. 在摘要表 `## 執行紀錄` 的 `### publish-gestalt` 下記下這次發佈，並更新摘要表的「上次執行」；commit 以 `chore publish-gestalt: ` 開頭。
7. 執行 skill [build-bundle](../skill-groups/common/skills/build-bundle/SKILL.md)，不給目的地：它把 repo 的每個分支與 tag 做成一個 bundle。
   bundle 的路徑是根目錄 `config.local.yaml` 的 `gestaltBundle`，在 `.bundle` 前加上 `-{mm}`，`{mm}` 是執行當天的月份，例如 `SkillsGestalt-12.bundle`；沒有這個鍵時，skill 停下，要使用者設定它。
   repo 不在 Dropbox 裡（[[Task 210]]），GitHub 上也只有快照，所以 work branch 的歷史與 `archive/*` tag 只靠這個檔備份；skill 先寫暫存檔，驗證過再換掉，Dropbox 才不會同步到寫了一半的檔。
   skill 停下時，告訴使用者它印出的原因：這台電腦的 work branch 歷史與 `archive/*` tag 沒有備份。

### 已決定的

這些決定來自 [[Task 78]]：

- 本機專用、不進 git：根目錄的 `config.yaml` 與 `config.local.yaml`（`config.yaml` 由 [config.shared.yaml](../config.shared.yaml) 產生）、`*.mermaid.html` 預覽檔、`publish-keywords.local.txt`。
- 快照排除、work branch 照舊：`external/` 是 ASD-STE100 規格的 PDF，規格的版權頁寫明不得散布；`skill-groups/external/` 放從外面來的 skill；`skill-groups/archived/` 放封存的 skill，不能執行，其中的 eli5 原作者與授權不明（[[Task 100.1]]）。
- `ste-dictionary.json` 公開，是使用者的決定。
- 每次發佈之後都重做 work branch，讓它的歷史一直很短；舊的歷史留在本機的 tag，不推。
- GitHub 的預設分支是 `main`；快照 commit 的訊息是 `SkillsGestalt yyyy-mm-dd`，內文先寫這次改動的摘要，再寫它取自哪個 work branch 的哪個 commit。

## 4. 驗證

- `check` 與 `publish` 的掃描都是 `nothing found`。
- GitHub 上 `main` 最新的 commit 是新的快照，只比上次多一個 commit，沒有 work branch 的歷史。
- GitHub 上的檔案裡沒有 `checkpoints/`、`external/`、`skill-groups/external/`、`skill-groups/archived/`、`config.yaml`、預覽檔與 PDF。
- `git bundle verify -q <bundle>` 印出 `is okay`，`git bundle list-heads <bundle>` 有 `<work>` 最新的 commit；`<bundle>` 是 build-bundle 印出的路徑。

## 5. 與其他 task、chore 的關係

- [[Task 78]]：建立本 chore，也記下公開時做的決定與第一次發佈。
- [[Task 79]]：把本機分支 `master` 改名為 `m1`、`public` 改名為 `main`，並讓 `m1` 從 `main` 重新開始。
- [[Task 26]]：ASD-STE100 的 PDF 留在 `m1` 的 git，不放進公開版（2026-10-30 決定）。
- [[Task 91]]：2026-10-31 把名稱從 `publish-github` 改成 `publish-gestalt`；git 歷史裡以 `chore publish-github: ` 開頭的 commit 也是本 chore 的。
- [[Task 101]]：讓 Dropbox 不同步 `.git`，加上最後一步的 bundle 備份。
- [[Task 210]]：repo 搬出 Dropbox，bundle 備份改寫到 `config.local.yaml` 的 `gestaltBundle`。
- [[Task 212]]：bundle 備份改由 skill build-bundle 做，沒設 `gestaltBundle` 時寫到 Dropbox/2-Areas-I。
- [[Task 236]]：build-bundle 不再有 Dropbox 的預設資料夾，沒設 `gestaltBundle` 時停下。
- [[Task 106]]：第 4 步拿掉 `--co-author`。

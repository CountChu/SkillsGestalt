# pull-forge - 把遠端的新快照拿進 {FORGE} 的 work branch

**Status**：使用中——先 `git fetch`，`incoming` 掃描新的快照，使用者同意之後，快照分支移到遠端分支，work branch rebase 上去。
**Started**：{DATE}，{FORGE} 可以在不只一台電腦上發佈到同一個遠端分支；setup_forge.py 從 SkillsGestalt 的 template 建立本 chore（Task 166 @ SkillsGestalt）。
**When**：發佈之前、git fetch 看到新快照時，或使用者要求時
**Private**：只有 {FORGE} 做——它從 {FORGE} 自己的 remote 拿快照，分支的值寫在根目錄 `config.yaml` 的 `publish:`。

## 1. 目的

一個 Forge 可以在不只一台電腦上，各有自己的 work branch，例如 `m1` 與 `devbox`，都照 publish-forge 發佈到同一個遠端分支。
一台發佈之後，另一台的快照分支與 work branch 就落後了；本 chore 把新的快照拿進來，讓 work branch 接在它上面，下一次發佈才不會被拒絕或蓋掉別台的快照。
本 chore 的值都在 Forge 根目錄 `config.yaml` 的 `publish:`；命令裡的 `{publish.<key>}` 換成那個值，例如 `{publish.branch}` 換成 `main`。

## 2. 何時要做

- 每次做 publish-forge 之前。
- 從根目錄跑 `git fetch {publish.remote}`，再跑 `python {skillGroups.common}/scripts/publish_snapshot.py incoming`：印出 `nothing to pull` 就不必做。
- 使用者要求時。

## 3. 怎麼做

以下的 `<work>` 是本 clone 的 work branch，也就是 `config.yaml` 的 `workBranch`；`<yymmdd>` 是當天。

1. 確認在 `<work>` 上，`git status` 沒有任何變動。
2. 跑 `git fetch {publish.remote}`，再跑 `python {skillGroups.common}/scripts/publish_snapshot.py incoming`。
   它列出 `{publish.remote}/{publish.remoteBranch}` 新的快照與改了哪些檔，掃描新快照的檔案，以及每個新 commit 的作者與 committer；它不寫入任何東西。
   印出 `diverged` 時，表示遠端分支被改寫過，例如別台做了「第一次發佈」的 `--orphan`；照下面的 step 做一樣處理得到。
3. 有 `[FIND]` 就停下來告訴使用者：新快照裡有不能公開的內容，或作者、committer 不對，要在發佈那台改掉再發佈一次。
4. 把新的快照與變動清單給使用者看，問要不要拿進來；使用者同意之前，不動 `{publish.branch}` 與 `<work>`。
5. 記下本機原本的快照分支：`git rev-parse {publish.branch}`。
   把舊的 `<work>` 存成 tag：`python {skillGroups.common}/scripts/publish_snapshot.py archive --suffix pull --message "The history of <work> before pull-forge"`。
   它存成 `archive/<work>-<yymmdd>-pull`，同一天再 pull 就是 `-pull-1`、`-pull-2`，並印出名稱；已有的 tag 不改指。
6. 本機的快照分支移到遠端分支：`git branch -f {publish.branch} {publish.remote}/{publish.remoteBranch}`。
7. 把 `<work>` rebase 到新的快照分支：`git rebase --onto {publish.branch} <第 5 步記下的 commit> <work>`。
   衝突時停下來，把衝突的檔給使用者看，問怎麼解；`dashboard/` 的摘要表通常是兩邊都留。
8. 確認不公開的路徑還在：`git diff --name-status {publish.branch} <work>` 要有 `publish.excluded` 的每一個路徑。
9. 從根目錄跑 `python {skillGroups.common}/scripts/gen_config.py`，再跑 AGENTS.md 給出的 `check_tasks.py` 與 `check_chores.py`。
   沒有 `config.local.yaml`，或 `config.shared.yaml` 用了它沒有的名稱時，它以 `2` 結束：照 install-forge 寫這台的值。
10. 在摘要表 `## 執行紀錄` 的 `### pull-forge` 下記一筆：拿進來的快照、tag、衝突與改了什麼；摘要表的「上次執行」改成當天。
    commit 以 `chore pull-forge: ` 開頭。
11. `publish_snapshot.py check` 印出的 `bundle` 不是 `none` 時，照 publish-forge 的第 7 步更新備份檔。

一台還沒有這個 Forge 的新電腦不跑上面的 step，先做 install-forge。

## 4. 驗證

- `python {skillGroups.common}/scripts/publish_snapshot.py incoming` 印出 `nothing to pull`。
- `{publish.branch}` 是 `<work>` 的祖先，`git diff --name-status {publish.branch} <work>` 只有 `publish.excluded` 的路徑與還沒發佈的改動。
- `gen_config.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS。

## 5. 與其他 task、chore 的關係

- Task 166 @ SkillsGestalt：建立本 chore、install-forge 與 publish-forge。
- Task 89 @ SkillsGestalt：SkillsGestalt 的 pull-gestalt 與 `publish_snapshot.py incoming`；本 chore 照它的做法寫。
- publish-forge：發佈之前先做本 chore。
- install-forge：新電腦先做它，之後才做本 chore。

# Task 92 - 同一天再發佈時，保留較早的歷史

**Status**：
- 尚未開始——同一天第二次發佈會讓那天的 tag 改指新的歷史，較早的那段這次只靠手動另存的 tag 留著；做法還沒決定。

**Goal**：
- 同一天發佈兩次之後，兩次發佈之前的歷史都還有 tag 指到：
  - 決定較早的 tag 怎麼命名，由 `publish_snapshot.py` 或 [[publish-gestalt]] 的 step 另存。
  - AGENTS-local.md 的「一天一個 tag」與 chore 檔的說明跟著改。

**Raised**：
- 2026-10-31，[[publish-gestalt]] 當天第二次發佈之前，查到 `archive/m1-261031` 一改指，就有 34 個 commit 沒有任何 ref，其中 14 個 hash 被文件引用；使用者決定先手動另存再發佈，並開這個 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 79]] - 本機分支改名：master 改為 m1，public 改為 main | 定下發佈之後重做 `m1`，以及一天一個 tag。 |
| [[Task 88.3]] - 改了會影響 Forge 的東西時怎麼通知 | CHANGES.md 的條目引用 `m1` 的 hash。 |
| [[Task 89]] - 設計 chore pull-gestalt：把 GitHub 上的新快照拿進 m1 | [[pull-gestalt]] 的 `-pull` tag，是有後綴的前例。 |
| [[Task 91]] - chore publish-github 改名為 publish-gestalt | 改名之後的這次發佈，查到這個問題。 |

## 1. 背景

- 每次發佈之後，`publish_snapshot.py` 把工作分支舊的歷史存成 tag `archive/<work>-<yymmdd>`，日期是發佈當天，再讓工作分支從新的快照重新開始。
- [[Task 79]] 定下一天一個 tag：同一天再發佈，就改指那天的 tag，並印出它原本指的 commit；[publish_snapshot.py](../skill-groups/common/scripts/publish_snapshot.py) 第 193 行的說明也這樣寫。
- tag 一改指，當天較早那次發佈之前的歷史就沒有任何 ref，之後可能被 `git gc` 清掉。
- [CLAUDE-local.md](../AGENTS.shared.md) 第 18、19 行卻說：發佈之前的 commit 在這些 tag 裡，文件引用的 hash 到這些 tag 裡找。
  兩者互相矛盾：較早的那段被清掉之後，文件引用的 hash 就找不到了。
- [[publish-gestalt]] 的執行紀錄記下這次的手動另存。

### 白話說明

SkillsGestalt 是存放共用 skill 與工具的 git repository（存放檔案與修改歷史的地方），每次發佈時會把舊的修改歷史存成一個 tag（git 裡指向某一段歷史的固定標籤），名稱帶著發佈當天的日期。
問題是同一天發佈第二次時，那天的 tag 會改指新的歷史，較早那段歷史就沒有任何標籤指著，之後可能被 git 的清理動作刪掉。
但專案的說明又說，文件引用的 commit（一次存檔的修改紀錄）編號都能在這些 tag 裡找到，兩者互相矛盾。
有一次真的遇到，查出 34 個 commit 會失去標籤，其中 14 個被文件引用，當時先手動多建一個 tag 保住它們。
目前還沒開始，以後要怎麼自動處理還沒決定。
下一步請使用者決定較早的 tag 怎麼命名、由程式自己存還是寫進發佈的 step（其中的一段操作）、說明文件怎麼改，然後在暫用的副本試著同一天發佈兩次來驗證。
一句話：讓同一天發佈兩次時，較早的歷史也有標籤保住，不會被清掉。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 第二次發佈之前，只有 `archive/m1-261031` 指到的 commit，以及其中被文件引用的 hash。

### 收集的資料

- 早上的發佈是 `93b4e1e`，取自 `m1` 的 `b2e967f`，舊的歷史存在 `archive/m1-261031`。
- 第二次發佈之前查到：只有 `archive/m1-261031` 指到的 commit 有 34 個，從 `54647f7` 到 `b2e967f`。
- 其中 14 個 hash 被 repo 的文件引用：
  - [CHANGES.md](../skill-groups/common/CHANGES.md) 中 `54647f7` 那天那筆條目的 11 個，Forge 照這筆條目做。
  - [摘要表](../dashboard/chore-summary.md) publish-gestalt 執行紀錄裡的 `b2e967f` 與 `54647f7`。
  - [[Task 82]] 的 `9073897`，[[Task 89]] 的 `b2e967f`。
- 第二次發佈 `65c25e5` 讓 `archive/m1-261031` 改指 `3933273`，程式印出 `archive/m1-261031 moves: it was at b2e967f`；那 34 個 commit 由 `archive/m1-261031-1` 留著。
- 有後綴的 tag 已經有前例：[[pull-gestalt]] 每次 rebase 之前存的 `archive/<work>-<yymmdd>-pull`。
- 查法：
  - 先列出只有那個 tag 指到的 commit：`git rev-list <tag> --not <其他所有的 ref>`。
  - 再找 git 追蹤的 md 檔裡，有沒有 7 到 12 位的 hash 是這些 commit 的開頭。

### 要問使用者的問題

- ⬜ 同一天再發佈時，較早的 tag 怎麼命名：例如依序加 `-1`、`-2`，或每次發佈都以快照命名。
- ⬜ 由 `publish_snapshot.py` 自己另存，或寫進 [[publish-gestalt]] 的 step。
- ⬜ [CLAUDE-local.md](../AGENTS.shared.md) 的「一天一個 tag」與 chore 檔的說明怎麼改。
- ⬜ 要不要有一個檢查：文件引用的 hash 都找得到某個 tag 或分支，例如把上面的查法寫成程式。
- ⬜ CHANGES.md 引用的是 `m1` 的 hash，只有這台電腦的 SkillsGestalt 查得到；別台電腦的 Forge 要不要改成引用快照。

### 使用者的回答

- 那次的第二次發佈，先以手動建立的 tag `archive/m1-261031-1` 保住早上的歷史：它指向 `b2e967f`，訊息寫明它是第二次發佈改指 `archive/m1-261031` 時留下的。
- 以後怎麼做，記在「要問使用者的問題」。
- commit 前綴：`task 92: `。

## 4. 要做的

- ⬜ Step 1 - 決定「要問使用者的問題」各項。
- ⬜ Step 2 - 改 `publish_snapshot.py` 或 chore 的 step，以及 CLAUDE-local.md，再跑 `gen_claude_md.py`。
- ⬜ Step 3 - 在暫用的 clone 試同一天發佈兩次：兩次發佈之前的歷史都有 tag 指到。

## 5. 驗證

- 同一天發佈兩次之後，兩次發佈之前的歷史都還有 tag 指到。
- `check_chores.py`、`check_tasks.py` 與 `gen_claude_md.py --check` 都是 PASS。

## 6. 知識

—

## 7. 日誌

### 2026-10-31

#### 提出

- 第二次發佈之前，查到 `archive/m1-261031` 改指會讓 34 個 commit 沒有任何 ref，其中 14 個 hash 被文件引用；使用者決定先手動另存成 `archive/m1-261031-1` 再發佈，以後的做法另外決定。

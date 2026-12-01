# Task 92 - 同一天再發佈時，保留較早的歷史

**Status**：
- 完成——archive/ 的 tag 不再改指：同一天再發佈或再 pull，`publish_snapshot.py` 依序存 `-1`、`-2`；pull 由新的子指令 `archive` 存；chore、Forge 的 template 與 CHANGES.md 跟著改。

**Goal**：
- 同一天發佈兩次之後，兩次發佈之前的歷史都還有 tag 指到：
  - 決定較早的 tag 怎麼命名，由 `publish_snapshot.py` 或 [[publish-gestalt]] 的 step 另存。
  - `AGENTS.shared.md` 的 Branches 一節與 chore 檔的說明跟著改。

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
- [[Task 79]] 定下一天一個 tag：同一天再發佈，就改指那天的 tag，並印出它原本指的 commit；[publish_snapshot.py](../skill-groups/common/scripts/publish_snapshot.py) L406 的說明「One tag is kept for each day: a second release on the same day moves the tag of that day.」也這樣寫。
- tag 一改指，當天較早那次發佈之前的歷史就沒有任何 ref，之後可能被 `git gc` 清掉。
- [AGENTS.shared.md](../AGENTS.shared.md) 的 Branches 一節 L22–L26 說：發佈之前的 commit 在這些 tag 裡；一天可以發佈或 pull 不只一次，那天就有更多 tag，例如 `archive/devbox-261113-1`；文件引用的 hash 到這些 tag 裡找。
  文件已經允許一天有多個 tag，但程式還沒照做：`publish_snapshot.py` 仍改指那天的 tag，[[pull-gestalt]] 的 step 也用 `git tag -a -f` 改指 `-pull` 的 tag，較早的那段要靠手動另存。
- [[publish-gestalt]] 的執行紀錄記下這次的手動另存。

### 白話說明

SkillsGestalt 是存放共用 skill 與工具的 git repository（存放檔案與修改歷史的地方），每次發佈時會把舊的修改歷史存成一個 tag（git 裡指向某一段歷史的固定標籤），名稱帶著發佈當天的日期。
問題是同一天發佈第二次時，程式會把那天的 tag 改指新的歷史，較早那段歷史就沒有任何標籤指著，之後可能被 git 的清理動作刪掉；同一天 pull 第二次也一樣。
專案的說明已經寫一天可以有多個 tag，文件引用的 commit（一次存檔的修改紀錄）編號都能在這些 tag 裡找到，但程式還沒照做。
第一次遇到時，查出 34 個 commit 會失去標籤，其中 14 個被文件引用；之後又發生好幾次，每次都靠手動多建一個有後綴的 tag 保住它們。
目前還沒開始，以後要怎麼自動處理還沒決定。
下一步請使用者決定較早的 tag 怎麼命名、由程式自己存還是寫進發佈的 step（其中的一段操作）、說明文件怎麼改，然後在暫用的副本試著同一天發佈兩次來驗證。
一句話：讓同一天發佈兩次時，較早的歷史也有標籤保住，不會被清掉。

## 2. 結論

- 做了什麼
  - `publish_snapshot.py` 的 `free_tag()` 找第一個沒用過的名稱，`publish` 用它存舊的歷史，不再 `git tag -f`。
  - 新的子指令 `archive --suffix pull` 以同樣的方式存 pull 之前的歷史，並印出名稱；[[pull-gestalt]] 與 `pull-forge-tmp.md` 的 step 5 改叫它。
  - [[publish-gestalt]] 與 `publish-forge-tmp.md` 的說明改成依序存 `-1`、`-2`；CHANGES.md 告訴 Forge。
- 怎麼驗證
  - 新的 `test_publish_snapshot.py` 有 13 個 case，都過；`restart_work()` 改回改指當天的 tag 時，2 個 case 給 FAIL。
  - 在本 repository 的暫用 clone 跑兩次 `archive --suffix pull`，得到 `archive/m1-261201-pull` 與 `archive/m1-261201-pull-1`，各指它當時的 `m1`。
  - `check_chores.py`、`check_tasks.py` 與 `gen_config.py --check` 都是 PASS。
- 沒做的
  - 檢查文件引用的 hash 都有 tag 或 branch 指著；CHANGES.md 引用 `m1` 的 hash。
  - 已經手動存的 tag 不動，例如 `archive/m1-261130` 指最新、`-1` 與 `-2` 指較早，順序跟新規則相反。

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
- 到 2026-12-01，手動另存的 tag 見表 1；發佈與 pull 都會撞名，後綴都由人當場決定，沒有固定的做法。

**表 1：手動另存、有後綴的 tag**

| tag | 哪一種 | tag 的訊息或記錄 |
| --- | --- | --- |
| `archive/m1-261031-1` | 發佈 | 第二次發佈改指 `archive/m1-261031` 時留下 |
| `archive/m1-261110-1` | 發佈 | The history of m1 up to the release 1cd81c2 |
| `archive/m1-261130-1` | 發佈 | The history of m1 up to the release 1789fbb, kept when archive/m1-261130 moved |
| `archive/m1-261130-2` | 發佈 | The history of m1 before the third publish-gestalt of 2026-11-30 |
| `archive/m1-261110-pull-2`、`archive/m1-261110-pull-3` | pull | 同一天 pull 第二、三次 |
| `archive/m1-261130-pull-1`、`archive/m1-261130-pull-2` | pull | 摘要表的 pull-gestalt 執行紀錄：`archive/m1-261130-pull` 已經有了，舊的 `m1` 另存 |
- 查法：
  - 先列出只有那個 tag 指到的 commit：`git rev-list <tag> --not <其他所有的 ref>`。
  - 再找 git 追蹤的 md 檔裡，有沒有 7 到 12 位的 hash 是這些 commit 的開頭。

### 要問使用者的問題

- ✅ 同一天再發佈時，較早的 tag 怎麼命名：例如依序加 `-1`、`-2`，或每次發佈都以快照命名。
- ✅ 由 `publish_snapshot.py` 自己另存，或寫進 [[publish-gestalt]] 的 step。
- ✅ [AGENTS.shared.md](../AGENTS.shared.md) 的 Branches 一節與 chore 檔的說明怎麼改。
- ✅ [[pull-gestalt]] 的 `-pull` tag 要不要用同一種後綴，一起處理。
- ⊘ 要不要有一個檢查：文件引用的 hash 都找得到某個 tag 或分支，例如把上面的查法寫成程式；使用者決定不在本 task。
- ⊘ CHANGES.md 引用的是 `m1` 的 hash，只有這台電腦的 SkillsGestalt 查得到；別台電腦的 Forge 要不要改成引用快照；tag 不再改指之後另外再談，不在本 task。

### 使用者的回答

- 那次的第二次發佈，先以手動建立的 tag `archive/m1-261031-1` 保住早上的歷史：它指向 `b2e967f`，訊息寫明它是第二次發佈改指 `archive/m1-261031` 時留下的。
- 以後怎麼做，記在「要問使用者的問題」。
- 2026-12-01：tag 不改指；同一天第一次是 `archive/<work>-<yymmdd>`，第二次 `-1`，第三次 `-2`；pull 是 `-pull`、`-pull-1`、`-pull-2`。
- 由 `publish_snapshot.py` 找下一個沒用過的名稱：`publish` 自己存；新的子指令 `archive --suffix pull` 給 [[pull-gestalt]] 與 Forge 的 pull-forge 的 step 5 用。
- 加 `test_publish_snapshot.py`，只測新的命名；Forge 的 publish-forge 與 pull-forge template 一起改，CHANGES.md 一則。
- 檢查文件引用的 hash 不在本 task。
- 已經手動存的 tag 不動：`archive/m1-261130` 指最新，`-1`、`-2` 指較早，順序跟新規則相反；它們的訊息已說明是什麼，改名會讓執行紀錄對不上。
- commit 前綴：`task 92: `。

## 4. 要做的

- ✅ Step 1 - 決定「要問使用者的問題」各項。
- ✅ Step 2 - `publish_snapshot.py`：一個函式找下一個沒用過的 tag 名稱，`publish` 用它、不再 `-f`；加子指令 `archive --suffix pull`；說明跟著改；加 `test_publish_snapshot.py`。
- ✅ Step 3 - [[pull-gestalt]] 與 `pull-forge-tmp.md` 的 step 5 改叫 `archive`；[[publish-gestalt]]、`publish-forge-tmp.md` 與 `AGENTS.shared.md` 的說明跟著改；CHANGES.md 一則。
- ✅ Step 4 - 驗證：照「5. 驗證」。

## 5. 驗證

- 同一天發佈兩次、pull 兩次之後，每一次之前的歷史都還有 tag 指到，已有的 tag 沒有被改指：`test_publish_snapshot.py` 在暫用的 repository 試。
- 結果：通過；13 個 case 都過，暫用 clone 的兩次 pull 得到 `-pull` 與 `-pull-1`。
- `check_chores.py`、`check_tasks.py` 與 `gen_config.py --check` 都是 PASS。

## 6. 知識

—

## 7. 日誌

### 2026-10-31

#### 當天摘要

- 提出
  - 第二次發佈之前，查到 `archive/m1-261031` 改指會讓 34 個 commit 沒有任何 ref，其中 14 個 hash 被文件引用；使用者決定先手動另存成 `archive/m1-261031-1` 再發佈，以後的做法另外決定。

#### 當天成果

- 狀態：尚未開始——同一天第二次發佈會讓那天的 tag 改指新的歷史，較早的那段這次只靠手動另存的 tag 留著；做法還沒決定。

### 2026-12-01

#### 當天摘要

- 更新過時的內容
  - 檔名改成 `AGENTS.shared.md` 與 `gen_config.py`，行號改成現在的；背景改成文件已允許一天有多個 tag，程式還沒照做。
  - 10-31 之後手動另存的 7 個 tag 寫進表 1，包括 [[pull-gestalt]] 的。
- Step 1：決定做法
  - 問了兩輪共 8 題：tag 不改指，依序加 `-1`、`-2`；由 `publish_snapshot.py` 存；pull 用同一種後綴，由新的子指令 `archive` 存；加 test；Forge 的 template 一起改；檢查 hash 不在本 task；舊的 tag 不動。
- Step 2：publish_snapshot.py 與 test
  - 加 `free_tag()` 與子指令 `archive`，`restart_work()` 不再 `git tag -f`。
  - `test_publish_snapshot.py` 有 13 個 case，都過；改回舊的行為時 2 個 case 給 FAIL。
- Step 3：chore 與 template
  - [[pull-gestalt]] 與 `pull-forge-tmp.md` 的 step 5 改叫 `archive`；[[publish-gestalt]] 與 `publish-forge-tmp.md` 的說明改成依序存 `-1`、`-2`；CHANGES.md 一則。
- Step 4：驗證
  - 暫用 clone 跑兩次 `archive --suffix pull`，得到 `-pull` 與 `-pull-1`；`check_chores.py`、`check_tasks.py` 與 `gen_config.py --check` 都是 PASS。

#### 當天成果

- 狀態：完成——archive/ 的 tag 不再改指：同一天再發佈或再 pull，`publish_snapshot.py` 依序存 `-1`、`-2`；pull 由新的子指令 `archive` 存；chore、Forge 的 template 與 CHANGES.md 跟著改。
- commit 是 9f773085、56749eed、b23adb4a、c8186648 與本次結案，都只在本地的 m1。

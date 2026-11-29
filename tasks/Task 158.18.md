# Task 158.18 - commit 前不 commit 就跑 hook 的檢查

**Status**：
- 完成——agent 不試跑 hook 的檢查，一律用 `commit_own.py` commit；被擋時 index 是空的，`commit_own.py` 也不再 commit 別的 session 中途 stage 的檔。

**Goal**：
- agent 不在 commit 前試跑 hook 的檢查，一律用 `commit_own.py` commit；hook 擋下時 index 是空的，agent 照訊息改完再跑一次，不動到別的 session 的 index。
  - 使用者從表 1 的 5 種做法選了第 5 種；`commit_own.py` 補上查過 index 之後別的 session 又 stage 的空檔，rule doc 與 test 跟著改。
  - `AGENTS-tmp.md` 寫出這個做法，`gen_config.py` 重寫 `AGENTS.md`。

**Raised**：
- 2026-11-29，Spike 261129.1 的第 2 次試作，四種寫法的 AGENTS 都答不出 commit 前怎麼手動跑 hook 的檢查

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.6]] - git hook：commit 的開頭、只 commit 自己的 hunk 與 pre-commit 檢查 | 它做了 `hooks.py` 與 `commit_own.py`，本 task 可能改其中一支。 |
| [[Task 158.13]] - 整理 rule script 與 rule doc 的呼叫時機 | 它加了 hook 的規則 16：改到 common 的 script 就跑它的 test，改到 `hooks/` 時 `test_hooks.py` 約要 1 分鐘。 |
| [[Task 158.17]] - 縮短 md：script 已做的規則只留一行 | 它讓 `AGENTS-tmp.md` 各段指向 hook 的規則；本 task 也要改 `AGENTS-tmp.md`。 |
| [[Task 178]] - 新增 spike：先試作、立刻看 feedback，每天記 yymmdd.N | 它的 commit `df9c20e4` 是共用 index 出問題的一個實例。 |
| [[Task 179]] - spike 拿掉四個欄位與 check_spikes.py | 它在 `30f7fd02` 刪了 [[Task 178]] 加的 hook 規則 17 與 `check_spikes.py`，commit 時不再查 spike 檔的格式。 |

## 1. 背景

- Spike 261129.1 的第 2 次試作問 agent：commit 之前，不 commit 就跑一次 commit 時的檢查，要下什麼指令。
  - 四種寫法的 AGENTS 都答不出來：AGENTS 沒有寫指令，subagent 看 `hooks.py --help` 與 `pre-commit` 才找到 `.venv/bin/python skill-groups/common/hooks/hooks.py pre-commit`。
  - 系統的 `python3` 沒有 PyYAML，要用 `.venv` 的 python，AGENTS 也沒寫。
- 這個指令跟 `commit_own.py` 有衝突：
  - `hooks.py pre-commit` 只檢查已經 stage 的檔，要先 `git add`。
  - `commit_own.py` 要 index 是空的；幾個 session 共用一個 index，2026-11-29 就有幾次 index 被別的 session 佔著，或 `.git/index.lock` 還在。
  - `commit_own.py --dry-run` 會 stage 再取消，但不跑 hook。
- AGENTS 已經給了各項檢查各自的指令，例如 `check_tasks.py`、`check_md_style.py`、`run_skill_checks.py`，它們看 working tree，但沒有一次跑完全部的方法。
- 本 task 開出之後（`7cfd8c89`）：
  - [[Task 158]] 的 Step 7 與 [[Task 158.17]] 的 Step 3 讓 `AGENTS-tmp.md` 的 task、chore、spike 與 Markdown 各段寫「改完跑這個檢查；hook 的規則 10、11 或 14 在 commit 時也跑它」。
  - AGENTS 因此逐項寫了哪個檢查由 hook 的哪條規則跑，但仍沒有一次跑完 commit 時全部檢查的指令，也沒寫要用 `.venv` 的 python。
  - commit 時跑的檢查變多：[[Task 158.13]] 的規則 16 跑改到的 common script 的 test；[[Task 178]] 加過的規則 17 已由 [[Task 179]] 刪掉；改到 `hooks/` 時，`test_hooks.py` 約要 1 分鐘。
- 先試跑的理由，與另一個方向：
  - 被擋的代價：檔已 stage 在共用的 index，修好之前別的 session 的 commit 可能帶走它；hook 越來越慢，失敗一次就多跑一輪；commit message 寫完才知道 commit-msg 的規則擋下。
  - 但 hook 本來就擋得住錯，試跑也和 commit 一樣慢；真正的風險是被擋時留在 index 的檔。
  - `commit_own.md` 的規則 5 已經寫明：`git commit` 沒有完成時，`commit_own.py` 把你的檔從 index 拿掉；2026-11-29 留下 stage 的檔的 commit，都是沒用 `commit_own.py` 的。

**表 1：5 種做法**

| 做法 | 好處 | 代價 |
| --- | --- | --- |
| 維持現狀，agent 各跑各項檢查的指令 | 不改程式；AGENTS 各段已指名檢查與 hook 的規則 | 沒有一次跑完全部的方法；規則 12、16 的 skill 檢查與 test 要另外記得跑 |
| `commit_own.py --dry-run` 也跑 hook | 一個指令，與 commit 時的檢查相同 | 改 `commit_own.py`、它的 rule doc 與 test |
| `hooks.py` 直接檢查 working tree 中指定的檔 | 不用 stage | 改 `hooks.py` 與 `hooks.md`，多一種模式 |
| AGENTS 寫 `hooks.py pre-commit`，並說要先 stage | 最簡單 | 與 `commit_own.py` 要 index 是空的衝突 |
| 不試跑，一律用 `commit_own.py` commit，被擋時它清掉自己的檔 | 規則 5 已經做到，不用改程式；只跑一輪 | 錯到 commit 時才知道；AGENTS 要寫明不可繞過 `commit_own.py` |

## 2. 結論

- 使用者選了表 1 的第 5 種做法：commit 前不試跑 hook 的檢查，一律用 `commit_own.py`；hook 只查 staged 的檔（表 2），試跑也要先 stage，花的時間和 commit 一樣。
- `commit_own.py` 被擋時本來就清掉自己的檔；本 task 補上空檔：`git commit` 前再取一次 staged 的路徑，有別的 session 的就停在規則 5。
- `AGENTS-tmp.md` 寫出做法：不試跑、不用 `git add`、`git commit` 或自己的 script、被擋時改完再跑，以及 AGENTS 的檢查指令讀 working tree。
- memory 加一份 feedback `commit-own-no-own-staging`；2026-11-29 留下 stage 的檔，都是繞過 `commit_own.py` 的 commit。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `hooks.py` 的每條規則看 index 還是 working tree，哪些一定要 stage 才跑得了。
- ✅ `commit_own.py --dry-run` 現在做什麼，為什麼不跑 hook。
- ✅ AGENTS 已經給的各項檢查指令，與 hook 跑的檢查差在哪裡。
- ✅ `commit_own.py` 被擋時清 index 的做法（規則 5）是否涵蓋 commit-msg 的 FAIL 與 hook 中途失敗。
- ✅ 其他 session 共用 index 的風險：2026-11-29 index 被佔與 `.git/index.lock` 的情況。

### 收集的資料

- 共用 index 的實例：
  - [[Task 178]] 的 commit `df9c20e4` 把另一個 session 還沒 commit 的 spike-rules.md 改動一起帶進去。
  - [[Task 158]] 與它的 sub task 每次 commit 前，都先確認 index 是空的再 stage 自己的檔；有一次 hook 因另一個 session 在摘要表加了還沒建檔的 [[Task 178]] 兩列而擋下 commit，只好照 HEAD 加上自己的列再 stage。
- hook 的每條規則看什麼，表 2：
  - pre-commit 的規則 7、8、9、14 只看 staged 的檔；規則 10、11 有 staged 的 task 或 chore 檔時，查 index 裡的全部；規則 12 只查改到的 skill，用 index 的副本；規則 16 跑改到的 script 的 test，test 讀 working tree。
  - commit-msg 的規則 1 到 3 只看 message，規則 4、13、15 看 staged 的檔。
  - 所以一定要 stage 才跑得了；沒改到的檔一律不查。
- `commit_own.py --dry-run`：照樣檢查 index 是空的與 work branch，stage 自己的 blob、印出 `git diff --cached --stat`，再取消 stage；它不叫 `git commit`，所以 hook 不跑。
- `commit_own.py` 被擋時：
  - `git commit` 沒有完成，不論是 pre-commit 還是 commit-msg 的 FAIL，它都 `git reset` 自己的檔，index 又是空的（規則 5）；它的每個 `git` 錯誤，例如 `.git/index.lock` 在，也都轉成規則 5 的 stop 並取消 stage。
  - 沒涵蓋的：程序在 stage 之後被中斷；以及它查 index 是空的之後、`git commit` 之前，別的 session stage 了檔，`git commit` 會把整個 index 一起 commit。
- AGENTS 給的指令與 hook 的差別：
  - AGENTS 給 `check_tasks.py`、`check_chores.py`、`run_skill_checks.py` 與 `gen_config.py` 的指令，它們讀 working tree，會把別的 session 還沒 stage 的改動也算進去；hook 給它們 `--index`，只算 staged 的。
  - AGENTS 沒有給的：規則 7、8、9 的檢查、規則 4 的 `check_change_tree.py`、commit-msg 的規則 13、15，與規則 16 的 test。

**表 2：hook 的規則看哪些檔**

| 規則 | hook | 看的檔 |
| --- | --- | --- |
| 1、2、3 | commit-msg | 只看 message |
| 4 | commit-msg | staged 的檔，比對各 skill 的相依樹 |
| 5 | pre-commit | 不看檔，看 branch |
| 6 | pre-commit | 改到 SKILL.md 的新增或刪除、AGENTS 的來源時，查整份 AGENTS.md |
| 7、8、9 | pre-commit | staged 的檔 |
| 10、11 | pre-commit | 有 staged 的 task 或 chore 檔時，查 index 裡的全部 task 或 chore |
| 12 | pre-commit | 改到的 skill，用 index 的副本 |
| 13、15 | commit-msg | staged 的 twin 與 skill 以外的英文檔 |
| 14 | pre-commit | staged 的 Markdown 檔 |
| 16 | pre-commit | 改到的 common script 的 test，test 讀 working tree |

### 要問使用者的問題

- ✅ 選表 1 的哪一種做法。
- ✅ `commit_own.py` 查過 index 之後、`git commit` 之前的空檔要不要補。
- ✅ AGENTS 要不要提它的檢查指令讀 working tree。
- ✅ `AGENTS-tmp.md` 的「Work Branch and Commits」一段加什麼。
- ✅ task-rules.md 與 chore-rules.md 的 Commits 一節要不要跟著改。
- ✅ 要不要寫一個 memory feedback。
- ✅ 驗證怎麼做。

### 使用者的回答

- 第 5 種做法：不試跑，一律用 `commit_own.py`，被擋時它清掉自己的檔。
- 補空檔：`git commit` 之前再比對一次 staged 的路徑，有別人的就停下、取消自己的 stage。
- AGENTS 提一句：它給的檢查指令讀 working tree，可能報出別的 session 的改動；commit 時 hook 只查你 stage 的檔。
- `AGENTS-tmp.md` 加三句：commit 前不跑 hook 的檢查、不用 `git add`、`git commit` 或自己的 script stage 或 commit、被擋時 index 是空的，改完再跑 `commit_own.py`。
- task-rules.md 與 chore-rules.md 不改，它們已叫 agent 用 `commit_own.py`。
- 寫一個 memory feedback：一律用 `commit_own.py`，不寫自己的 staging script。
- 驗證：沒看過本 task 的 subagent 只讀 AGENTS.md，問兩題：commit 前要不要先跑檢查、怎麼 commit；被 hook 擋下後怎麼辦。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」，再寫之後的 step。
- ✅ Step 2 - `commit_own.py` 在 `git commit` 之前再比對一次 staged 的路徑。
  - 改 `commit_own.py`、`commit_own.md` 與中文版的規則 5；`test_hooks.py` 加一個案例：stage 之後另一個路徑被 stage，commit 被停下，index 只剩那個路徑。
  - 檢查：`test_hooks.py` 全過（hook 的規則 16 在 commit 時也跑它），`check_ste.py --ste` 與 `check_parity.py` 給 PASS；結果寫進「7. 日誌」。
- ✅ Step 3 - `AGENTS-tmp.md` 寫出做法。
  - 「Work Branch and Commits」一段加三句，task、chore 的檢查指令旁加一句讀 working tree；`gen_config.py` 重寫 `AGENTS.md`；CHANGES.md 加一筆。
  - 檢查：`check_ste.py --ste` 不比改之前多 FAIL；結果寫進「7. 日誌」。
- ✅ Step 4 - 寫 memory feedback，並加進 MEMORY.md。
- ✅ Step 5 - 驗證並結案。
  - 做「5. 驗證」；[[Task 158]] 的清單與摘要表跟著改；結果寫進「5. 驗證」與「2. 結論」。

## 5. 驗證

- 一個沒看過本 task 的 subagent 只讀 AGENTS.md，答得出 commit 前不先跑 hook 的檢查、用 `commit_own.py` commit，以及被擋下後 index 是空的、改完再跑，而且照著做不會動到別的 session 的 index。
  - 結果：通過；subagent 只讀 AGENTS.md，兩題都答對，並引了 L109、L114 到 L118；`test_hooks.py` 56 個案例全過，其中一個是別的 session 中途 stage 的情況。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-29

#### 當天摘要

- 提出與照現況更新
  - Spike 261129.1 找到 AGENTS 答不出 commit 前怎麼跑 hook 的檢查；背景照 [[Task 158]] 的 Step 7、[[Task 158.13]] 的規則 16 與 [[Task 179]] 刪掉的規則 17 更新。
- 加第 5 種做法
  - 使用者問為何要試跑；真正的風險是被擋時留在共用 index 的檔，而 `commit_own.py` 的規則 5 已會清掉。
- Step 1：收集資料，問完 7 題
  - 表 2 是 hook 每條規則看的檔；使用者選第 5 種做法，補 `commit_own.py` 的空檔。
- Step 2 到 Step 4：`commit_own.py`、`AGENTS-tmp.md` 與 memory
  - `commit_own.py` 在 commit 前再比對 staged 的路徑；AGENTS 寫出做法；memory 加一份 feedback。
- Step 5：驗證並結案
  - 只讀 AGENTS.md 的 subagent 兩題都答對。

#### 當天成果

- 狀態：完成——agent 不試跑 hook 的檢查，一律用 `commit_own.py` commit；被擋時 index 是空的，`commit_own.py` 也不再 commit 別的 session 中途 stage 的檔。
- commit：`7cfd8c89`（提出）、`496901e1`、`45159f83`、`76aeaef6`、`25993801`（Step 1）、`f5905395`（Step 2）、`aa614e18`（Step 3），以及本次結案；從 `76aeaef6` 起都以 `commit_own.py` commit。
- 中文版：chinese run 261129.103 改 `commit_own-tw.md`，`check_parity.py` 與 `diff_md.py --verify` 0 failure。

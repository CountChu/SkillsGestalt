# Task 191 - hook 的測試太慢：commit 改到 hooks.py 時要等好幾分鐘

**Status**：
- 完成——一整次 `test_hooks.py` 從 426 秒變成 264 秒（junction 接 `.venv`、小的 tasks）；先跑過而且通過時，commit 的 rule 16 不再跑它（B），60 / 60 通過。

**Goal**：
- 改到 hook 或 `commit_own.py` 的 commit，不必等好幾分鐘。
  - `test_hooks.py` 檢查的範圍不變：每個 case 仍做一次真的 commit。
  - 自己已經跑過且通過時，不必在 commit 時再跑一次。

**Raised**：
- 2026-11-30，publish-gestalt 的 session commit Task 189 時，`commit_own.py` 跑很久；使用者問為什麼。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 189]] - hooks 規則 1：tasksDir 在 repository 外的 Forge 也能用 task N: commit | 它的 commit 改到 `hooks.py`，等了很久，因而找到本 task 的問題 |

## 1. 背景

- `commit_own.py` 呼叫 `git commit`，`pre-commit` 與 `commit-msg` 這兩個 hook 跑 `hooks.py`。
- commit 改到 `skill-groups/common/hooks/` 或 `commit_own.py` 時，rule 16（`tests_of()`、`rule16()`）跑 `test_hooks.py`。
- `test_hooks.py` 把整個 repository clone 到暫存目錄，跑約 55 個 `case()`。
  每個 case 先 `git reset --hard` 與 `git clean`，再做一次真的 `git commit`，所以每個 case 又跑一次完整的 hook。
- 大部分 case 以 `staged(T)` stage 一個 task 檔，所以 rule 10 每次都跑 `check_tasks.py`，檢查 `tasks/` 的所有 task 檔。
- 2026-11-30 那個 session 先自己跑了一次 `test_hooks.py`（20:29:36 開始，20:30:33 還在跑），之後 commit 時 rule 16 又跑一次。

### 白話說明

每次 commit 之前，git 會先跑一支檢查程式（hook），不過就不讓 commit。
改到這支檢查程式本身時，它還要跑自己的測試，確定沒有改壞。
這個測試會在一個複製出來的 repo 裡，真的做大約 55 次 commit；每一次 commit 又要把 273 個 task 檔全部檢查一遍，一次就要約 6.6 秒。
所以光是這個測試，就要好幾分鐘；如果自己先跑過一次，commit 時又跑一次，就要等兩倍。
一句話：改到 hook 的 commit 會很慢，是因為 hook 的測試做了 55 次真的 commit，而每次都檢查全部的 task 檔。

## 2. 結論

- 慢的原因：`test_hooks.py` 做約 55 次真的 commit，每次都跑完整的 hook（「收集的資料」）。
  - 測試 clone 的 hook 在 Windows 沒有用 `.venv`，走 pyenv-win 的 shim：每次 commit 多約 5 秒。
  - rule 10 的 `check_tasks.py` 每次檢查 workspace 的全部 task 檔，約 3 到 6 秒。
- 改了 `test_hooks.py` 的 `setup()`（Step 2、Step 3）：
  - symlink 失敗時，在 Windows 以 junction 接 `.venv`。
  - clone 裡放 3 個小的 task 檔與摘要表（`zz-tasks/`、`dashboard/zz-task-summary.md`），在 clone 的 `config.shared.yaml` 設 `tasksDir` 與 `taskSummary`，再以 `gen_config.py` 做出 `config.yaml` 與 `AGENTS.md`。
- 結果：一整次從 426 秒變成 264 秒，59 / 59 通過（表 1）。
- 使用者再選 B（Step 5）：`test_hooks.py` 全部通過時，把 key 寫進 git 目錄的 `test_hooks.pass`；commit 時 key 相同，rule 16 就不再跑它，印出 `[SKIP] rule 16`。
  key 是 HEAD，以及工作目錄裡 `hooks/` 與 `scripts/` 每個檔的內容，也就是 `test_hooks.py` 會複製進 clone 的東西。
  所以先跑一次測試再 commit，只要等一次；`hooks.md` 與中文版的規則 16 寫了這個例外。

**表 1：一整次 test_hooks.py 的時間**

| 版本 | 時間 | 結果 |
| --- | --- | --- |
| 改之前 | 426 秒 | 59 / 59（另一個 session 的實測） |
| junction 接 `.venv` | 306 秒 | 45 / 59，14 個是 Task 190 還沒 commit 造成的 |
| junction 與小的 tasks | 264 秒 | 59 / 59 |

- 剩下的時間：55 次 commit 的 hook 共 174 秒，每次約 3 秒；`reset` 共 28 秒（cProfile）。
  一次 hook 裡，`commit-msg` 的 rule 4（`check_change_tree.py`）1.2 秒最多，其他是每條規則啟動 python 與 git 的時間。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個檢查一次的時間（這台 Windows 電腦，從根目錄跑）。
- ✅ `test_hooks.py` 跑完一整次的時間，以及最花時間的部分。
- ✅ `check_tasks.py` 檢查 273 個檔為什麼要 6.6 秒：是哪一條規則花的時間。

### 收集的資料

**表 2：hook 的各個檢查一次的時間**

| 檢查 | 時間 |
| --- | --- |
| python 啟動 | 0.1 秒 |
| rule 6 `gen_config.py --check` | 0.8 秒 |
| rule 10 `check_tasks.py`（273 個 task 檔） | 6.6 秒 |
| rule 11 `check_chores.py` | 0.8 秒 |
| rule 14 `check_md_style.py --index` | 1.5 秒 |

- 推算：`test_hooks.py` 約 55 次 commit，每次 7 到 9 秒，加上 reset 與 clean，在 Windows 上要好幾分鐘。
- 一整次的實測：另一個 session 從 20:29:36 跑到 20:36:42，共 426 秒。
- 測試 clone 的 hook 沒有用 `.venv`：`setup()` 以 symlink 接 `.venv`，Windows 沒有 symlink 的權限（錯誤 1314），所以 hook 找 PATH 上的 `python3`，在這台是 pyenv-win 的 shim。

**表 3：hook 啟動 python 的時間**

| python | `-c "import yaml"` 的時間 |
| --- | --- |
| pyenv-win 的 `python3` shim | 1.4 秒 |
| `.venv\Scripts\python.exe` | 0.18 秒 |

- 每次 commit 有 `pre-commit` 與 `commit-msg` 兩個 hook，每個 hook 先以 `import yaml` 試 python，再 `exec` 它，所以啟動 4 次：走 shim 時每次 commit 多約 5 秒。
- `check_tasks.py` 以 cProfile 跑是 4.5 秒，分散在 `main()` 的很多 regex 上（例如 `renderings` 1.0 秒、`prose` 0.9 秒、`links_outside_code` 0.4 秒），沒有一個大頭；要快很多，只能少檢查一些檔。

### 要問使用者的問題

- ✅ 要用哪幾個做法（可以合用）：A。
  - `test_hooks.py` 改用只有兩三個 task 的小 repository，不 clone 整個 SkillsGestalt。
  - 加快 `check_tasks.py` 本身。
  - 同一個 tree 已經通過 `test_hooks.py` 時，rule 16 不再跑；例如記下通過時 `hooks/` 的 tree hash。

### 使用者的回答

- 使用者說「執行 task 191」：先做不改變測試範圍、也不必選擇的那一個，測試 clone 改用 junction 接 `.venv`（Step 2）。
- 問了三個做法之後，使用者選 A：`test_hooks.py` 用小的 tasks（Step 3）。
- A 做完之後，使用者選 B：先跑過而且通過時，rule 16 不再跑（Step 5）。

## 4. 要做的

- ✅ Step 1 - 量 `test_hooks.py` 一整次的時間，找出最花時間的部分：表 3 與 `收集的資料`。
- ✅ Step 2 - `test_hooks.py` 的 `setup()`：symlink 失敗時，在 Windows 以 `_winapi.CreateJunction` 接 `.venv`；改完量一次是 306 秒（原本 426 秒）。
  - 先在 scratchpad 確認：junction 不需要權限，`shutil.rmtree` 刪掉它所在的目錄時，不會刪到 junction 指向的目錄。
  - 這次有 14 個 case FAIL，和本 task 無關：測試把工作目錄的 script 複製進 clone，其中有 Task 190 還沒 commit 的 `check_tasks.py`，它要求圖例有「⏸ 等待中」，但 clone 的摘要表是已 commit 的版本。
    Task 189、190 commit 之後要再跑一次，確認 59 / 59。
- ✅ Step 3 - 使用者選 A：`test_hooks.py` 的 clone 用 3 個小的 task 檔與摘要表，格式和 `test_check_tasks.py` 的 `base()` 一樣。
  - 不 clone 一個新的小 repository：rule 6、8、12、13、15 等的 case 要用 workspace 的規則、chore、twin 與 skill。
  - workspace 的 `tasks/` 留在 clone 裡：chore 檔裡的 `[[Task N]]` 要找得到檔，否則 rule 11 的 case 會 FAIL。
  - 摘要表加一行說明的句子：`commit_own 3` 的 case 改它來試 `--edits`。
  - 一整次 264 秒，59 / 59 通過。
- ✅ Step 4 - Task 189、190 commit 之後，跑 `test_hooks.py` 確認全部通過，再以 `commit_own.py` commit 本 task。
- ✅ Step 5 - 使用者選 B：`hooks.py` 加 `hooks_test_key()`、`pass_path()` 與 `hooks_test_passed()`，rule 16 在 key 相同時跳過 `test_hooks.py`；`test_hooks.py` 在開始時算 key，全部通過才寫進 `test_hooks.pass`。
  - `test_hooks.py` 加一個 case：在 clone 改 `pre-commit`，寫入 clone 的 key，再 commit：commit 成功，印出 `[SKIP] rule 16`。
  - `hooks.md` 規則 16 的例外、結果與對的例子跟著改；中文版經 chinese 的 run 261130.7 改，parity 與 `--verify` 0 failure。
  - 一整次 264 秒，60 / 60 通過；commit 時 rule 16 印出 `[SKIP]`，不再跑測試。

## 5. 驗證

- `test_hooks.py` 的 case 數與結果和改之前一樣，全部通過。
- 改到 `hooks.py` 的一個 commit，`commit_own.py` 的時間比改之前短很多；寫下改前改後的時間。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-30

#### 當天摘要

- 找出慢的原因
  - 使用者問 publish-gestalt 的 session 的 `commit_own.py` 為什麼跑很久；那次 commit 改到 `hooks.py`，rule 16 跑 `test_hooks.py`。
  - 量了一整次（426 秒）、每個檢查一次的時間、python 的啟動與 `check_tasks.py` 的 profile（表 1–3）。
- 加快 `test_hooks.py`
  - 測試 clone 在 Windows 以 junction 接 `.venv`：306 秒。
  - 使用者選 A：clone 用 3 個小的 task 檔與摘要表：264 秒，59 / 59 通過。
- 先跑過就不再跑
  - 使用者選 B：`test_hooks.py` 通過時寫 key 到 `test_hooks.pass`，rule 16 在 key 相同時跳過，印出 `[SKIP] rule 16`。
  - `hooks.md` 與中文版（chinese 的 run 261130.7）、`test_hooks.py` 的新 case 一起改；60 / 60 通過。

#### 當天成果

- 狀態：完成——一整次 `test_hooks.py` 從 426 秒變成 264 秒（junction 接 `.venv`、小的 tasks）；先跑過而且通過時，commit 的 rule 16 不再跑它（B），60 / 60 通過。
- commit `3aa9dc7`：junction 與小的 tasks。
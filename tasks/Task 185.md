# Task 185 - hooks.py 在 Windows 讀不出檢查程式的 UTF-8 輸出

**Status**：
- 完成——`hooks.py` 以 UTF-8 讀檢查程式的輸出；`check_tasks.py` 的規則 10 不檢查連進 snapshot 不包含、本機也沒有的 path 的 link；`test_hooks.py`、`test_check_tasks.py` 與 `test_new_task.py` 在 Windows 與 macOS 都能跑，而且都通過。

**Goal**：
- 在 Windows 上沒設 `PYTHONUTF8` 時，`commit_own.py` 也能 commit，hook 照常檢查。
  - 從公開 repository clone 的 workspace，例如 `countdell`，hook 的檢查與規則 16 的 test 也都通過；macOS 上的結果不變。

**Raised**：
- 2026-11-30，Windows 上沒設 PYTHONUTF8 時，hooks.py 以 cp1252 讀檢查程式的中文輸出，r.stdout 是 None，每個 commit 都失敗

**Depends on**：
- —

**Related**：
- —

## 1. 背景

- `countdell` 在 2026-11-30 做 [[pull-gestalt]]，`gen_config.py` 設了 `core.hooksPath`；第一次以 `commit_own.py` commit 時，`hooks.py` 的 `run_check` 以 `AttributeError: 'NoneType' object has no attribute 'splitlines'` 結束。
- 原因：檢查程式以 UTF-8 印出中文，`hooks.py` 以 `text=True` 讀它而沒有指定編碼，Windows 上用的是 cp1252；解不開時 `subprocess.run` 給的 `stdout` 是 `None`。
- 要 commit 這個修正，規則 16 要 `test_hooks.py` 通過；但它在 Windows 上跑不起來，`countdell` 也缺 snapshot 不包含的 `skill-groups/archived/` 與 `skill-groups/external/`，規則 10 有 10 個 case 失敗。

## 2. 結論

- `hooks.py` 讀檢查程式輸出的 5 處都指定 `encoding='utf-8', errors='replace'`，和同一檔裡另外 3 處相同；規則 6 的訊息用 `/`，和 `hooks.md` 寫的相同。
- `check_tasks.py` 的規則 10 有新的例外：snapshot 不包含的 path，本機沒有它時，連進去的相對路徑 link 不算壞；path 的清單取自 `publish_snapshot.py`，所以 Forge 的 `publish:` 也算數。
- test 在 Windows 也能跑：連不了 `.venv` 就不連，`PY` 用存在的 Python，寫檔用 LF，刪不掉唯讀的 git 物件就略過；`new_task.py` 印出的 path 用 `/`。

**表 1：Windows 上沒設 PYTHONUTF8 時 test 的結果**

| Test | 修之前 | 修之後 |
| --- | --- | --- |
| `test_hooks.py` | 跑不起來 | 57 / 57 |
| `test_check_tasks.py` | 刪暫存目錄時結束 | 48 / 48 |
| `test_new_task.py` | 5 / 7 | 7 / 7 |

## 3. 規劃

—

## 4. 要做的

- ✅ Step 1 - `hooks.py` 以 UTF-8 讀檢查程式的輸出。
- ✅ Step 2 - `check_tasks.py` 的規則 10 加上 snapshot 不包含的 path 的例外，`check_tasks.md` 與 twin 跟著改，`test_check_tasks.py` 加 2 個 case。
- ✅ Step 3 - `test_hooks.py`、`test_check_tasks.py`、`test_new_task.py` 與 `new_task.py` 在 Windows 也能跑。

## 5. 驗證

- Windows 上沒設 `PYTHONUTF8` 與 `PYTHONIOENCODING`：`test_hooks.py` 57 個 case、`test_check_tasks.py` 48 個 case、`test_new_task.py` 7 個 case 都通過。
- 以舊的 `hooks.py` 跑 `test_hooks.py` 是 35 / 57，換成新的是 40 / 57（那時規則 10 與 Windows 的其他問題還沒修），多通過的 5 個都是檢查程式印中文的 case。
- `countdell` 的 `check_tasks.py` 不再報 [[Task 159]] 與 [[Task 163]] 連到 `skill-groups/archived/` 與 `skill-groups/external/` 的 link。
- `check_tasks-tw.md` 經 chinese 的 run 261130.1，parity 與 `--verify` 0 failure。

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

- 找原因
  - `countdell` 第一次以 `commit_own.py` commit 就被 `hooks.py` 擋下；以 `PYTHONUTF8=1` 先 commit 了 pull 的紀錄。
- 修 hook 與 test
  - `hooks.py` 的 5 處加上 UTF-8；使用者要在 `countdell` 上改並 commit，也要顧到 macOS。
  - 規則 16 要 test 通過，所以 `check_tasks.py` 的規則 10 加上 snapshot 不包含的 path 的例外，test 也改成在 Windows 能跑。

#### 當天成果

- 狀態：完成——`hooks.py` 以 UTF-8 讀檢查程式的輸出；`check_tasks.py` 的規則 10 不檢查連進 snapshot 不包含、本機也沒有的 path 的 link；`test_hooks.py`、`test_check_tasks.py` 與 `test_new_task.py` 在 Windows 與 macOS 都能跑，而且都通過。

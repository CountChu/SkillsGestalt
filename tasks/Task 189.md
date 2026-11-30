# Task 189 - hooks 規則 1：tasksDir 在 repository 外的 Forge 也能用 task N: commit

**Status**：
- 完成——hook 的規則 1 讀 `config.yaml` 的 `tasksDir`；`tasksDir` 在 repository 外時，只要求 `<tasksDir>/Task N.md` 存在；`test_hooks.py` 59 / 59 通過，那個 Forge 的 `task 35: ` 不再被擋。

**Goal**：
- task 放在 workspace 外面（例如 Obsidian vault）的 Forge，也能用 `task N: ` commit。
  - `tasksDir` 在 repository 裡時，規則 1 照舊要求 task 檔在 index 裡。
  - `tasksDir` 在 repository 外時，規則 1 只要求 `<tasksDir>/Task N.md` 存在。

**Raised**：
- 2026-11-30，一個 Forge 的 tasksDir 在 Obsidian vault，hooks.py 的規則 1 只找 tasks/Task N.md 在不在 index，所以它每個 task N: 的 commit 都被擋。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 185]] - hooks.py 在 Windows 讀不出檢查程式的 UTF-8 輸出 | 同一天那個 Forge 裝上 hook 之後找到的另一個 hook 問題 |

## 1. 背景

- 一個 Forge 在 2026-11-30 做 follow-gestalt，`core.hooksPath` 才指向 SkillsGestalt 的 hook。
- 那個 Forge 的 task 不在 repository 的 `tasks/`，而在 Obsidian vault：`config.shared.yaml` 的 `tasksDir` 是 `{OBSIDIAN}/<vault>/tasks`。
- 以 `task 35: …` commit 它的一個檔時，hook 給 `[FAIL] rule 1: commit message L1 - tasks/Task 35.md is not in the index`。
- 原因：`hooks.py` 的 `rule1()` 把 task 檔寫死成 `tasks/Task N.md`，以 `git cat-file -e` 找它在不在 index，不讀 `tasksDir`；同一檔的規則 10 已以 `inside()` 讀 `tasksDir`，在 repository 外時跳過。
- chore 有「別的 agency 的 chore」這個例外，所以 `chore follow-gestalt:` 能過；task 沒有例外，所以那個 Forge 每個 `task N: ` 的 commit 都被擋。
- 使用者選修 SkillsGestalt 的 hook，不用 `--no-verify`。

## 2. 結論

- `hooks.py` 新的 `task_subject()` 處理 task 的 subject：`tasksDir` 在 repository 裡時，`<tasksDir>/Task N.md` 要在 index 裡；在 repository 外時，這個檔要存在。
- 在 repository 外時 FAIL 的訊息是 `[FAIL] rule 1: commit message L1 - <tasksDir>/Task N.md does not exist: give a task or a chore that has a file`。
- `hooks.md` 與中文版的規則 1 寫了這個例外、新的 Correct 與 Incorrect 例子和訊息；`CHANGES.md` 加一筆：Forge 不用做事。

## 3. 規劃

—

## 4. 要做的

- ✅ Step 1 - `hooks.py` 的規則 1 讀 `tasksDir`，在 repository 外時只要求 task 檔存在。
- ✅ Step 2 - `hooks.md` 的規則 1 寫這個例外；中文版經 chinese 的 run 261130.4 一起改。
- ✅ Step 3 - `test_hooks.py` 加 2 個 case：`tasksDir` 在 repository 外，task 檔存在與不存在。
- ✅ Step 4 - `CHANGES.md` 加一筆。

## 5. 驗證

- `test_hooks.py`：59 / 59 通過，含新的 `hooks 1 correct: a task of a tasksDir outside the repository` 與 `hooks 1 incorrect: a task of a tasksDir outside the repository, with no file`。
- 在那個 Forge 以它的 `config.yaml` 呼叫 `rule1()`：`task 35: ...` 是 0 個 FAIL；`task 99999: x` 給 `<tasksDir>/Task 99999.md does not exist`。
- `hooks-tw.md` 經 chinese 的 run 261130.4，parity 與 `--verify` 0 failure。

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

- 修 hook 的規則 1
  - 那個 Forge 的 session 以 `task 35: ` commit 被擋，開了這個 task，在 SkillsGestalt 修。
  - `rule1()` 的 task 部分移到 `task_subject()`，以 `inside()` 判斷 `tasksDir` 在不在 repository 裡。
  - `hooks.md`、中文版、`test_hooks.py` 與 `CHANGES.md` 跟著改。

#### 當天成果

- 狀態：完成——hook 的規則 1 讀 `config.yaml` 的 `tasksDir`；`tasksDir` 在 repository 外時，只要求 `<tasksDir>/Task N.md` 存在；`test_hooks.py` 59 / 59 通過，那個 Forge 的 `task 35: ` 不再被擋。

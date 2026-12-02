# Task 205 - 修正建 InvestTrade 時找到的兩個 Forge setup 缺陷：commit_own.py 不能做第一個 commit，Task-1-tmp.md 缺白話說明

**Status**：
- 完成——`commit_own.py` 能在沒有 commit 的 repository 做第一個 commit（只收 `--file`），`Task-1-tmp.md` 有白話說明；新的 Forge 照 forge-setup.md 做完 step 9，不必有例外。

**Goal**：
- 下一個 Forge 照 forge-setup.md 建立時，每一步都照規則做，不必用 `git commit`，也不必手寫白話說明。
  - `commit_own.py` 在沒有 HEAD 的 repository 做第一個 commit：每個 path 都是新的，只收 `--file`，拒絕 `--edits`，HEAD 的檢查也照樣做。
  - `Task-1-tmp.md` 的 `## 1. 背景` 以 `### 白話說明` 結束，`setup_forge.py` 一跑完，step 6 的 `check_tasks.py` 就是 PASS。

**Raised**：
- 2026-12-02，2026-12-02 InvestForge 的 Task 52 用 setup_forge.py 建 InvestTrade：第一個 commit 只能用 git commit，Task 1 要手寫白話說明才通過 check_tasks.py 規則 30

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 187]] - 統一 workspace 的換行：存檔與 script 寫檔都用 LF | 它加了 `test_setup_forge.py`；本 task 改了 `setup_forge.py` 印出的 step 9，那個測試仍然通過。 |

## 1. 背景

- InvestForge 的 Task 52 用 `setup_forge.py --work-branch m1 --remote ...` 建了新的 Forge InvestTrade。
- 它的第一個 commit `8c0d3c4` 經使用者同意，用了一次 `git add` 與 `git commit`：`commit_own.py` 先跑 `git rev-parse HEAD`，沒有 HEAD 時以規則 5 停下。
- InvestTrade 的 Task 1 要手寫 `### 白話說明`：`Task-1-tmp.md` 沒有這一節，`check_tasks.py` 規則 30 FAIL，`setup_forge.py` 的 step 6 檢查也 FAIL。

### 白話說明

建新的 Forge 時，有兩個地方跟規則對不上，只好破例。
一是共用的 commit 程式不能做 repository 的第一個 commit，只好直接用 git；二是 Task 1 的 template 少了一段白話說明，檢查一跑就失敗。
這個 task 修好這兩處，並在暫存目錄建一個新的 Forge 實際走一次。
一句話：讓下一個 Forge 照 forge-setup.md 建立時不必破例。

## 2. 結論

- `commit_own.py` 用 `rev-parse --verify --quiet HEAD` 讀 HEAD，沒有 commit 時是 None：`--edits` 以規則 3 停下，`--file` 照常 commit，commit 之前出現 HEAD 時以規則 5 停下。
- `commit_own.md` 的規則 3 與規則 5 各加一句，沒有新的規則編號；`test_hooks.py` 加 3 個 case，原本 2 個 case 的 monkeypatch 改成也認得 `rev-parse --verify --quiet HEAD`。
- forge-setup.md 的 step 9 與 `setup_forge.py` 印出的 step 9 都說用 `commit_own.py`、每個檔用 `--file`；`--file` 不收目錄，所以 forge-setup.md 也給列出檔的指令。
- `Task-1-tmp.md` 的白話說明是通用的 Forge 文字，最後一行以「一句話：」開始。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `commit_own.py` 在沒有 HEAD 時哪幾行會失敗，git 的 `diff --cached`、`symbolic-ref` 與 `reset` 在沒有 HEAD 時能不能用。
- ✅ `check_tasks.py` 規則 30 的條件。

### 收集的資料

- 只有 `rev-parse HEAD` 會失敗；git 2.50 在沒有 HEAD 時，`diff --cached`、`symbolic-ref --short HEAD`、`update-index --cacheinfo` 與 `reset -q -- <path>` 都正常。
- 規則 30：尚未完成的 task，`## 1. 背景` 最後一個 `###` 是 `### 白話說明`，它的最後一行以「一句話」開始。

### 要問使用者的問題

- ✅ `commit_own.md` 怎麼寫這個情況。
- ✅ 測試放哪裡。
- ✅ `setup_forge.py` 印出的 step 9 要不要也改。
- ✅ 白話說明寫什麼。
- ✅ `CHANGES.md` 要不要加一條。
- ✅ 一個 task 還是兩個，commit 幾次。

### 使用者的回答

- 擴充規則 3 與規則 5，不加新的規則。
- 測試加在 `hooks/test_hooks.py`，在原本 commit_own 的 case 旁邊。
- `setup_forge.py` 印出的 step 9 也改。
- 白話說明用通用的 Forge 文字。
- `CHANGES.md` 加一條。
- 一個 task，一個 commit。

## 4. 要做的

- ✅ Step 1 - 改 `commit_own.py`、`commit_own.md` 與中文版，`test_hooks.py` 加 case。
- ✅ Step 2 - 改 forge-setup.md 的 step 9 與中文版，以及 `setup_forge.py` 印出的 step 9。
- ✅ Step 3 - `Task-1-tmp.md` 加白話說明。
- ✅ Step 4 - 在暫存目錄建新的 Forge，驗證 step 6 與 step 9；`CHANGES.md` 加一條，commit。

## 5. 驗證

- `test_hooks.py`：66 of 66 cases passed，其中 3 個是新的第一個 commit 的 case。
- `test_setup_forge.py`：6 of 6 cases passed。
- 在暫存目錄跑 `setup_forge.py --work-branch m1`，寫 `AGENTS.shared.md` 後再跑一次：step 1 到 step 8 的檢查都是 PASS，step 6 的 `check_tasks.py` 也是 PASS。
- 在同一個 Forge 用 `commit_own.py` 與 40 個 `--file` 做第一個 commit，git hooks 都通過，之後 `git status` 沒有任何變動。
- chinese run 261202.7 與 261202.8 的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 第一個 commit 的做法已寫在 `commit_own.md` 與 forge-setup.md，不必另寫 topic。

## 7. 日誌

### 2026-12-02

#### 當天摘要

- 開 task 與問題
  - InvestForge 的 Task 52 的 session 開了這個 side session；使用者分兩輪答了 6 題。
- 改 commit_own.py
  - 沒有 HEAD 時，`--edits` 以規則 3 停下，`--file` 照常 commit；`test_hooks.py` 66 of 66 cases passed。
- 改 forge-setup.md、setup_forge.py 與 Task-1-tmp.md
  - step 9 改成用 `commit_own.py`；`Task-1-tmp.md` 加白話說明。
  - 在暫存目錄建的 TestForge：step 6 是 PASS，第一個 commit 用 `commit_own.py` 完成。

#### 當天成果

- 狀態：完成——`commit_own.py` 能在沒有 commit 的 repository 做第一個 commit（只收 `--file`），`Task-1-tmp.md` 有白話說明；新的 Forge 照 forge-setup.md 做完 step 9，不必有例外。
- 改了 `commit_own.py`、`commit_own.md` 與中文版、`test_hooks.py`、forge-setup.md 與中文版、`setup_forge.py`、`Task-1-tmp.md` 與 `CHANGES.md`。

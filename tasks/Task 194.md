# Task 194 - hook 的規則 4 只查這次 stage 的 README，從 index 讀

**Status**：
- 完成——`check_change_tree.py` 的新規則 6：只為 commit 改到的 skill 的 change tree 寫出規則 2、3 的 FAIL，並從 index 讀檔；working tree 裡別的 session 沒 stage 的 README 不再擋下 commit。

**Goal**：
- 幾個 session 共用一個 checkout 時，一個 session 沒完成的 README 不擋下其他 session 的 commit。
  - hook 只檢查這次 commit stage 的 README，以及 stage 的檔所屬 skill 的 README。
  - 檔的內容從 index 讀，不從 working tree 讀，與 `commit_own.md` 說的 hook 只查 stage 的檔一致。
  - stage 的 README 有錯時，照樣擋下。

**Raised**：
- 2026-12-01，一個 Forge 的三個 session 平行改 skill：一個 session 寫了 README 卻還沒 commit 它列出的 README-tw.md，其他 session 的 commit 都被 check_change_tree.py 規則 3 擋下，因為它讀整個 working tree 的每個 README

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 193]] - Forge 用 archiveDirs 宣告封存資料夾，hook 規則 13、14、15 不檢查 | 也是同一個 Forge 提出、縮小 hook 檢查範圍的修正。 |
| [[Task 191]] - hook 的測試太慢：commit 改到 hooks.py 時要等好幾分鐘 | 這個 task 改 `test_hooks.py`，commit 時規則 16 跑它。 |

## 1. 背景

- 那個 Forge 的 Task 37 Step 6 分三組、在三個 session 平行改 29 個 skill，三個 session 共用同一個 checkout。
- `commit-msg` 的 hook 以規則 4 執行 `check_change_tree.py --message`；它讀 `skillGroups` 裡每個 skill 的 `README.md`，而且從 working tree 讀，規則 3 用 `Path.exists()` 查每個 `⇄` 的檔。
- 一個 session 寫了新的 `README.md`、它列出的 `README-tw.md` 還沒寫或還沒 commit 時，其他 session 的 commit 都被規則 3 擋下，只能寫迴圈一直重試。
- 這是 commit-msg 的 hook；pre-commit 的規則 12 經 `run_skill_checks.py` 以 `--files` 跑它，只在 commit 改到 skill 時。

### 白話說明

每次把改動存進 repository（commit）前，有個自動檢查會看每個工具說明檔裡列出的「一起改的檔」是不是都存在。
以前它看的是整個資料夾當下的樣子，所以別人還在寫、還沒存進來的說明檔，也會讓你的 commit 失敗。
現在它只看這次要存進去的內容，以及和這次改動有關的說明檔。
一句話：別人沒寫完的檔，不再擋下你的 commit。

## 2. 結論

- `check_change_tree.py` 新的規則 6：
  - 規則 2、3 只為 commit 改到的 skill（改了它的 `README.md` 或它目錄裡的別的檔）的 change tree 寫出 FAIL。
  - 一個 tree 寫出的檔被這次 commit 刪掉時，規則 3 也 FAIL，所以刪檔不會讓別的 skill 的 tree 悄悄壞掉。
  - 沒有 `--files` 時從 index 讀檔，`--commit` 時從那個 commit 讀；`--files` 照舊讀 working tree。
  - repository 外的檔（Forge 的 `common`）從磁碟讀。
- 規則 1（WARN）照舊用所有讀到的 tree；沒進 index 的 README 不讀。
- `check_change_tree.md`、`hooks.md` 與中文版（chinese 的 run `261201.1`、`261201.2`），`CHANGES.md` 寫了 Forge 不必做事。

## 3. 規劃

### 要收集的資料

- ✅ hook 在哪裡跑 `check_change_tree.py`，它怎麼讀檔。

### 收集的資料

- 只在 `hooks.py` 的 `rule4`（commit-msg）以 `--message` 跑；`AGENTS.md` 說的「規則 4」與回報說的 commit-msg 是同一處。
- 那個 Forge 的 `skillGroups.common` 在 repository 外，index 沒有那些檔，所以 repository 外的檔要從磁碟讀。

### 要問使用者的問題

- ✅ 範圍：照提出的 session 給的範圍，另外加上「commit 刪掉的檔」，這只會更嚴，不必問。

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - `check_change_tree.py` 加 `Source`（working tree、index 或 commit）與規則 6 的範圍；`test_check_change_tree.py` 加 5 個 case。
- ✅ Step 2 - `test_hooks.py` 加 2 個 case：沒 stage、沒完成的 README 不擋下；stage 的 README 寫出只在 working tree 的檔時擋下。
- ✅ Step 3 - `check_change_tree.md`、`hooks.md` 與中文版，`CHANGES.md`。

## 5. 驗證

- `test_check_change_tree.py` 23 個 case 全部 PASS；新的 5 個 case 拿舊的 script 跑，有 4 個 FAIL。
- `test_hooks.py` 全部 PASS。
- 在那個 Forge 以 index 讀與以 working tree 讀，都讀到 42 個 change tree、0 個 FAIL。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-01

#### 當天摘要

- 規則 6
  - 由那個 Forge 的 session 開的 task；`check_change_tree.py` 改成從 index 讀檔，只檢查 commit 改到的 skill 的 tree。
  - 改 `check_change_tree.py`、兩份 test、兩份 rule doc 與中文版、`CHANGES.md`。

#### 當天成果

- 狀態：完成——`check_change_tree.py` 的新規則 6：只為 commit 改到的 skill 的 change tree 寫出規則 2、3 的 FAIL，並從 index 讀檔；working tree 裡別的 session 沒 stage 的 README 不再擋下 commit。

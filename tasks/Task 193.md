# Task 193 - Forge 用 archiveDirs 宣告封存資料夾，hook 規則 13、14、15 不檢查

**Status**：
- 完成——`config.yaml` 的 `archiveDirs` 給出的目錄裡的檔，hook 的規則 13、14、15 不檢查；Forge 照 `CHANGES.md` 設定。

**Goal**：
- Forge 可以宣告封存的資料夾，搬進封存或改到那裡的檔的 commit 不必用 `--no-verify`。
  - 規則 14（md-style）與規則 15（twin 的逐行比對）不檢查那裡的檔。
  - 規則 13（twin 要有 chinese 的 run）也不檢查那裡的 twin。

**Raised**：
- 2026-11-30，一個 Forge 把 skill 搬進封存的 .github/dedi-arc/ 時，規則 13、14、15 擋下原本就不合新規則、以後也不會再用的檔，只能用 --no-verify 送出（那個 Forge 的 commit dd4e229f64）。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 191]] - hook 的測試太慢：commit 改到 hooks.py 時要等好幾分鐘 | 這個 task 改 `hooks.py`，commit 時規則 16 跑 `test_hooks.py`。 |

## 1. 背景

- 那個 Forge 的 Task 37.2 把不用的 skill 搬到封存的 `.github/dedi-arc/skills/`；那裡不在 `skillGroups`，裡面的 skill 不能執行。
- 搬 `dedi-apps` 的 commit 被 hook 擋了兩次：規則 13 要 11 個 `-tw.md` 有 chinese 的 run，加了 `No chinese run:` 才過；規則 15 的 7 對中文版原本就和英文版對不起來，沒有例外可用。
- 最後那次 commit 用 `--no-verify` 送出。
- `hooks.md` 規則 14 的例外只寫死 `skill-groups/external/` 與 `skill-groups/archived/`，在 `check_md_style.py` 的 `SKIP`；規則 13、15 沒有這種例外。

### 白話說明

git hook 是每次把改動存進 repository（commit）前自動做的檢查，例如檢查文件格式、中英文版有沒有對齊。
有些 Forge 會把不再用的工具搬到一個「封存」資料夾，這些舊檔本來就不合新的格式規定，也不會再改。
以前一搬就被檢查擋下，只好跳過所有檢查；現在 Forge 可以在設定檔列出封存資料夾，檢查就略過那裡。
一句話：讓設定檔列出的封存資料夾不再被格式與中文版檢查擋下。

## 2. 結論

- `config.yaml` 有新的清單 `archiveDirs`，路徑從 workspace 的根目錄算起，例如 `archiveDirs: [.github/dedi-arc]`。
- `hooks.py`：規則 13 與 15 略過 `archiveDirs` 底下的檔；規則 14 以 `--skip <dir>` 交給 `check_md_style.py`。
- `check_md_style.py` 多了 `--skip DIR`，可以給多次；原本的 `SKIP` 照舊。
- `hooks.md`、`md-style.md` 與兩份中文版寫了例外與例子；`config-forge-tmp.yaml` 有註解的範例；`CHANGES.md` 寫了 Forge 要做的事。
- 那個 Forge 在下次 follow-gestalt 時在 `config.shared.yaml` 設 `archiveDirs: [.github/dedi-arc]`，再跑 `gen_config.py`。

## 3. 規劃

### 要收集的資料

- ✅ 規則 13、14、15 在 `hooks.py` 與 `check_md_style.py` 的例外寫在哪裡。

### 收集的資料

- 規則 14 的例外在 `check_md_style.py` 的 `SKIP`，hook 只跑 `check_md_style.py --index`，所以要加一個參數讓 hook 傳目錄進去。
- 規則 13、15 在 `hooks.py` 的 commit-msg 部分；規則 14 在 pre-commit，FAIL 時 commit-msg 不會跑。

### 要問使用者的問題

- ✅ 設定的名稱與形狀。
- ✅ 規則 13 要不要也略過。

### 使用者的回答

- 用清單 `archiveDirs`。
- 規則 13 也略過。

## 4. 要做的

- ✅ Step 1 - `check_md_style.py` 加 `--skip DIR`，`test_check_md_style.py` 加 2 個 case。
- ✅ Step 2 - `hooks.py` 的規則 13、14、15 讀 `archiveDirs`，`test_hooks.py` 加 3 個 case。
- ✅ Step 3 - `hooks.md`、`md-style.md` 與中文版（chinese 的 run `261130.8`、`261130.9`），`config-forge-tmp.yaml`，`CHANGES.md`。

## 5. 驗證

- `test_check_md_style.py` 與 `test_hooks.py` 全部 PASS。
- `test_hooks.py` 的 case：`archiveDirs` 給出 `zz-arc` 時，一行兩句的英文檔與對不起來的 twin 照樣 commit；不給時，規則 14 擋下，或規則 13、15 擋下。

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

- archiveDirs
  - 由那個 Forge 的 session 開的 task；使用者選了清單 `archiveDirs`，規則 13 也略過。
  - 改 `check_md_style.py`、`hooks.py`、兩份 test、兩份 rule doc 與中文版、`config-forge-tmp.yaml`、`CHANGES.md`。

#### 當天成果

- 狀態：完成——`config.yaml` 的 `archiveDirs` 給出的目錄裡的檔，hook 的規則 13、14、15 不檢查；Forge 照 `CHANGES.md` 設定。

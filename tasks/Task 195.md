# Task 195 - noteDir：Forge 用 config 覆寫 write-note 與 write-note-new-files 的 daily note 目錄

**Status**：
- 完成——`config.yaml` 的 `noteDir` 給出 daily note 的目錄，write-note、write-note-new-files 與 ask-note 都從它找；Forge 照 `CHANGES.md` 設定。

**Goal**：
- Forge 可以用 `config.yaml` 指定 daily note 的目錄，共用的 skill 都寫到同一個地方。
  - write-note 與 write-note-new-files 寫到 `noteDir`，沒設時照舊寫到 `{llmWikiDir}/write-note`。
  - daily note 不在 LLM wiki 時，它連到 wiki 檔的連結仍然能開。

**Raised**：
- 2026-12-01，一個 Forge 的 Task 39 要把 daily note 搬到 report/write-note，但共用的 write-note 與 write-note-new-files 寫死 {llmWikiDir}/write-note，同一天的 note 會分在兩個地方

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 193]] - Forge 用 archiveDirs 宣告封存資料夾，hook 規則 13、14、15 不檢查 | 同一種 Forge 設定：`config-forge-tmp.yaml` 的註解範例與 `CHANGES.md` 的寫法照它。 |
| [[Task 189]] - hooks 規則 1：tasksDir 在 repository 外的 Forge 也能用 task N: commit | 同一種 Forge 設定：從 `config.yaml` 讀目錄，不寫死。 |

## 1. 背景

- 那個 Forge 的 Task 37 把 skill 的 MD report、task 與 dashboard 搬進自己的根目錄，根目錄也是 Obsidian vault；原本的 vault 成為共用的 LLM wiki（`llmWikiDir`）。
- 那個 Forge 的 Task 39 要把 125 份 daily note 搬到 `report/write-note/`，因為 daily note 是其他 skill 讀來產生 MD report 的中間產物，不是 LLM wiki 的知識。
- 共用的 write-note 與 write-note-new-files 寫死 `{llmWikiDir}\write-note\note-{yyMMdd}-{day}.md`，所以同一天的 note 會分在兩個地方。
- write-note 的連結規則假設 daily note 在 wiki 裡：`>Note:` 用相對路徑 `../topics/<file>.md`，`Note:` 用 vault 根目錄的路徑 `/<dir>/<name>.md`，write-note-new-files 用 `[[basename]]`；這三種都不能跨 vault。

### 白話說明

daily note 是每天記事的檔，有好幾個工具會寫它、讀它。
以前這些工具都把它放在共用知識庫的固定資料夾，有的團隊想把它放在自己的專案裡。
現在設定檔可以指定這個資料夾，工具都照設定去找；放到知識庫以外時，連到知識庫的連結改用 Obsidian 能跨庫開啟的連結。
一句話：設定檔多一個 `noteDir`，讓 daily note 可以放在知識庫以外。

## 2. 結論

- `config.yaml` 有新的 key `noteDir`，路徑從 workspace 的根目錄算起；沒設時是 `{llmWikiDir}/write-note`。
- write-note 與 write-note-new-files 寫到 `{noteDir}`；ask-note 的 prompt 沒給目錄時讀 `{noteDir}`。
- write-note 的 `gate.py` 讀 `noteDir`：規則 1 印出 notes directory，規則 2 先在 notes directory 找 referenced note，再找 wiki；wiki 外的筆記印絕對路徑。
- daily note 不在 `{llmWikiDir}` 時，它的連結是 **Cross-vault link**：`obsidian_link.py <path> --md --text <name>` 印出的 `obsidian://` 連結；在 `{llmWikiDir}` 時，連結照舊。
- `config-forge-tmp.yaml` 有註解的範例；`CHANGES.md` 寫了 Forge 要做的事。
- 那個 Forge 在它的 Task 39 照 `CHANGES.md` 設 `noteDir: report/write-note`。

## 3. 規劃

### 要收集的資料

- ✅ 寫死 `{llmWikiDir}\write-note` 的地方。
- ✅ `obsidian_link.py` 怎麼找 vault。

### 收集的資料

- write-note 的 `SKILL.md`、`README.md`、`gate.py`、`gate.md` 與中文版；write-note-new-files 的 `SKILL.md` 與 `README.md`；ask-note 的預設目錄 `write-note`。
- imp-app 的 `README.md` 寫 `reads wiki/write-note/: each referenced note`，但它的 `SKILL.md` 從整個 `llmWikiDir` 讀 referenced note，不是 daily note，所以不改。
- `obsidian_link.py` 從檔往上找含有 `.obsidian` 的目錄當 vault，所以 daily note 在別的 vault 時，連到 wiki 檔的 `obsidian://` 連結也能開。

### 要問使用者的問題

- ✅ key 的名稱與預設值。
- ✅ daily note 不在 wiki 時，連到 wiki 檔的連結怎麼寫。

### 使用者的回答

- key 用 `noteDir`，預設 `{llmWikiDir}/write-note`。
- 不同 vault 時用 `obsidian_link.py` 算的 `obsidian://` 連結；同一個 vault 時照舊。

## 4. 要做的

- ✅ Step 1 - `gate.py` 讀 `noteDir`，`test_gate.py` 加 3 個 case；`gate.md` 與中文版（chinese 的 run `261201.3`）。
- ✅ Step 2 - write-note、write-note-new-files 的 `SKILL.md` 與 `README.md` 從 `{noteDir}` 找 daily note，加 **Cross-vault link**。
- ✅ Step 3 - ask-note 的預設目錄改成 `{noteDir}`。
- ✅ Step 4 - `config-forge-tmp.yaml` 的註解範例、`CHANGES.md`。

## 5. 驗證

- `test_gate.py` 11 個 case 全部 PASS：沒有 `noteDir` 時 notes directory 是 `<wiki>/write-note`；有 `noteDir: report/write-note` 時是 `<ws>/report/write-note`，referenced note 先在那裡找到。
- `run_skill_checks.py` 對 write-note、write-note-new-files 與 ask-note 沒有 FAIL；WARN 是原本就有的 dependency 記錄與 ask-note 的 rule 9。
- `check_parity.py` 對 `gate-tw.md` 0 failure，`diff_md.py --verify` PASS。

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

- noteDir
  - 由那個 Forge 的 session 開的 task；使用者選了 key `noteDir`，跨 vault 的連結用 `obsidian_link.py` 算的 `obsidian://` 連結。
  - 改 `gate.py`、`test_gate.py`、`gate.md` 與中文版，write-note、write-note-new-files 與 ask-note 的 `SKILL.md` 與 `README.md`，`config-forge-tmp.yaml`、`CHANGES.md`。

#### 當天成果

- 狀態：完成——`config.yaml` 的 `noteDir` 給出 daily note 的目錄，write-note、write-note-new-files 與 ask-note 都從它找；Forge 照 `CHANGES.md` 設定。

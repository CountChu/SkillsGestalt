# Task 88.1 - Forge 用的 config.yaml template

**Status**：
- 完成——2026-10-31 寫好 [config-forge-tmp.yaml](../skill-groups/common/templates/config-forge-tmp.yaml)：五個鍵加上 `wikiRootDir`，說明寫在註解，要填的值用 `{GESTALT_ROOT}`、`{WIKI_DIR}`、`{WIKI_ROOT_DIR}`。

**Goal**：
- 寫一份 Forge 用的 `config.yaml` template，列出 Forge 要設的鍵，本 repo 的 `config.example.yaml` 不動。
  - 每個鍵的說明寫在 template 的註解。
  - 以它做出的 `config.yaml`，讓 `gen_claude_md.py` 產生 CLAUDE.md，`check_chores.py` 找得到 [[keep-english]] 的定義。

**Raised**：
- 2026-10-31，[[Task 88]] 拆出的第 1 步：Forge 要設哪些鍵，現在沒有一個地方寫出來。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 88]] - 讓別的 agency 能自己接上 SkillsGestalt | 本 task 是它的第 1 步。 |
| [[Task 88.2]] - 接上 SkillsGestalt 的指南 forge-setup.md | 指南引用這份 template。 |
| [[Task 85]] - 讓 Forge 像使用 skill 一樣使用本 agency 的 chore，以 {agencies.X} 定位 | 當時決定 `config.example.yaml` 不加 `agencies`。 |

## 1. 背景

- [config.example.yaml](../config.shared.yaml) 是本 repo 自己的設定範例：`wikiDir`、`skillGroups.common` 是相對路徑 `.github/common`、`keepEnglishChore`。
- Forge 要的設定不一樣：`skillGroups.common` 是本 repo 的絕對路徑（可用 `~`）、`agencies` 給出本 repo 的根目錄、`keepEnglishChore` 的 chore 在本 repo；InvestForge 還有 `wikiRootDir`、`dashboardDir`、`dedi`。
- [[Task 85]] 當時決定 `config.example.yaml` 不加 `agencies` 的範例；這裡改成另寫一份 template，不動本 repo 自己的。

## 2. 結論

- 寫好 [config-forge-tmp.yaml](../skill-groups/common/templates/config-forge-tmp.yaml)，放在 common 的 `templates/`：
  - 鍵是 `wikiDir`、`wikiRootDir`、`skillGroups`（`common`、`dedi`、`external`）、`agencies.SkillsGestalt` 與 `keepEnglishChore`；`dashboardDir` 是 InvestForge 自己的，不收。
  - 要填的值用 `{GESTALT_ROOT}`、`{WIKI_DIR}`、`{WIKI_ROOT_DIR}`，`dedi` 與 `keepEnglishChore` 給預設值 `.claude` 與 `keep-english`；以 `{` 開頭的值加上引號。
  - 說明寫在英文的註解，沒有中文版。
- 驗證：template 讀得進 `yaml.safe_load`；不填 placeholder 時兩個檢查都失敗；填好之後 `gen_claude_md.py` 寫出 CLAUDE.md，`check_chores.py` 是 18 passed；拿掉 `keepEnglishChore` 那一行，CLAUDE.md 就沒有那一句。
- 來源：Status、「收集的資料」、「使用者的回答」與「驗證」；commit 是以 `task 88.1:` 開頭的 1 個，`308e0be`（只在本地的 tag `archive/m1-261031-1`）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

- [config-forge-tmp.yaml](../skill-groups/common/templates/config-forge-tmp.yaml)：開頭的註解說明它給誰用、怎麼用（複製成根目錄的 `config.yaml`、換掉每個 placeholder）、相對路徑與 `~`、以 `{` 開頭的值要保留引號，以及 term 在 glossary.md。
- 鍵：`wikiDir`、`wikiRootDir`、`skillGroups`（`common` 是 `{GESTALT_ROOT}/.github/common`、`dedi` 預設 `.claude`、`external` 空著）、`agencies.SkillsGestalt` 是 `{GESTALT_ROOT}`、`keepEnglishChore` 預設 `keep-english`；每個鍵的說明寫在行尾的英文註解。

### 要問使用者的問題

—

### 使用者的回答

- 另寫一份 Forge 用的 template，例如 `{skillGroups.common}/templates/config-forge-tmp.yaml`；本 repo 的 `config.example.yaml` 不動。
- 檔名是 `config-forge-tmp.yaml`，放在 `{skillGroups.common}/templates/`，和其他 template 一樣用 `-tmp`。
- 收的鍵：`wikiDir`、`skillGroups`（`common`、`dedi`、`external`）、`agencies`、`keepEnglishChore`，再加 `wikiRootDir`；`dashboardDir` 是 InvestForge 自己的，不收。
- 每個鍵的說明寫在 template 的註解，複製之後跟著走；註解用英文，沒有中文版。
- 要填的值用 `{UPPER_SNAKE}` placeholder：`{GESTALT_ROOT}`、`{WIKI_DIR}`、`{WIKI_ROOT_DIR}`；`dedi` 與 `keepEnglishChore` 給預設值 `.claude` 與 `keep-english`。
- 以 `{` 開頭的值加上引號：沒有引號時，YAML 會把它讀成 mapping。

## 4. 要做的

—

## 5. 驗證

- 以 template 做出的 `config.yaml`，讓 `gen_claude_md.py` 產生 CLAUDE.md，`check_chores.py` 找得到 [[keep-english]] 的定義。

2026-10-31 的結果：

- template 以 `yaml.safe_load` 讀得進來，`external` 是空值。
- 暫用資料夾直接複製 template、不填 placeholder：`gen_claude_md.py` 找不到 `{GESTALT_ROOT}/.github/common/templates/CLAUDE-tmp.md`，以 `2` 結束；`check_chores.py` 找不到 [[keep-english]] 的定義而 FAIL。
- 填好 placeholder 之後：`gen_claude_md.py` 寫出 CLAUDE.md，標題是資料夾的名稱，指令用 `~/…/SkillsGestalt/.github/common/scripts/…`，keep-English chore 連到 SkillsGestalt 的 `chores/keep-english.md`；摘要表一列文字的 `keep-english`，`check_chores.py` 是 18 passed。
- 拿掉 `keepEnglishChore` 那一行，產生的 CLAUDE.md 就沒有 keep-English chore 那一句。

## 6. 知識

—

## 7. 日誌

### 2026-10-31

#### 當天摘要

- 提出
  - 建立：另寫一份 Forge 用的 config.yaml 範本。
- 寫 template 與結案
  - 開始做並完成：寫好 `config-forge-tmp.yaml`，在暫用資料夾試過不填、填好與拿掉 `keepEnglishChore` 三種情況。

#### 當天成果

- 狀態：完成——2026-10-31 寫好 config-forge-tmp.yaml：五個鍵加上 `wikiRootDir`，說明寫在註解，要填的值用 `{GESTALT_ROOT}`、`{WIKI_DIR}`、`{WIKI_ROOT_DIR}`。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：完成——2026-10-31 寫好 [config-forge-tmp.yaml](../skill-groups/common/templates/config-forge-tmp.yaml)：五個鍵加上 `wikiRootDir`，說明寫在註解，要填的值用 `{GESTALT_ROOT}`、`{WIKI_DIR}`、`{WIKI_ROOT_DIR}`。

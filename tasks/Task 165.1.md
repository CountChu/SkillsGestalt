# Task 165.1 - 每個 workspace 都是 vault，skill 的 Obsidian 連結以 workspace 為 vault

**Status**：
- 完成——每個 workspace 的根目錄是 vault 寫進 run-data-rules.md pair，連結由新的 `obsidian_link.py` 算；SkillsGestalt 的 `.obsidian/` 進 git，forge-setup.md 與 `setup_forge.py` 提醒在 Obsidian 開過一次 vault

**Goal**：
- 規則寫明每個 workspace 的根目錄都是一個 Obsidian vault，vault 名稱是 workspace 的資料夾名稱。
- skill 給 workspace 裡的檔的 `obsidian://` 連結，都寫成 `vault=<workspace 的資料夾名稱>&file=<從 workspace 根目錄起算的路徑>`，不再用 `vaultName`。
  - 這個算法只寫在一處：一支共用 script，或 SKILL-tmp 的一個 term，各 skill 照它；各 skill 在 [[Task 165.2]] 與 [[Task 165.3]] 搬檔時改用它。
- [forge-setup.md](../skill-groups/common/references/forge-setup.md) 與 `setup_forge.py` 確保新 Forge 的根目錄有 `.obsidian/`，並提醒在 Obsidian 開過一次這個 vault。
- `.obsidian/` 裡哪些檔進 git，有明確的規則。

**Raised**：
- 2026-11-24，[[Task 165]] 改寫成三點時拆出：每個 workspace 都有 `.obsidian`，所以每個 workspace 都是一個 vault。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 164]] - 用 setup_forge.py 建立 Forge | 它讓 Forge 的根目錄成為 Obsidian vault；本 task 把這件事寫成規則。 |

## 1. 背景

- 背景與影響的檔見 [[Task 165]] 的表 1 與表 2。
- [task-rules.md](../skill-groups/common/rules/task-rules.md) 已經把一個檔的 vault 定為「它上面最近的、含有 `.obsidian` 目錄的目錄」。
- Obsidian 只打得開已經開過的 vault；兩個 vault 的資料夾同名時，`vault=` 會分不清。

## 2. 結論

- 每個 workspace 的根目錄都是 vault，寫在 [run-data-rules.md](../skill-groups/common/rules/run-data-rules.md) pair 的新一節「The Vault and the Obsidian Links」。
- 連結只由 [obsidian_link.py](../skill-groups/common/scripts/obsidian_link.py) 算：vault 是檔上面最近的、含有 `.obsidian` 的目錄，所以 `llmWikiDir` 的檔也能用。
  - vault 不在 Obsidian 的 vault 清單、清單有兩個同名 vault、或讀不到清單時，它仍印出連結，並在 stderr 警告。
  - 讀清單的程式和 `check_tasks.py` 共用。
- 每個 workspace 的 git 都保留 `.obsidian/`，只忽略 `.obsidian/workspace.json`；SkillsGestalt 照 Forge 改。
- 各 skill 還在用 `vaultName`，在 [[Task 165.2]] 與 [[Task 165.3]] 改用 script。
- 為什麼用一支 script 算連結：
  - 舊的算法把 `wikiDir` 路徑的最後一段當 vault 名稱，只在 `wikiDir` 是 vault 根目錄時成立；InvestFeed 的 `wikiDir` 是 vault 裡的 `wiki/`，所以給出打不開的 `vault=wiki`。
    script 改看檔實際在哪個 vault，不靠設定值。
  - 算法只寫在一處：舊的算法在約十幾份 SKILL 檔與 twin 各寫一次，規則一變就要每份都改，漏一份就錯；改成 script 之後，各 skill 只寫「跑這支 script」。
  - 空格寫成 `%20`、中文編碼、`\` 與 `/` 兩種分隔、相對路徑從 workspace 根目錄算，這些由程式做，每次結果相同，也比讓 AI 照文字拼省 token，與 [[Task 158]] 改成 deterministic check 的方向一致。
  - 它查 Obsidian 的 vault 清單，vault 不在清單或有同名 vault 時給警告，所以打不開的連結能先發現，例如不在清單的 SkillsLlmWiki。
  - 往上找 `.obsidian` 的做法，讓 [[Task 165.2]] 的 workspace 內 report 與 [[Task 165.3]] 的外部 `llmWikiDir` 用同一支 script，不必各寫一套。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個 Forge 與 SkillsGestalt 的根目錄是否已有 `.obsidian/`，以及它的 `.gitignore` 怎麼處理 `.obsidian/`，見表 1。
- ✅ 各 skill 怎麼寫連結：哪些在 SKILL.md 裡算，哪些由 script 算，見表 2。
- ✅ 連結指到 `llmWikiDir` 的檔時（[[Task 165.3]]），vault 名稱怎麼算：見「收集的資料」。

### 收集的資料

- 四個 workspace 的根目錄都已有 `.obsidian/`，也都在 Obsidian 的 vault 清單（`obsidian.json`）裡，見表 1。
  - 三個 Forge 由 [[Task 164]] 的 `setup_forge.py` step 8 建立：git 保留 `.obsidian/`，只忽略 `.obsidian/workspace.json`，forge-setup.md 的 step 8 已寫明。
  - SkillsGestalt 的 `.gitignore` 忽略整個 `.obsidian/`，和 Forge 不同。
  - 所以 Goal 的「`setup_forge.py` 確保新 Forge 有 `.obsidian/`」已經做到；forge-setup.md 還沒提醒在 Obsidian 開過一次這個 vault。
- 每個連結都在 SKILL.md 裡算，沒有一支 script 算 `obsidian://` 連結，見表 2。
  - 每個 skill 在 Step 0 各自定義一次 `vaultName`：「`wikiDir` 路徑的最後一段」，SKILL-tmp 也是。
  - 現在這些連結指到的都是 `wikiDir` 裡的檔：MD report 由 [[Task 165.2]] 搬進 workspace，知識庫由 [[Task 165.3]] 改到 `llmWikiDir`。
  - 只有 `check_tasks.py` 讀 `obsidian.json`：vault 名稱可以是資料夾名稱或 vault id，它檢查 task 檔裡的 `obsidian://open` 連結打不打得開。
- `llmWikiDir` 的 vault 名稱：若 `llmWikiDir` 一定是 vault 的根目錄，就是它的最後一段，和現在的 `vaultName` 一樣。
  - 現在的 SkillsLlmWiki 有 `.obsidian/`，卻不在 Obsidian 的 vault 清單裡；清單裡的是它的上一層 `iCloud~md~obsidian/Documents`。
    所以 SkillsGestalt 給的 `vault=SkillsLlmWiki` 連結，在這台電腦打不開。
- Obsidian 的 vault 清單裡沒有兩個同名的資料夾。

**表 1：各 workspace 的 `.obsidian/`**

| Workspace | 根目錄有 `.obsidian/` | 在 vault 清單 | `.gitignore` | git 追蹤的 `.obsidian/` 檔 | `wikiDir` |
| --- | --- | --- | --- | --- | --- |
| SkillsGestalt | 有 | 有 | 忽略整個 `.obsidian/` | 0 | iCloud 的 SkillsLlmWiki |
| InvestFeed | 有 | 有 | 只忽略 `workspace.json` | 12 | `<workspace>/wiki` |
| InvestForge | 有 | 有 | 只忽略 `workspace.json` | 12 | iCloud 的 InvLlmWiki |
| LineForge | 有 | 有 | 只忽略 `workspace.json` | 12 | `<workspace>`，即根目錄 |

**表 2：給 `obsidian://` 連結的 skill**

| Skill | 連結指到 | 在哪裡算 |
| --- | --- | --- |
| imp-app、imp-home、gen-rsdc-skill、SKILL-tmp | MD report | SKILL.md 的 Step 0 定義 `vaultName`，report 一節寫連結 |
| check-skill | Skills Dashboard `dashboard/skills.md` | 同上 |
| ask-note、write-topic | 筆記與 topic | 同上 |
| gen-skill | 新 skill 的 config 項目：沒有 MD report 時拿掉 `wikiDir` 與 `vaultName` | 不給連結 |
| gen-imp-app | MD report | 同上；[[Task 163]] 移到 archived，本 task 不改 |

### 要問使用者的問題

- ✅ 連結的算法放在哪裡：共用 script，或 SKILL-tmp 的 term。
- ✅ `.obsidian/` 的哪些檔進 git。
- ✅ 本 task 改到哪裡。
- ✅ script 怎麼找一個檔的 vault。
- ✅ script 要不要檢查 Obsidian 的 vault 清單。
- ✅ 規則寫在哪份檔。
- ✅ SkillsLlmWiki 不在 vault 清單怎麼處理。
- ✅ 要不要寫 CHANGES.md。

### 使用者的回答

- 算法放在一支共用 script。
- 每個 workspace 都照 Forge 的做法：保留 `.obsidian/`，只忽略 `workspace.json`。
- 本 task 只定規則與算法，改 `.gitignore` 與 forge-setup.md；各 skill 在 [[Task 165.2]] 與 [[Task 165.3]] 搬檔時改用 script。
- script 從檔往上找含有 `.obsidian` 的目錄。
- script 檢查 vault 清單，不在就警告。
- 規則寫在 run-data-rules.md。
- SkillsLlmWiki 的事記給 [[Task 165.2]] 與 [[Task 165.3]]。
- 不寫 CHANGES.md：Forge 沒有要做的事，[[Task 165.2]] 改 skill 與 config 時一起寫。

## 4. 要做的

- ✅ Step 1 - 收集「要收集的資料」，問完「要問使用者的問題」之後，再寫成清楚的 step。
- ✅ Step 2 - 寫 `skill-groups/common/scripts/obsidian_link.py`：印出一個檔的連結，`--md` 印 Markdown 連結，`--text` 給連結的文字；從 `check_tasks.py` import 讀 vault 清單的函式。
- ✅ Step 3 - run-data-rules.md pair 加一節「The Vault and the Obsidian Links」，過 STE 檢查、parity 與 `diff_md.py --verify`；記錄它的 32 份 README 重新記錄。
- ✅ Step 4 - SkillsGestalt 的 `.gitignore` 從 `.obsidian/` 改成 `.obsidian/workspace.json`，`.obsidian/` 進 git，並補上 template 的兩份 LICENSE。
- ✅ Step 5 - forge-setup.md pair 的 step 8 與 `setup_forge.py` 的「left to do」提醒在 Obsidian 開過一次 vault。

## 5. 驗證

- 在 InvestFeed、InvestForge 與 SkillsGestalt 各跑一次會給連結的 skill：連結在 Obsidian 打得開。
  - 各 skill 在 [[Task 165.2]] 與 [[Task 165.3]] 才改用 script，所以本 task 改成：在四個 workspace 各跑一次 `obsidian_link.py`，以 `check_tasks.py` 的 `obsidian_problem` 查，四個連結都打得開，見表 3。
- 每個改過的 skill，跑它的 README 指定的檢查，都通過；每個 twin 的 parity 都 0 失敗。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-24

#### 當天摘要

- 建立 sub task
  - 從 [[Task 165]] 拆出。

#### 當天成果

- 狀態：尚未開始——方向已定，還沒收集資料。
- 還沒改任何檔；commit 只在本機。

### 2026-11-27

#### 當天摘要

- 收集資料
  - 查了四個 workspace 的 `.obsidian/`、`.gitignore` 與 Obsidian 的 vault 清單，寫成表 1。
  - 查了每個給 `obsidian://` 連結的 skill，寫成表 2：都在 SKILL.md 裡算，沒有 script。
  - 發現 SkillsLlmWiki 不在 Obsidian 的 vault 清單裡，`vault=SkillsLlmWiki` 的連結在這台電腦打不開。
- 問使用者
  - 分兩輪問了 8 個問題，決定見「規劃」的「使用者的回答」。
  - 使用者要我用白話再解釋「script 怎麼找 vault」一題，之後才選。
- 做出 script 與規則
  - 寫了 `obsidian_link.py`，試了相對路徑、`\` 分隔、`--md`、`--text`、中文與空格、不在 vault 裡的檔（exit 1）、不在清單的 SkillsLlmWiki（警告）。
  - run-data-rules.md pair 加了新的一節；STE 檢查對兩句以 Obsidian 開頭的句子給 WARN，改了句型之後 PASS。
  - SkillsGestalt 的 `.obsidian/` 進 git；forge-setup.md pair 與 `setup_forge.py` 加上提醒。
- 驗證
  - 在四個 workspace 各跑一次 `obsidian_link.py`，連結都打得開，見表 3。
- 補上 script 的理由
  - 使用者問理由有沒有寫在 task 裡；只零散提到，所以在「結論」加一項，寫五個理由。

#### 當天成果

- 狀態：完成——每個 workspace 的根目錄是 vault 寫進 run-data-rules.md pair，連結由新的 `obsidian_link.py` 算；SkillsGestalt 的 `.obsidian/` 進 git，forge-setup.md 與 `setup_forge.py` 提醒在 Obsidian 開過一次 vault
- 新的 `skill-groups/common/scripts/obsidian_link.py`；run-data-rules.md pair 的新一節；forge-setup.md pair 與 `setup_forge.py` 的提醒；SkillsGestalt 的 `.gitignore` 與 `.obsidian/`。
- 記錄 run-data-rules.md 的 32 份 README 重新記錄。
- 不寫 CHANGES.md；各 skill 還在用 `vaultName`，留給 [[Task 165.2]] 與 [[Task 165.3]]。
- commit 只在本機。

**表 3：`obsidian_link.py` 在各 workspace 給的連結**

| Workspace | 連結 | `obsidian_problem` |
| --- | --- | --- |
| SkillsGestalt | `obsidian://open?vault=SkillsGestalt&file=tasks/Task%201.md` | 打得開 |
| InvestFeed | `obsidian://open?vault=InvestFeed&file=tasks/Task%201.md` | 打得開 |
| InvestForge | `obsidian://open?vault=InvestForge&file=tasks/Task%201.md` | 打得開 |
| LineForge | `obsidian://open?vault=LineForge&file=tasks/Task%201.md` | 打得開 |

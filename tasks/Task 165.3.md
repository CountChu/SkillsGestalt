# Task 165.3 - 加 llmWikiDir，知識庫的 skill 寫進外部的匯集 vault

**Status**：
- 完成——知識庫的 skill 寫進共用的 `LlmWiki`：沒設 `llmWikiDir` 就拒跑，每一節寫 `Forge: <名稱>`，圖檔名加 Forge 名稱，連結由 `obsidian_link.py` 算，common 不再有 `vaultName`；Forge 照 CHANGES.md 設 `llmWikiDir`

**Goal**：
- `config.yaml` 有 `llmWikiDir`，指到一個外部 vault 的根目錄，由許多 Forge 的資料匯集而成。
- 知識庫的 skill（write-note、write-note-new-files、write-topic、ask-note、check-wiki-doc）改用 `llmWikiDir`；沒有設 `llmWikiDir` 時拒跑，並說明要先設。
- 多個 Forge 寫進同一個 `llmWikiDir` 時，檔名不會衝突。
- 指到 `llmWikiDir` 的檔的 `obsidian://` 連結打得開。
- CHANGES.md 告訴 Forge 要設 `llmWikiDir`。

**Raised**：
- 2026-11-24，[[Task 165]] 改寫成三點時拆出：新增 `llmWikiDir`，指到一個外部的 vault，資料由許多 Forge 匯集而成。

**Depends on**：
- [[Task 165.1]]

**Related**：

- —

## 1. 背景

- 知識庫的 skill 與檔，見 [[Task 165]] 的表 2。
- 各 skill 的檔名規則有日期，例如 write-note 的 `note-yyMMdd-<day>.md`；兩個 Forge 同一天寫，就會撞名。
- [[Task 165.1]] 已完成：[obsidian_link.py](../skill-groups/common/scripts/obsidian_link.py) 從檔往上找含有 `.obsidian` 的目錄當 vault，所以 `llmWikiDir` 的檔也能直接用它算連結。
- SkillsLlmWiki 不在這台電腦的 Obsidian vault 清單裡（清單裡是它的上一層 `iCloud~md~obsidian/Documents`）；它若當作匯集的 vault，要先在 Obsidian 開一次，`obsidian_link.py` 會對它給警告。

## 2. 結論

- 所有 Forge 的知識庫寫進一個共用的 Obsidian vault，這台電腦是 iCloud 的 `LlmWiki`；同一天的每日筆記、同一個標題的 topic 就合併，每一節的第一行 `Forge: <名稱>` 寫出是哪個 workspace 寫的。
- 選共用而不是每個 Forge 一個子目錄，因為：匯集就是要同一個主題累積在一處；`[[Title]]` 在一個 vault 裡只對到一份；每日筆記是使用者的一天；write-note 與 write-topic 本來就只加一節、不覆寫。
- 共用的兩個風險各有一條規則補上：分不出誰寫的（`Forge:` 行），圖檔同名被蓋掉（`<Forge>-<名稱>`，同名不覆寫）。
- 五個知識庫 skill 沒有 `llmWikiDir` 就拒跑；ask-note 與 check-wiki-doc 讀整個共用 vault，也就是會讀到別的 Forge 的筆記。
- common 已沒有 `vaultName`；SkillsLlmWiki 留著不動，舊的知識庫資料由各 Forge 決定搬不搬。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個知識庫 skill 寫出的檔名規則，以及哪些會在多個 Forge 之間撞名，見表 1。
- ✅ SkillsLlmWiki 與 InvLlmWiki 現在的結構，以及哪一個當作匯集的 vault，或另建一個，見表 2。
- ✅ ask-note 與 check-wiki-doc 怎麼讀整個 vault，匯集之後要不要只讀某個 Forge 的部分：見「收集的資料」。

### 收集的資料

- [[Task 165.2]] 已把 `wikiDir` 改名為 `llmWikiDir`；知識庫的 skill 只改了名字，還沒有「沒設時拒跑」，write-topic 與 ask-note 還用 `vaultName` 拼連結。
- 撞名的有三種：write-note 與 write-note-new-files 共用的每日筆記、write-topic 的 topic 標題、write-topic 的 `images/`，見表 1。
- 讀 vault 的兩個 skill：
  - ask-note 只讀一個 Notes Dir（`{llmWikiDir}\{notesDir}\`，預設 `write-note`），並列出 `llmWikiDir` 下一層的目錄讓使用者選。
  - check-wiki-doc 掃整個 `llmWikiDir` 找連結目標，`--root` 一定給它。
- 各 workspace 現在的 `llmWikiDir`（舊的 `wikiDir`）與內容見表 2：只有 InvLlmWiki 有知識庫的資料。
  - SkillsLlmWiki 有 `.obsidian/`，卻不在這台電腦的 Obsidian vault 清單裡，只剩一個 `LINE/` 資料夾。
  - InvLlmWiki 是一個 git repository，也有 InvestForge 自己的 12 個 skill 寫的 report 與 plan、raw、config 等資料。
  - LineForge 的 `llmWikiDir` 是它自己的根目錄，它的知識庫在 `wiki/`（attachments、kept、qa、summary、topic），由它自己的 skill 寫。
- `obsidian_link.py` 從檔往上找 `.obsidian`，所以 `llmWikiDir` 可以是一個 vault 裡的子目錄，連結仍以那個 vault 為準。

**表 1：知識庫 skill 寫出的檔與撞名**

| Skill | 寫出或讀的檔 | 多個 Forge 寫進同一處時 |
| --- | --- | --- |
| write-note | `{llmWikiDir}\write-note\note-{yyMMdd}-{day}.md` | 同一天就撞名：兩個 Forge 的筆記寫進同一份每日筆記 |
| write-note-new-files | 同一份每日筆記；讀 `{llmWikiDir}\.obsidian\plugins\recently-added-files\data.json` | 同上；這份 data.json 記的是整個 vault 新加的檔 |
| write-topic | `{llmWikiDir}\write-topic\<Title>.md`、`{llmWikiDir}\images\` | 同一個標題就撞名；圖檔同名也會 |
| ask-note | 讀 `{llmWikiDir}\{notesDir}\` | 會讀到別的 Forge 的筆記 |
| check-wiki-doc | 讀整個 `{llmWikiDir}` | 會找到別的 Forge 的同名檔 |

**表 2：各 workspace 現在的 `llmWikiDir`**

| Workspace | `llmWikiDir` | 在 Obsidian 的 vault 清單 | 內容 |
| --- | --- | --- | --- |
| SkillsGestalt | iCloud 的 SkillsLlmWiki | 沒有 | 只有 `LINE/` |
| InvestForge | iCloud 的 InvLlmWiki | 有 | git repository；write-topic 6 份、自己 skill 的 report、plan、raw、config、images |
| InvestFeed | `<workspace>/wiki` | 是 InvestFeed 的子目錄 | 只有 1 份舊的 imp-app report |
| LineForge | `<workspace>`，即根目錄 | 是 LineForge 本身 | `wiki/` 有自己 skill 寫的知識庫 |

### 要問使用者的問題

- ✅ 檔名衝突怎麼辦：例如每個 Forge 一個子目錄，或檔名加上 Forge 名稱。
- ✅ 匯集的 vault 用哪一個。
- ✅ ask-note 與 check-wiki-doc 讀整個匯集 vault，或只讀自己 Forge 的部分。
- ✅ 舊的知識庫資料要不要搬。
- ✅ SkillsLlmWiki 怎麼處理。
- ✅ 知識庫 skill 的連結要不要改用 `obsidian_link.py`。
- ✅ 每一節怎麼標 Forge 名稱。
- ✅ 怎麼驗證，要不要寫 CHANGES.md。
- ✅ check-skill run 261127.2 的 entry 怎麼修，以及修完怎麼驗證。

### 使用者的回答

- Forge 沒有設 `llmWikiDir` 時，知識庫的 skill 拒跑，並說明要先設。
- 檔名衝突在開始做之前不定，先查各 skill 的檔名規則再問。
- 使用者要我評估「共用，不分開」的優劣，看完之後選：共用，加兩條規則。
  - 同一天的每日筆記、同一個標題的 topic 就合併：write-note 與 write-topic 遇到已有的檔都是在最後加一節，不覆寫。
  - 每一節的第一行寫 `Forge: <名稱>`，名稱是 workspace 的資料夾名稱。
  - `images/` 的檔名加上 Forge 名稱，同名的檔不覆寫。
- 匯集的 vault 另建一個新的 `LlmWiki`，在 iCloud 的 Obsidian Documents，與 InvLlmWiki 並列；我建目錄並複製 `.obsidian/`，使用者在 Obsidian 開一次。
- ask-note 與 check-wiki-doc 讀整個匯集 vault。
- 本 task 不搬舊的知識庫資料，CHANGES.md 說明，由各 Forge 決定。
- SkillsLlmWiki 留著不動。
- 知識庫 skill 的連結改用 `obsidian_link.py`，script 以 1 結束時停下來，與 [[Task 165.2]] 相同；common 不再有 `vaultName`。
- 驗證：一個 subagent 對五個 skill 跑 `/check-skill`；README 要求的實際執行只做 ask-note 的 `search_notes.py` 測試。
- 寫 CHANGES.md，全部做完一次 commit。
- check-skill run 261127.2 的 8 個 entry 都照修：README 的 Dataflow 與 tree 加上 Forge name 與 `obsidian_link.py`，write-topic 的 `step_0.yaml` 存 Forge name，write-note-new-files 的 description 改成本 workspace 的 New Notes 節。
- `obsidian_link.py` 在 `llmWikiDir` 的檔上以 1 結束時不停：那個連結改成純路徑，最後提醒一次把 `templates/forge/obsidian/` 複製成 `.obsidian/` 並在 Obsidian 開一次。
- 掃描程式讀不懂中文 SKILL 的 Step 0 與 glossary，是原本就有的 checker 缺陷，只記在表 3。
- 修完只跑 parity 與 `depends_on.py check`，不重跑 check-skill。

## 4. 要做的

- ✅ Step 1 - 收集「要收集的資料」，問完「要問使用者的問題」之後，再寫成清楚的 step。
- ✅ Step 2 - 建 iCloud 的 `LlmWiki/`，從 Forge 的 template 複製 `.obsidian/`；SkillsGestalt 的 `config.local.yaml` 把 `llmWikiDir` 指向它，跑 `gen_config.py`。
- ✅ Step 3 - 五個知識庫 skill：Step 0 沒有 `llmWikiDir` 時拒跑並說明要先設；write-note、write-note-new-files 與 write-topic 每一節的第一行寫 `Forge: <名稱>`；write-topic 的圖檔名加上 Forge 名稱、同名不覆寫；write-topic 與 ask-note 的連結改用 `obsidian_link.py`，拿掉 `vaultName`。
- ✅ Step 4 - glossary 的 wiki 改成多個 agency 共用的匯集 vault；check-skill 的 check 3 不再提 `vaultName`；README 照改，檔頭紀錄 stale 的重新記錄；CHANGES.md 寫 Forge 要做的事。
- ✅ Step 5 - 驗證，見「使用者的回答」。

## 5. 驗證

- 兩個 Forge 同一天各跑一次 write-note：兩份筆記都在 `llmWikiDir`，沒有互相覆蓋。
- 沒設 `llmWikiDir` 的 workspace 跑知識庫的 skill：拒跑，並說明要先設。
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

- 狀態：尚未開始——沒設時拒跑的決定已定，檔名衝突還沒決定。
- 還沒改任何檔；commit 只在本機。

### 2026-11-27

#### 當天摘要

- 收集資料
  - 查了五個知識庫 skill 寫出與讀的檔，寫成表 1。
  - 查了四個 workspace 的 `llmWikiDir` 與內容，寫成表 2：只有 InvLlmWiki 有知識庫的資料，SkillsLlmWiki 不在 Obsidian 的 vault 清單裡。
- 問使用者
  - 分四輪問了 15 個問題；使用者要我先評估「共用，不分開」的優劣，看完之後選共用加兩條規則。
- 建 vault 與改 skill
  - 建了 iCloud 的 `LlmWiki/`，複製 Forge template 的 `.obsidian/`，SkillsGestalt 的 `llmWikiDir` 指向它。
  - 五個知識庫 skill 加上拒跑、`Forge:` 行、圖檔命名與 `obsidian_link.py`；write-topic 的 Step 0 加上找 `{python}`。
  - glossary pair 的 wiki 改成共用的 vault；CHANGES.md 加上條目。
  - 重新記錄 34 個檔頭紀錄，其中 32 個是 [[Task 165.2]] 補上 exit 1 那一行之後沒重記的 SKILL-tmp.md。
- 驗證與修正
  - ask-note 的 `search_notes.py` 測試照 README 做，通過。
  - 一個 subagent 對五個 skill 跑 check-skill run 261127.2，8 個 entry 都由本 task 造成，照使用者的選擇修完，見表 3。

#### 當天成果

- 狀態：完成——知識庫的 skill 寫進共用的 `LlmWiki`：沒設 `llmWikiDir` 就拒跑，每一節寫 `Forge: <名稱>`，圖檔名加 Forge 名稱，連結由 `obsidian_link.py` 算，common 不再有 `vaultName`；Forge 照 CHANGES.md 設 `llmWikiDir`
- 改過的 pair 都過 `check_parity.py` 與 `diff_md.py --verify`，glossary 過 `check_ste.py`；五個 skill 的 README 對 `depends_on.py check` 都是 UNCHANGED。
- 沒有照 README 在暫存 vault 實際跑 write-note、write-note-new-files、write-topic 與 check-wiki-doc。
- `LlmWiki` 還不在這台電腦的 Obsidian vault 清單裡，要使用者在 Obsidian 開一次。
- commit 只在本機。

**表 3：check-skill run 261127.2 的結果**

| Skill | Entry | 內容 | 處理 |
| --- | --- | --- | --- |
| write-note | 6.1 issue | README 的 Dataflow 與 Step 0 的 tree 沒有 Forge name | 加上 |
| write-note-new-files | 3.1 recommendation | description 還說合併進已有的 New Notes 節 | 改成本 workspace 的那一節 |
| write-note-new-files | 6.1 issue | 同 write-note 的 6.1 | 加上 |
| write-topic | 1.1 issue | README 說不跑 script，但 Step 1 跑 `obsidian_link.py` | 改 Step Purposes 一句，tree 加 runs |
| write-topic | 1.2 recommendation | exit 1 指向 forge-setup.md 的 step 8，又在寫 `result: completed` 之後才停 | 不停，改給純路徑並提醒一次 |
| write-topic | 6.1 issue | `step_0.yaml` 沒存 Forge name | 存進去 |
| ask-note | 1.1 issue | README 說 Step 4 不跑 script | 改 Step Purposes 一句，tree 加 runs |
| ask-note | 1.2 recommendation | exit 1 指向 step 8，一個連結失敗就停掉整張表 | 不停，改給純路徑並提醒一次 |
| check-wiki-doc | checker 缺陷 | 掃描程式讀不懂中文的 Step 0 與以「——」分隔的 glossary | 原本就有，只記下 |

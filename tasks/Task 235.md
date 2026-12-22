# Task 235 - 把 chore write-task-knowledge 從一個 Forge 搬來，給每個 Forge 用

**Status**：
- 完成——chore `write-task-knowledge` 與 `gen_task_knowledge.py` 都在 SkillsGestalt，那個 Forge 的那一份已刪掉，兩個 workspace 都用同一份

**Goal**：
- chore `write-task-knowledge` 與它用的 `gen_task_knowledge.py` 從一個 Forge 搬到 SkillsGestalt，每個 Forge 都能用。
  - 拿掉寫死的那個 Forge 內容：Forge 的名稱、vault 的名稱、script 的位置與標題的例子。
  - `gen_task_knowledge.py` 放在 `skill-groups/common/scripts/`，加上測試與 rule doc。
  - SkillsGestalt 與那個 Forge 的 chore 摘要表都有這個 chore。
- SkillsGestalt 的 `llmWikiDir` 指向現在的 vault。
- 把 SkillsGestalt 的 task 的知識寫進 wiki 不在本 task：那是搬完之後執行這個 chore 的事。

**Raised**：
- 2026-12-19，使用者問一個 Forge 的 chore write-task-knowledge 是否應該搬到 SkillsGestalt，看了比較之後同意搬，並要求先建立 task

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 234]] - write-topic 接受 source: Task N，Source 寫成「Task N @ Forge 名稱」 | chore 用它寫 Source，所以 Forge 的名稱不必寫死 |
| [[Task 233]] - task 的「不算知識」也每件事一個 `####` section | 它定了「6. 知識」的格式，chore 與 script 讀這個格式 |

## 1. 背景

- 那個 Forge 的 Task 53 寫了 `scripts/gen_task_knowledge.py`，產生每個 task 的知識清單 `dashboard/task-knowledge.md`。
- 那個 Forge 的 Task 54.2 比較做法後決定用 chore，不用新的 skill；Task 54.3 在 2026-12-17 建立 chore `write-task-knowledge`。
- 該搬的理由：
  - 「6. 知識」的格式與 `✅ 已寫進` 的標記由 `task-rules.md` 與 `Task-tmp.md` 定，兩者都在 SkillsGestalt。
  - chore 用的 write-topic、`obsidian_link.py`、`check_tasks.py` 與 `commit_own.py` 也都在 SkillsGestalt。
  - SkillsGestalt 有 153 個 task 檔有「適合寫成新 topic」這一節；還沒看其中有多少真的有可寫的知識。
- `config.local.yaml` 的 `llmWikiDir` 還是 vault 的舊路徑，這個資料夾已經改名，所以這裡的 write-topic 找不到 wiki。

### 白話說明

每個 task 做完會留下一些知識，這個 chore 把它們整理進共用的 wiki。
知識的格式是 SkillsGestalt 定的，每個 Forge 的 task 都一樣，但這個 chore 只有那個 Forge 有。
一句話：把整理知識的 chore 搬到共用的地方，讓每個 Forge 用同一份。

## 2. 結論

- 每個 Forge 都能做 chore [[knowledge-to-wiki|write-task-knowledge]]：Forge 的名稱與 wiki 的位置由執行它的 workspace 決定。
- 知識清單由 `python {skillGroups.common}/scripts/gen_task_knowledge.py` 產生，在 workspace 的根目錄執行。
- SkillsGestalt 的清單有 75 個 task；沒有 `####` 的舊 section 寫成「N 項」，寫進 wiki 前要先分成 `####` section。
- 那個 Forge 的執行紀錄留在它自己的摘要表。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `gen_task_knowledge.py` 的格式與「適合寫成新 topic」的 153 個 task 檔合不合，包括 2026-12-10 之前的舊格式。
- ✅ 新 Forge 要不要一開始就有這個 chore：看 `forge-setup.md`、`skill-groups/common/templates/forge` 與 chore `build-forge`。
- ✅ 那個 Forge 裡指到這個 chore 與 script 的連結與路徑。

### 收集的資料

- 2026-12-19 讀了 chore 檔與 script。

**表 1：搬過來要改的地方**

| 項目 | 現在 | 改成 |
| --- | --- | --- |
| `gen_task_knowledge.py` 的根目錄 | 用 script 自己的位置推算 | 由參數或目前的資料夾決定 |
| Source 與文字裡的 Forge 名稱 | 寫死 `Task N @` 那個 Forge 的名稱 | 執行這個 chore 的 workspace 的名稱 |
| wiki 的名稱 | 寫死 vault 的名稱 | `config.yaml` 的 `llmWikiDir` |
| topic 標題的例子 | `RM - ...`、`Pipeline - ...` | 照 wiki 現有的命名 |
| 那個 Forge 的 Task 53、54.2、54.3 | wikilink | 文字，因為它們在別的 vault |

- SkillsGestalt 的 task 裡，「適合寫成新 topic」與「適合併進現有 topic」有 31 節有項目而沒有 `####`；舊的 script 會把這種 section 當成沒有知識。
- `setup_forge.py` 給新 Forge 的摘要表只有 keep-english 與 remote 用的三個 chore；新 Forge 還沒有知識，要用時照 `CHANGES.md` 加一列，所以 template 不改。
- 那個 Forge 有 4 個 task 檔與 1 篇日記用 wikilink 連到這個 chore：Task 49、54、54.2、54.3 與 `note-261217-Th`；Task 53 的結論與知識寫了舊的指令。
- `chore-rules.md` 規定一個 workspace 看得到的 chore 不能同名，所以 chore 加到這裡之後，要馬上刪掉那個 Forge 的那一份。

### 要問使用者的問題

- ✅ 標題？
- ✅ `gen_task_knowledge.py` 怎麼處理？
- ✅ SkillsGestalt 自己也用這個 chore 嗎？
- ✅ `llmWikiDir` 的修正放進本 task 嗎？
- ✅ 那個 Forge 的舊 chore 檔與執行紀錄怎麼處理？
- ✅ 那個 Forge 也開一個 task 嗎？
- ✅ 怎麼 commit？

### 使用者的回答

- 2026-12-19：
  - 標題用「把 chore write-task-knowledge 從一個 Forge 搬來，給每個 Forge 用」。
  - script 搬到 `skill-groups/common/scripts/`，加測試與 rule doc；那個 Forge 的那一份刪掉。
  - 兩個 workspace 都用這個 chore，SkillsGestalt 也產生自己的 `dashboard/task-knowledge.md`。
  - `llmWikiDir` 的修正是第一個 step。
  - 刪掉那個 Forge 的舊 chore 檔，執行紀錄留在那裡，摘要表那一列改成純文字。
  - 那個 Forge 不另開 task，它的 commit 用 `chore follow-gestalt: `。
  - 每個 step 一個 commit，兩個 repo 各自 commit。

## 4. 要做的

- ✅ Step 1 - 把 `config.local.yaml` 的 `llmWikiDir` 改成 vault 的新路徑，重跑 `gen_config.py`。
- ✅ Step 2 - 把 `gen_task_knowledge.py` 搬到 `skill-groups/common/scripts/`，改掉寫死的根目錄，寫測試與 rule doc，產生 SkillsGestalt 的 `dashboard/task-knowledge.md`。
- ✅ Step 3 - 把 chore 檔搬到 `chores/write-task-knowledge.md`，照表 1 改寫，加摘要表的列與 `CHANGES.md` 的條目。
- ✅ Step 4 - 在那個 Forge 刪掉舊的 chore 檔與 script，改摘要表的列、連結與指令；緊接著 Step 3 做。
- ✅ Step 5 - 在兩個 workspace 驗證。

## 5. 驗證

- `config.yaml` 的 `llmWikiDir` 是存在的資料夾。
- 搬移前後的 script 對那個 Forge 產生的 `dashboard/task-knowledge.md`，除了說明裡的指令路徑，內容一樣。
- 在兩個 workspace 跑 `locate.py write-task-knowledge`，都印出 SkillsGestalt 的 chore 檔。
- 兩個 workspace 的 check_tasks 與 check_chores 都是 PASS，新 script 的測試也是 PASS。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-19

#### 當天摘要

- 建立 task
  - 使用者問 chore 是否應該搬到 SkillsGestalt；比較之後建議搬，使用者同意，並回答 7 個問題。
- 改 llmWikiDir
  - `config.local.yaml` 的 `llmWikiDir` 改成 vault 的新路徑，重跑 `gen_config.py`；兩個檔都不在 git。
- 搬 gen_task_knowledge.py
  - 新的 script 從目前的資料夾讀 `tasks` 與摘要，不在 workspace 的根目錄時以規則 1 停下。
  - 有項目而沒有 `####` 的 section 寫出項數，三欄都是這樣；原本只有「不算知識」這樣做。
  - 新舊 script 對那個 Forge 各跑一次：34 列完全一樣，只有開頭說明的 3 行不同。
- 搬 chore 檔
  - 照表 1 改寫，標題與「何時要做」的 vault 名稱改成 LLM wiki。
  - 加了一條：舊格式的 section 先分成 `####` section 再寫。
- 那個 Forge 的修改
  - 刪掉舊的 chore 檔與 script，摘要表那一列改成純文字，4 個 task 檔與 1 篇日記的 wikilink 改成文字，Task 53 的指令改成新的路徑。
  - 同時做 chore follow-gestalt，處理到 `CHANGES.md` 2026-12-19 的條目。

#### 當天成果

- 狀態：完成——chore `write-task-knowledge` 與 `gen_task_knowledge.py` 都在 SkillsGestalt，那個 Forge 的那一份已刪掉，兩個 workspace 都用同一份
- 新增 `chores/write-task-knowledge.md`、`gen_task_knowledge.py`、它的 rule doc、中文版與測試，以及 `dashboard/task-knowledge.md`。
- 驗證：兩個 workspace 的 `locate.py` 都找到 SkillsGestalt 的 chore 檔，check_tasks 與 check_chores 都是 PASS，10 個測試都 PASS。

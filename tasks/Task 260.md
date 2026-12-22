# Task 260 - LlmWiki 改名為 CountLlmWiki，GeminiChatForge 與 InvestTrade 也指向它

**Status**：
- 完成——iCloud 的共用 wiki 叫 `CountLlmWiki`，6 個 workspace 都指向它；InvestFeed 的 Task 37 與 InvestForge 的 Task 63 換掉舊名字的連結與 `planDir`

**Goal**：
- iCloud 的共用 LLM wiki 叫 `CountLlmWiki`，名字與 `AccLlmWiki` 一致，說出它是誰的 wiki。
  - 用到它的設定、skill 與連結都換成新名字，打得開，skill 照常可用。
- GeminiChatForge 與 InvestTrade 也寫進這個 wiki，與 SkillsGestalt、InvestFeed、InvestForge、LineForge 一樣。
  - InvestTrade 不再把 topic 與 daily note 寫進 Forge 的根目錄。

**Raised**：
- 2026-12-22，使用者讀過 Spike 261220.2，要照它做三項

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 165.3]] - 加 llmWikiDir，知識庫的 skill 寫進外部的匯集 vault | 它定下 `llmWikiDir` 是許多 Forge 共用的 vault |

## 1. 背景

Spike 261220.2 評估了三件事，結論是三項都可行：
- 把 iCloud 的 `LlmWiki` 改名為 `CountLlmWiki`。
- GeminiChatForge 的 `llmWikiDir` 指到這個 wiki；它現在指到 Forge 裡的空目錄 `wiki/`。
- InvestTrade 的 `llmWikiDir` 也指到這個 wiki；它現在指到 Forge 的根目錄，跑 write-topic 或 write-note 時，檔會寫進 Forge 而混進 git。

改名後，寫了舊名字的設定、skill 與連結都會失效，所以要一起改。

### 白話說明

大家共用的知識庫換一個比較清楚的名字，順便讓還沒接上的兩個 Forge 也接上。
名字一換，指到舊名字的地方都要跟著改，否則 skill 找不到資料，連結也點不開。
一句話：`LlmWiki` 改名為 `CountLlmWiki`，6 個 workspace 都指向它。

## 2. 結論

- iCloud 的共用 LLM wiki 改名為 `CountLlmWiki`，Obsidian 的 vault 清單也是新名字。
- 6 個 workspace 的 `llmWikiDir` 都指到它；GeminiChatForge 與 InvestTrade 不再用自己的目錄，InvestTrade 也不會把 topic 寫進自己的 git。
- 寫著舊名字的設定與連結都換了：common 的 3 個範例、InvestFeed 的 6 個連結、InvestForge 的 3 個 `planDir`、2 處例子與 5 個連結。
- 各 Forge 的 task 日誌、chore 紀錄與 CHANGES.md 裡純文字的「LlmWiki」是當時的紀錄，沒有改。

**表 1：驗證**

| Workspace | write-topic 的 `gate.py` | 舊名字的連結 | check_tasks |
| --- | --- | --- | --- |
| SkillsGestalt | PASS | 0 | PASS |
| InvestFeed | PASS | 0 | PASS |
| InvestForge | PASS | 0 | PASS |
| InvestTrade | PASS | 0 | PASS |
| LineForge | PASS | 0 | PASS |
| GeminiChatForge | PASS | 0 | PASS |

- `obsidian_link.py` 對 `CountLlmWiki` 裡的 topic 給 `vault=CountLlmWiki`，沒有警告。
- InvestForge 的 3 個 `planDir` 都指到存在的目錄，裡面有 17 個 Plan Doc。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個 workspace 的 `llmWikiDir`，以及寫了 `LlmWiki` 的設定、skill 與連結。

### 收集的資料

- Spike 261220.2 的表 1 列出要改的地方，見下面的表 2；2026-12-22 再查一次，數字相同。

**表 2：要改的地方**

| 地方 | 數量 | 怎麼改 |
| --- | --- | --- |
| iCloud 的目錄 `LlmWiki` | 1 | 使用者在 Obsidian 的 Manage vaults 改名 |
| 6 個 workspace 的 `config.local.yaml` | 6 | `llmWikiDir` 改成 `CountLlmWiki` 的路徑，各跑一次 `gen_config.py` |
| InvestForge 的 check-advance-order、check-filled-order、select-stocks 的 `config.yaml` | 3 | `planDir` 換成新路徑 |
| InvestForge select-stocks 的 SKILL.md 與中文版的例子 `LlmWiki/plan` | 4 | 換成 `CountLlmWiki/plan` |
| InvestFeed 的 Task 2、8、10、34 裡的 `vault=LlmWiki` | 6 | 換成 `vault=CountLlmWiki` |
| InvestForge 的 Task 20、21、22 裡的 `vault=LlmWiki` | 5 | 換成 `vault=CountLlmWiki` |
| common 的 glossary.md、write-topic 與 write-note 的 `gate.md`，與中文版 | 3 份英文 | 範例換成 `CountLlmWiki` |
| GeminiChatForge 的空目錄 `wiki/` | 1 | 刪掉 |

### 要問使用者的問題

- ✅ 範圍：三項都做，還是只改指向。
- ✅ 誰改 iCloud 的目錄名。
- ✅ InvestForge 寫死的 `planDir` 怎麼改。
- ✅ task 裡的舊連結怎麼處理。
- ✅ GeminiChatForge 的空目錄 `wiki/` 怎麼處理。
- ✅ InvestFeed 與 InvestForge 的 commit 掛在哪個 task。
- ✅ common 的 3 個範例要不要改。
- ✅ 怎麼 commit。

### 使用者的回答

- 範圍：三項都做；先改名，GeminiChatForge 與 InvestTrade 直接指到 `CountLlmWiki`，設定只改一次。
- 改名：使用者在 Obsidian 的 Manage vaults 改；做到那一步就停下來等。
- `planDir`：3 個 `config.yaml` 只換成新路徑，skill 的程式不動。
- 舊連結：11 個 `vault=LlmWiki` 都換成新名字；日誌裡純文字的「LlmWiki」是當時的紀錄，不改。
- `wiki/`：確認是空的之後刪掉。
- Forge 的 commit：InvestFeed 與 InvestForge 各開一個小 task，連回本 task。
- common 的範例：改成 `CountLlmWiki`，中文版與相依紀錄一起處理。
- commit：每個 Step 做完就 commit，只在本機，不推。

## 4. 要做的

- ✅ Step 1 - 開本 task，寫下規劃與使用者的回答。
- ✅ Step 2 - common 的 glossary.md、write-topic 與 write-note 的 `gate.md` 把範例 `LlmWiki` 改成 `CountLlmWiki`，以 chinese skill 改中文版，處理相依紀錄。
- ✅ Step 3 - 使用者在 Obsidian 的 Manage vaults 把 `LlmWiki` 改名為 `CountLlmWiki`；改好之前，後面的 Step 都不做。
- ✅ Step 4 - 6 個 workspace 的 `config.local.yaml` 指到 `CountLlmWiki`，各跑 `gen_config.py`；刪掉 GeminiChatForge 的空目錄 `wiki/`。
- ✅ Step 5 - InvestFeed 開一個小 task，把 6 個 `vault=LlmWiki` 換成新名字並 commit。
- ✅ Step 6 - InvestForge 開一個小 task，把 5 個 `vault=LlmWiki`、3 個 `planDir` 與 select-stocks 的例子換成新名字並 commit。
- ✅ Step 7 - 驗證；在 Spike 261220.2 下面加上本 task 的連結；結案。

## 5. 驗證

- 6 個 workspace 各跑一次 write-topic 的 `gate.py`：都 PASS，topic 檔在 `CountLlmWiki/write-topic/`。
- `obsidian_link.py` 對 `CountLlmWiki` 裡的一個 topic 不給警告。
- `git grep 'vault=LlmWiki'` 在 InvestFeed 與 InvestForge 都找不到。
- InvestForge 的 3 個 `planDir` 指到存在的目錄。
- check_tasks 在 SkillsGestalt、InvestFeed 與 InvestForge 都 PASS。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-22

#### 當天摘要

- 開 task
  - 使用者讀過 Spike 261220.2，說「好的」；問了兩輪 8 個問題，答案寫在「使用者的回答」。
  - 本 task 原本是 Task 256；pull-gestalt 拿進的快照已有 Task 255 到 258，所以改號成 260。
- Step 2：common 的範例
  - glossary.md、write-note 與 write-topic 的 `gate.md` 把範例 `LlmWiki` 改成 `CountLlmWiki`，各 1 行。
  - 以 chinese skill 改三個中文版（run 261222.1 到 261222.3），都是 INCREMENTAL，各 1 行；check_parity 都通過。
  - 沒有檔案把這三個檔記成相依；CHANGES.md 裡寫到 `LlmWiki` 的條目是當時的紀錄，不改。

#### 當天成果

- 狀態：進行中——Step 2 完成，下一步是使用者在 Obsidian 把 `LlmWiki` 改名為 `CountLlmWiki`
- Step 1 與 Step 2 完成：task 與 common 的 3 個範例及中文版。

### 2026-12-23

#### 當天摘要

- Step 3 與 Step 4：改名與指向
  - 使用者在 Obsidian 改名；6 個 `config.local.yaml` 的 `llmWikiDir` 指到 `CountLlmWiki`，各跑 `gen_config.py`。
  - GeminiChatForge 的空目錄 `wiki/` 刪掉；6 個 workspace 的 `gate.py` 都 PASS。
- Step 5：InvestFeed
  - Task 37 @ InvestFeed 換掉 Task 2、8、10、34 的 6 個連結，commit `e8b7e3b`。
  - InvestFeed 原本未 commit 的 `registry/*.xlsx`、`apps/InvCrawl/temp*.csv` 與 `apps/InvVerify/` 沒有動。
- Step 6：InvestForge
  - Task 63 @ InvestForge 換掉 3 個 `planDir`、select-stocks 的例子與中文版（chinese run 261223.2）、Task 20、21、22 的 5 個連結，commit `b4cd043`。
  - hook 擋下兩次：Task 23 與 23.5 有 6 個連結指到 [[Task 252]] 封存前的 imp-dodo-ctl，一起改到新位置；chinese 的 prompt 要寫檔案路徑，以 run 261223.2 重跑。
- Step 7：驗證與結案
  - 驗證見結論的表 1。
  - Spike 261220.2 的下面加上「採用：[[Task 260]]」。

#### 當天成果

- 狀態：完成——iCloud 的共用 wiki 叫 `CountLlmWiki`，6 個 workspace 都指向它；InvestFeed 的 Task 37 與 InvestForge 的 Task 63 換掉舊名字的連結與 `planDir`
- 三個 repo 的 commit 都只在本機，沒有 push。

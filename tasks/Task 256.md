# Task 256 - 建立 write-knowledge skill：讀 task 挑出知識，並顯示知識是不是 stale

**Status**：
- 完成——六個 step 都做了；`write-knowledge` 已對一個 Forge 的 Task 22.3 跑過一次

**Goal**：
- 每個 task 的知識都有人挑過，也看得出要不要再挑一次。
  - 新的 skill `write-knowledge` 讀整個 task，挑出離開這個 task 仍有用的內容，寫進「6. 知識」。
  - 「6. 知識」的開頭有更新的日期時間，與第 1–5 章的 fingerprint。
  - `dashboard/task-knowledge.md` 的表 1 多一欄「知識更新」，顯示知識是最新、stale，還是從沒檢查過。
  - chore `write-task-knowledge` 改名為 `knowledge-to-wiki`。

**Raised**：
- 2026-12-22，使用者問有沒有 skill 讀 task、判斷哪些內容適合放在知識裡；現在沒有，使用者定了新 skill 的名稱，並要知識有更新時間與 stale 的顯示

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 255]] - task-knowledge 的表 1 列出所有 task，並加 Status 欄 | 本 task 在同一個表再加一欄 |
| [[Task 235]] - 把 chore write-task-knowledge 從一個 Forge 搬來，給每個 Forge 用 | 本 task 把這個 chore 改名 |
| [[Task 233]] - task 的「不算知識」也每件事一個 `####` section | 新 skill 照它的格式寫「不算知識」 |
| [[Task 227]] - 更新 task 的「知識」格式：依 topic 分 section、sub item、steps 與 code block | 新 skill 照它的格式寫每個 topic |

## 1. 背景

- `task-rules.md` 規定知識怎麼分類、怎麼寫，但沒有 skill 或 chore 會主動讀完 task 再挑出知識。
- chore `write-task-knowledge` 只把「知識」裡已寫好的內容寫進 LLM wiki；「知識」是 `—` 時，它不看 task 的其他章節。
- 那個 Forge 的 102 個 task 裡，68 個沒有知識。
  `task-rules.md` 說沒有檢查過就寫 `—`，所以分不出「沒檢查過」與「檢查過，沒有」。
- 有知識的 task 也可能漏寫：那個 Forge 的 Task 32 有一張可以寫進 wiki 的比較表，只在「過程」裡。

### 白話說明

每個 task 做完，會留下一些以後還用得到的知識，例如某個機制怎麼運作。
現在要靠寫 task 的人自己想到，才會記進「知識」這一章，很多 task 就空著。
這個 task 要做一個工具，讀完整個 task，把有用的挑出來給使用者選。
它也會記下挑選的時間；之後 task 的內容改了，總表就會提醒該再挑一次。
一句話：讓工具幫忙從 task 挑出知識，並看得出知識是不是該更新了。

## 2. 結論

- skill `write-knowledge` 讀整個 task，在對話裡列出候選，只把使用者選的寫進「6. 知識」。
- 「6. 知識」第一行有檢查的時間與第 1–5 章的 fingerprint，由 `knowledge_stamp.py` 寫；`dashboard/task-knowledge.md` 的「知識更新」欄顯示 ✅ 或 ⚠️ 加日期，或 `—`。
- chore `write-task-knowledge` 改名為 `knowledge-to-wiki`，它只把已寫好的知識放進 LLM wiki。
- 對那個 Forge 的 Task 22.3 跑過一次：5 個候選都寫進去，表上是 ✅；在複本上改結論變成 stale，改日誌不變。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些內容算知識：用那個 Forge 的 Task 22.3 手工試過一次，標準在表 2。
- ✅ chore 舊名的引用，哪些是現在用的，哪些是歷史紀錄。

### 收集的資料

- 只比時間不準：以 git 看那個 Forge 有知識的 34 個 task，11 個在知識寫完之後又改過，但整理日誌、改狀態也算在內。
- git 的時間也不能靠：publish 的快照會把 commit 合併，換一台電腦就沒有原本的歷史。

### 要問使用者的問題

- ✅ 怎麼判斷 stale、表 1 怎麼顯示、時間寫在哪一層、和 chore 怎麼分工、兩個名稱。
- ✅ 試過 Task 22.3 之後，挑出來的候選準不準，判斷標準要怎麼改。
- ✅ 候選怎麼給使用者選：在對話裡列出，還是用 explain-findings 的 review page。

### 使用者的回答

**表 1：已決定的設計**

| 項目 | 決定 |
| --- | --- |
| 名稱 | 新 skill 是 `write-knowledge`；chore `write-task-knowledge` 改名為 `knowledge-to-wiki` |
| 分工 | skill 只寫 task 的「知識」；寫進 LLM wiki 仍由 chore 做 |
| stale 的判斷 | 存下第 1–5 章的 fingerprint，和現在的內容比；只改 Status 或整理日誌不算 stale |
| 時間的位置 | 「6. 知識」整章一個，寫在章的開頭；檢查過而沒有知識的 task 也有 |
| 表 1 的顯示 | 加一欄「知識更新」：✅ 加時間是最新，⚠️ 加時間是 stale，`—` 是從沒檢查過；Status 欄不變 |
| 舊的 task | 不補時間，跑過 `write-knowledge` 才有 |
| 時間的格式 | 一行：``- 更新：2026-12-22 00:20，內容 `d1f4ea9e7cd6` `` |
| 小改動 | 空白、表格對齊與狀態圖示改了，都不算 stale |
| 選候選的方式 | 在對話裡列表，再問要留哪幾個 |
| 像規則的候選 | 寫進「不算知識」，並建議改哪一份 rule doc；skill 不改規則 |
| 一次的範圍 | 一次一個 task；沒給號碼就列出該做的，再問做哪一個 |
| chore 的舊名 | `locate.py` 找不到，只在 `CHANGES.md` 寫明 |

**表 2：判斷標準**

| # | 標準 |
| --- | --- |
| 1 | 離開這個 task，換一個人、換一個 task 仍然用得到 |
| 2 | 有證據：log、文件、程式或實測；推測不算，看到但原因不明的現象要標明 |
| 3 | 不是狀態、待辦、經過，或某一天才成立的事 |
| 4 | wiki 與 rule doc 還沒有；已有一部分時，只列出要補的 |
| 5 | 重新查一次要花不少時間 |

## 4. 要做的

- ✅ Step 1 - 以那個 Forge 的 Task 22.3 做一次 spike：讀整個 task，列出候選、理由與出處，不改 task；依使用者的意見定出判斷標準。
- ✅ Step 2 - 定「6. 知識」開頭的格式：改 `task-rules.md` 與中文版，`Task-tmp.md` 不用改，因為新的 task 還沒檢查過；寫一個共用的 script 算第 1–5 章的 fingerprint。
  - 舊格式的 task 第 3 章是「過程」，第 6 章是「與其他 task 的關係」，也要能算。
  - `check_tasks.py` 接受這一行，沒有這一行的舊 task 不 FAIL。
- ✅ Step 3 - `gen_task_knowledge.py` 加「知識更新」欄，連同測試、rule doc 與中文版。
- ✅ Step 4 - 以 gen-skill 建立 skill `write-knowledge`。
  - 讀整個 task，照 Step 1 的標準挑出候選；和 wiki 現有的 topic 比對，建議寫成新 topic 或併進哪一個。
  - 使用者選好之後才寫進「6. 知識」，再寫時間與 fingerprint。
  - 已有知識的 task 再跑時，保留 ✅ 的項目，只列出新的與要改的。
- ✅ Step 5 - chore `write-task-knowledge` 改名為 `knowledge-to-wiki`。
  - 改 chore 檔、`gen_task_knowledge.py` 與它的 rule doc、chore 摘要表；已完成的 task、日記與執行紀錄保留舊名。
- ✅ Step 6 - 在 `CHANGES.md` 加條目：新 skill、新的欄、chore 的新舊名稱；那個 Forge 做 follow-gestalt。

## 5. 驗證

- `test_gen_task_knowledge.py` 與 `test_check_tasks.py` 都 PASS，包括三種「知識更新」：最新、stale 與從沒檢查過。
- 改一個 task 的「結論」後，表 1 顯示 ⚠️；只改 Status 或日誌，仍然是 ✅。
- 對那個 Forge 的一個 task 跑 `write-knowledge`，使用者選的候選都在「6. 知識」，沒選的都不在。
- `locate.py knowledge-to-wiki` 與 `locate.py write-knowledge` 都找得到，`locate.py write-task-knowledge` 找不到。
- 兩個 repo 的 `check_tasks.py` 與 `check_chores.py` 都 PASS。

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

- 建立本 task：
  - 使用者決定了 skill 與 chore 的名稱，以及 stale 的判斷。
  - chore 的新名稱，使用者先提 `distill-knowledge`；distill 比較像挑選，是新 skill 做的事，所以改用 `knowledge-to-wiki`。
- Step 1，試挑知識：
  - 記在那個 Forge 的 spike 261222.1：從 561 行挑出 5 個候選，使用者認為都算知識。
  - 有一個候選只寫在日誌裡，所以 skill 也讀日誌。
- Step 2 與 Step 3，時間、fingerprint 與表 1 的欄：
  - 新的 `knowledge_stamp.py`；`check_tasks.py` 的規則 31 接受這一行，`gen_task_knowledge.py` 加規則 6。
- Step 4 與 Step 5，skill 與改名：
  - 以 gen-skill 的 run 261222.1 建立 skill；沒有 MD report、step file 與中文版，因為結果就是 task 的「知識」。
  - 兩個 step 放在同一個 commit，因為 skill 的 README 連到 chore 的新名稱。
- Step 6，那個 Forge：
  - 做了 follow-gestalt，並以 `write-knowledge` 寫了 Task 22.3 的知識。
- 完成後的改動：
  - 使用者要「知識更新」只顯示日期；時分只留在 task 的「6. 知識」第一行。

#### 當天成果

- 狀態：完成——六個 step 都做了；`write-knowledge` 已對一個 Forge 的 Task 22.3 跑過一次
- `test_knowledge_stamp.py` 22 個、`test_gen_task_knowledge.py` 21 個、`test_check_tasks.py` 70 個 case 都 PASS。
- `locate.py` 找得到 `write-knowledge` 與 `knowledge-to-wiki`，找不到 `write-task-knowledge`。

# Task 178 - 新增 spike：先試作、立刻看 feedback，每天記 yymmdd.N

**Status**：
- 完成——spike 有了規則、取號與檢查的 script、hook 的規則 1 與 17，`AGENTS.md` 有 Spikes 一節，CHANGES.md 告訴 Forge；第一次真的 spike 留給使用者之後再試。

**Goal**：
- 新增一種工作 **spike**：不必和 task 綁在一起，可用 skill，也可不用；建 task 之前先試作，不行就修正，立刻看到 feedback。
  - 結果符合預期的 spike，可以成為一個 task 的一部分；不符合的放棄，記下原因。
  - 每天一個檔 `spikes/{yymmdd}.md`，每次 spike 一節，編號 `{yymmdd}.{N}`，例如 261129.1、261129.2。
  - 一支 script 取號：當天最大的 `N` 加 1，建好當天的檔與那一節。
  - 規則寫在 common 的 `rules/spike-rules.md`，與 task-rules.md、chore-rules.md 並列；`AGENTS-tmp.md` 加一節；CHANGES.md 告訴 Forge。

**Raised**：
- 2026-11-29，使用者想要一種不必和 task 綁在一起的動作：建 task 之前先試作，不行就修正，立刻看到 feedback；結果符合預期的才成為 task 的一部分，每天記錄 261129.1、261129.2…

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 它的 Step 2 裡「先用 `diff_md.py` 試，看到它只能整份重建，改成逐行對 hunk」就是一次沒有記錄的 spike，可以當作例子。 |

## 1. 背景

- 這個 workspace 有兩種跨 session 的工作：
  - task：做得完的目標，`tasks/Task N.md`，step 多，常常不能立刻看到成果。
  - chore：條件一出現就再做一次的例行工作，`chores/<name>.md`。
- 使用者想要第三種：先試作、立刻看 feedback 的短動作，它不一定屬於一個 task。
- 2026-11-29 使用者分兩輪答了 8 題：
  - 名稱是 spike。
  - 一天一個檔，每次一節。
  - 一節寫：想試什麼與預期結果、實際結果與改了幾次、結論（採用、放棄或繼續試）、用了哪個 skill 或哪些檔。
  - 在 scratchpad 或複本上試，採用之後才由 task 的 Step 改真的檔並 commit。
  - 檔放在根目錄的 `spikes/`，進 git。
  - 由 script 取號，當天最大的 `N` 加 1。
  - 規則放在 common 的 `rules/spike-rules.md`，所有 agency 都用。
  - 先開這個 task 定規則，用它的 Step 做出來。

## 2. 結論

- 做到的：
  - [spike-rules.md](../skill-groups/common/rules/spike-rules.md) 與 twin：spike 是先試作、立刻看 feedback 的短動作，不必屬於 task；每天一個檔，每次一節，四個欄位；在 scratchpad 或複本上試；採用時 spike 與 task 兩邊互寫；commit 的主旨以 `spike {yymmdd}.{N}: ` 開頭。
  - [new_spike.py](../skill-groups/common/scripts/new_spike.py) 取號並加上那一節：先 fetch `origin`，取當天最大的號加 1，以 lock file 讓一次只有一個 session 寫。
  - `check_spikes.py` 查 6 條規則；hook 的規則 1 接受 spike 的主旨，新的規則 17 跑 `check_spikes.py --index`。
  - `gen_agents_md.py` 認得 `{spikesDir}`；`AGENTS.md` 有 Spikes 一節，回覆結尾的清單也列 spike。
  - CHANGES.md 寫一筆：Forge 跑 `gen_config.py`，`spikes/` 等要用時才建。
- 驗證：
  - 「5. 驗證」第一條：`test_new_spike.py` 的 8 個例子通過，同一天連續給出號碼、換一天從 1 開始、5 個 process 同時取號拿到 1 到 5。
  - 「5. 驗證」第三條：`spike-rules.md`、`new_spike.md`、`check_spikes.md` 與 `hooks.md` 通過 `check_ste.py`，四份 twin 的 `check_parity.py` 都是 0 failure；CHANGES.md 有一筆。
  - 另外：`test_check_spikes.py` 的 14 個例子與 `test_hooks.py` 的 57 個例子通過；新的檢查各改壞一次，都被抓到。
- 沒做到的：
  - 「5. 驗證」第二條，照新規則做一次真的 spike：使用者選擇之後再試，不算本 task 的驗證；`spikes/` 還不存在。
  - `AGENTS-tmp.md` 的 STE 檢查仍有一個 FAIL，講 twin 的一句有 32 個字，改之前就有。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ task-rules.md、chore-rules.md、`new_task.py` 與 `check_tasks.py`、`check_chores.py` 怎麼寫，spike 的規則、script 與檢查要照什麼樣子。
- ✅ `AGENTS-tmp.md` 的 Tasks 與 Chores 兩節怎麼寫，spike 的一節要放什麼。
- ✅ 回覆結尾的「對應 task」那一行，要不要也寫出 spike。
- ✅ 兩個 session 同一天各在不同的 clone 做 spike 時，編號會不會撞，要不要像 task 一樣看 origin/main。

### 收集的資料

- 現有的兩種工作各有一組檔，spike 照同樣的樣子做，見表 1。

**表 1：task、chore 與 spike 的檔**

| 部分 | task | chore | spike 要做的 |
| --- | --- | --- | --- |
| 規則 | `rules/task-rules.md` 與 twin | `rules/chore-rules.md` 與 twin | `rules/spike-rules.md` 與 twin |
| 建立 | `scripts/new_task.py`、`new_task.md` 與 twin、`test_new_task.py` | 手動建檔 | `new_spike.py`、`new_spike.md` 與 twin、`test_new_spike.py` |
| 檢查 | `check_tasks.py`、`check_tasks.md` 與 twin、`test_check_tasks.py`；hook 的規則 10 | `check_chores.py` 與它的 md、test；hook 的規則 11 | `check_spikes.py` 與它的 md、twin、test；hook 新的一條規則 |
| 位置 | config 的 `tasksDir` 與 `taskSummary` | `chores/` 與 config 的 `choreSummary` | config 的 `spikesDir: spikes`，沒有摘要表 |
| AGENTS | `AGENTS-tmp.md` 的 Tasks 一節 | Chores 一節 | 加 Spikes 一節；Replies 的清單也寫 spike |

- 編號：`new_task.md` 規定取號前先 fetch `origin`，取 `origin/main` 與本地最大號之後的下一個；`check_tasks.py` 的規則 23 擋下別的 clone 用過的號。
  spike 照這個做法。
- commit：hook 的規則 1 只接受以 `task N: `、`task N.M: ` 或 `chore <name>: ` 開頭的主旨；spike 要一個新的前綴，規則 1 要改。
- Replies：`AGENTS-tmp.md` 的 Replies 一節規定結尾的 `📌 **對應 task**` 清單，spike 要加進這個清單的寫法。

### 要問使用者的問題

- ✅ 要不要一張摘要表，例如 `dashboard/spike-summary.md`，還是當天的檔就夠。
- ✅ 一天過完之後，當天的檔要不要整理，例如每節的結論留一行。
- ✅ 採用的 spike 怎麼連到 task：task 的日誌寫 spike 的編號，spike 的結論寫 task 的編號，或兩邊都寫。
- ✅ 要不要一支檢查 script，例如 `check_spikes.py`，hook 在 commit 時跑它。
- ✅ 兩個 clone 同一天的 spike 撞號怎麼辦。
- ✅ spike 的記錄怎麼 commit。
- ✅ 回覆結尾的清單要不要寫 spike。
- ✅ `spikes/` 的位置要不要由 config 給。

### 使用者的回答

- 開 task 時的 8 題，見背景。
- Step 1 分兩輪問了 8 題：
  - 撞號：照 task，取號前 fetch，取 `origin/main` 之後的下一個。
  - commit：新的前綴 `spike {yymmdd}.{N}: `，hook 的規則 1 接受它；一次 spike 一個 commit，只含 `spikes/` 的檔；採用後改真的檔，仍用 `task N: `。
  - 不要摘要表，`spikes/` 的檔名就是索引。
  - 採用的 spike 兩邊都寫：spike 的結論寫 `[[Task N]]`，task 的日誌寫 spike 的編號。
  - 要 `check_spikes.py`：查檔名、每節的標題與四個欄位；結論只能是採用、放棄或繼續試，採用要有 `[[Task N]]`；hook 在 commit 改到 `spikes/` 時跑它。
  - 回覆結尾的 `📌 **對應 task**` 清單也寫 spike，例如 `- Spike 261129.1 - <標題>（<做了什麼>）`。
  - config 加 `spikesDir: spikes`。
  - 一天過完之後，當天的檔不整理，保留原樣。
- Step 2 分兩輪問了 6 題：
  - 檔頭是 `# 261129`，一節是 `## 261129.1 - <標題>`。
  - 四個欄位用中文粗體標籤：試什麼、結果、結論、用到。
  - 結論寫成 `採用：[[Task N]]`、`放棄：<原因>` 或 `繼續試：<下一步>`。
  - `new_spike.py` 的 `--title` 必給、`--try` 可給，其他欄位留 `—`。
  - `spike-rules.md` 照 task-rules.md，STE 英文加繁體中文 twin。
  - `new_spike.py` 以 `--spikes-dir` 找目錄，預設 `spikes`。
- Step 3 分兩輪問了 7 題：
  - 「結果」與「結論」是 `—` 時 WARN，「試什麼」是 `—` 時 FAIL，「用到」可以是 `—`。
  - hook 查：commit 改到前一天以前、HEAD 已有的檔，只能改「結論」，那是 WARN，改別的行 FAIL。
  - hook 的新規則接在最後，是規則 17。
  - 主旨是 `spike {yymmdd}.{N}: ` 的 commit 只能含 `spikesDir` 的檔，含別的檔 FAIL。
  - `採用：[[Task N]]` 的 task 檔要在，不在 FAIL。
  - 主旨的編號要是 staged 的那一天的檔裡的一節。
  - hook 只查 staged 的 spike 檔，用 `--index`。
- Step 4 分兩輪問了 6 題：
  - `spikesDir` 照 `tasksDir`：`gen_agents_md.py` 給預設值 `spikes`，Forge 的 config template 加一行註解，`config.shared.yaml` 不必寫。
  - Spikes 一節放在 Chores 之後，照 Tasks 與 Chores 的寫法。
  - 回覆結尾的標題行不改，spike 那一行寫在 task 之後、「只提到，未動」之前，寫成 `> - Spike {yymmdd}.{N} - <標題>（<做了什麼>）`。
  - `<標題>` 取自那一節的標題，可以刪字，不可以加字或改字。
  - 一個回覆只做 spike 時，只寫 spike 的行，不寫「無」。
  - Spikes 一節寫一句什麼時候做 spike：使用者要先試，或一個 task 要用的做法還不確定時。
- Step 5 分兩輪問了 5 題：
  - 真的 spike 要試什麼：稍後再試。
  - CHANGES.md 要 Forge 跑 `gen_config.py`，`spikes/` 等要用時才建。
  - 之後的 spike 採用時，採用進 Task 178。
  - 現在結案，真的 spike 不算驗證。
  - CHANGES.md 現在寫。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
  見「收集的資料」與「使用者的回答」。
- ✅ Step 2 - 規則與取號：`rules/spike-rules.md` 與 twin，寫出一天一檔、一次一節、四個欄位、在複本上試、commit 的前綴與連到 task 的寫法；`new_spike.py`、`new_spike.md` 與 twin、`test_new_spike.py`：fetch `origin`，取當天最大的 `N` 加 1，建好當天的檔與那一節。
  檢查：規則與 rule doc 通過 `check_ste.py`，twin 通過 `check_parity.py`；`test_new_spike.py` 全部通過，每條規則改壞一次會被抓到。
  見日誌。
- ✅ Step 3 - 檢查與 hook：`check_spikes.py`、`check_spikes.md` 與 twin、`test_check_spikes.py`；hook 的規則 1 接受 `spike {yymmdd}.{N}: `，新的一條規則在 commit 改到 `spikesDir` 時跑 `check_spikes.py`；`hooks.md` 與 twin、`test_hooks.py`。
  檢查：同 Step 2，`test_hooks.py` 全部通過。
  見日誌。
- ✅ Step 4 - config 與 AGENTS：`config.shared.yaml` 與 `config-forge-tmp.yaml` 加 `spikesDir`；`AGENTS-tmp.md` 加 Spikes 一節，Replies 的清單寫 spike；跑 `gen_config.py`。
  檢查：`AGENTS.md` 有 Spikes 一節，`check_tasks.py` 與 `check_chores.py` 仍通過。
  見日誌。
- ✅ Step 5 - 照新規則做一次真的 spike 並 commit；CHANGES.md 寫一筆；照「5. 驗證」驗證並結案。
  見結論；真的 spike 照使用者的選擇不做。

## 5. 驗證

- 取號的 script 對同一天連續給出 1、2、3，換一天從 1 開始，兩個 session 同時取號不撞號。
- 照新規則做一次真的 spike，記在 `spikes/` 當天的檔，結論寫採用或放棄。
- rule doc通過 `check_ste.py`，twin 通過 `check_parity.py`；CHANGES.md 有一筆。

## 6. 知識

### 適合寫成新 topic

- ⬜ 多個 session 往同一個檔追加一節時，要用 lock file 包住「讀、找號、寫」：只用 `O_EXCL` 建新檔，擋不住兩個 session 同時改一個已經在的檔。

### 適合併進現有 topic

—

### 不算知識

- spike 的規則、欄位與訊息：都寫在 `spike-rules.md`、`new_spike.md` 與 `check_spikes.md`。

## 7. 日誌

### 2026-11-29

#### 當天摘要

- 提出
  - 使用者想要一種能立刻看到 feedback、不必綁 task 的動作；分兩輪問了 8 題，開出本 task。
- Step 1：收集資料與問問題
  - task 與 chore 的規則、script、hook 與 AGENTS 寫成表 1；再分兩輪問了 8 題，寫出 Step 2 到 Step 5。
- Step 2：規則與取號
  - `spike-rules.md`、`new_spike.py` 與它的 rule doc 與 test；8 個例子，4 次改壞都被抓到；跟上 [[Task 158.13]] 改的 rule doc 開頭。
- Step 3：檢查與 hook
  - `check_spikes.py` 的 6 條規則與 14 個例子；hook 的規則 1 與 17，`test_hooks.py` 的 57 個例子；規則 3 補了一個欄位順序的例子才被抓到。
- Step 4：config 與 AGENTS
  - `{spikesDir}`、Forge 的 config template、`AGENTS-tmp.md` 的 Spikes 一節與 Replies；`gen_config.py` 重寫 `AGENTS.md`。
- Step 5：CHANGES.md 與結案
  - 分兩輪問了 5 題：真的 spike 稍後再試，不算驗證；CHANGES.md 現在寫；照「5. 驗證」跑了兩支 test、STE 與 parity。
- 第一次真的 spike：Spike 261129.1
  - 使用者讀了它的結果之後，要欄位可以有 sub item，能用表格的就用表格；分兩輪問了 5 題。
  - `spike-rules.md` 與 twin 加一條：每個欄位先寫一行，下面可以有 sub item；比較放進表格，表前一行粗體 `**表 N：<名稱>**`，每個 spike 從表 1 起；範例的結果改成有 sub item 與一張表。
  - `check_spikes.py` 先不檢查表格。
- [[Task 179]] 刪掉 `check_spikes.py`
  - 它的連結改成 inline code。

#### 當天成果

- 狀態：完成——spike 有了規則、取號與檢查的 script、hook 的規則 1 與 17，`AGENTS.md` 有 Spikes 一節，CHANGES.md 告訴 Forge；第一次真的 spike 留給使用者之後再試。
- commit：`9884df23`、`8d2ed330`、`dbd118c9`、`56cb5b91` 與這次的結案。
- twin 用 chinese skill 的 run 261129.40、261129.41、261129.42、261129.45、261129.46 與 261129.47。
- 結案之後，Spike 261129.1 讓 `spike-rules.md` 與 twin 允許 sub item 與表格；twin 用 run 261129.48，`check_parity.py` 與 `diff_md.py --verify` 都 0 failure。

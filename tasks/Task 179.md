# Task 179 - spike 拿掉四個欄位與 check_spikes.py

**Status**：
- 完成——spike 不再有四個欄位：`check_spikes.py` 與 hook 的規則 17 已刪，`new_spike.py` 只取號、寫標題，`spike-rules.md` 與 AGENTS 讓寫的人決定 spike 的形式。

**Goal**：
- spike 不再有固定的四個欄位，內容由寫的人決定。
  - `spike-rules.md` 與 twin 拿掉「The Section of a Spike」一節與「Check」一節，其他段落不再提到欄位。
  - `new_spike.py` 只取號、寫標題，不寫欄位，也不再有 `--try`。
- 沒有程式檢查 spike 檔的內容。
  - 刪掉 `check_spikes.py`、`check_spikes.md`、`check_spikes-tw.md` 與 `test_check_spikes.py`。
  - hook 拿掉規則 17，規則 1 照舊認得 `spike yymmdd.N: ` 開頭的 commit。
- `AGENTS-tmp.md` 的 Spikes 一節跟著改，`gen_config.py` 重寫 `AGENTS.md`，CHANGES.md 告訴 Forge。

**Raised**：
- 2026-11-29，使用者寫了 3 個 spike 之後，覺得試什麼、結果、結論、用到四個欄位太死，寫的時候不好用

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 178]] - 新增 spike：先試作、立刻看 feedback，每天記 yymmdd.N | 它做出這些欄位、`new_spike.py`、`check_spikes.py` 與 hook 的規則 1、17。 |

## 1. 背景

- [[Task 178]] 在 2026-11-29 做出 spike：每個 spike 是當天檔裡的一節，有四個欄位，`new_spike.py` 寫出欄位，`check_spikes.py` 檢查，hook 的規則 17 在 commit 時跑它。
- 同一天寫了 Spike 261129.1 到 261129.3，欄位裡塞了很多 sub item 與表格；[[Task 178]] 還為此在 `spike-rules.md` 加了「欄位可以有 sub item 與表格」。
- 使用者決定拿掉四個欄位與檢查它們的 script，取號留著。

**表 1：跟這次改動有關的檔**

| 檔 | 改什麼 |
| --- | --- |
| `check_spikes.py`、`check_spikes.md`、`check_spikes-tw.md`、`test_check_spikes.py` | 刪掉 |
| `new_spike.py`、`new_spike.md`、`new_spike-tw.md`、`test_new_spike.py` | 只寫標題，拿掉 `--try` |
| `hooks.py`、`hooks.md`、`hooks-tw.md`、`test_hooks.py` | 拿掉規則 17 與它的例子 |
| `spike-rules.md`、`spike-rules-tw.md` | 拿掉「The Section of a Spike」與「Check」，其他段落不再提欄位 |
| `AGENTS-tmp.md`，再以 `gen_config.py` 重寫 `AGENTS.md` | Spikes 一節拿掉 `check_spikes.py` 的指令與 `--try` |
| CHANGES.md | 一則 |

## 2. 結論

- 做了什麼
  - spike 不再有試什麼、結果、結論、用到四個欄位；寫的人在標題下面用試作需要的形式寫。
  - `check_spikes.py` 與它的 rule doc、twin、test 刪掉，hook 拿掉規則 17；規則 1 照舊認得 `spike yymmdd.N: ` 開頭的 commit。
  - `new_spike.py` 只取號、寫標題；`spike-rules.md`、`AGENTS-tmp.md` 與 `AGENTS.md` 跟著改，CHANGES.md 告訴 Forge。
  - 之後使用者說 spike 除了試，也可以回答問題：`spike-rules.md` 與 twin、`AGENTS-tmp.md` 各加一句，回答問題的 spike 先寫答案；CHANGES.md 再一則。
- 怎麼驗證
  - `test_hooks.py` 55 個、`test_new_spike.py` 8 個例子都過；改過的 md 都過 `check_ste.py`、`check_parity.py` 與 `diff_md.py --verify`。
  - 在副本開一個 spike，只得到標題。
- 沒做的
  - `spikes/261129.md` 的 Spike 261129.1 與 261129.2 照原樣留著四個欄位；Spike 261129.3 照使用者的要求改成問答的形式。
  - 沒有程式檢查 spike 檔的內容；編號重複只靠 `new_spike.py` 的 lock 與 fetch 防。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 跟 spike 有關的 md 與 script，與它們哪些部分跟四個欄位有關；見表 1。

### 收集的資料

- `check_spikes.py` 的規則 3、4、5 檢查欄位，規則 1、2、6 檢查檔名、編號與過了那天不改。
- `new_spike.py` 取號、fetch `origin`、一次只讓一個 session 寫，並寫出四個欄位與 `--try` 填的試什麼。
- hook 的規則 1 只看 commit 的開頭與只 commit spike 檔，不用 `check_spikes.py`；規則 17 只跑 `check_spikes.py`。

### 要問使用者的問題

- ✅ 刪的範圍。
- ✅ 為什麼刪。
- ✅ 今天寫好的 `spikes/261129.md` 怎麼辦。
- ✅ 沒有 script 之後怎麼取號。
- ✅ hook 的規則 1 與 17 怎麼處理。
- ✅ 記在哪個 task。

### 使用者的回答

**表 2：使用者的回答**

| # | 問題 | 回答 |
| --- | --- | --- |
| 1 | 刪的範圍 | 整套 spike script 都刪 |
| 2 | 為什麼刪 | 四個欄位太死，寫 spike 的時候不好用 |
| 3 | `spikes/261129.md` | 照原樣留著 |
| 4 | 取號 | 保留 `new_spike.py` 的取號功能 |
| 5 | hook | 刪規則 17，留規則 1 認得 spike 的 commit 開頭 |
| 6 | 記在哪 | 開一個新 task |

- #1 與 #4 一起看：`check_spikes.py` 整套刪掉；`new_spike.py` 留下取號，拿掉寫欄位的部分。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」；見表 1 與表 2。
- ✅ Step 2 - 刪掉 `check_spikes.py`、它的 rule doc、twin 與 test；`hooks.py`、`hooks.md` 與 twin、`test_hooks.py` 拿掉規則 17；跑 `test_hooks.py`。
- ✅ Step 3 - `new_spike.py` 只寫標題，拿掉 `--try`；`new_spike.md` 與 twin、`test_new_spike.py` 跟著改；跑 `test_new_spike.py`。
- ✅ Step 4 - `spike-rules.md` 與 twin 拿掉「The Section of a Spike」與「Check」；`AGENTS-tmp.md` 的 Spikes 一節跟著改，跑 `gen_config.py`；CHANGES.md 一則。
- ✅ Step 5 - 驗證：照「5. 驗證」。
- ✅ Step 6 - spike 也可以回答問題：`spike-rules.md` 與 twin、`AGENTS-tmp.md` 各加一句，跑 `gen_config.py`；CHANGES.md 一則。
- ✅ Step 7 - `spike-rules.md` 與 twin 拿掉跟開頭重覆的一句：How to Do a Spike 的「修正做法再試，直到結果對了」只留「記錄每一次修正」。
- ✅ Step 8 - `spike-rules.md` 與 twin 寫出後續問題怎麼寫：同主題接在同一個 spike 後面，先寫粗體的問題，換主題開新的 spike；CHANGES.md 一則。
- ✅ Step 9 - `spike-rules.md` 與 twin 加「The Text of a Spike」一節，放 spike 怎麼寫的三項，Numbers 只留編號。

## 5. 驗證

- `test_hooks.py` 與 `test_new_spike.py` 都過，`check_ste.py`、`check_parity.py` 與 `diff_md.py --verify` 對改過的檔都通過。
  - 結果：通過。
    `test_hooks.py` 55 個、`test_new_spike.py` 8 個例子都過；`hooks.md`、`new_spike.md` 與 `spike-rules.md` 的三項檢查都通過。
- `git grep check_spikes` 在 `tasks/`、`spikes/` 與 CHANGES.md 的舊條目以外找不到東西。
  - 結果：通過。
    只剩摘要表裡本 task 的標題；`--try` 與「試什麼」也找不到。
- 用 `new_spike.py` 在副本中開一個 spike，只得到標題；以 `spike yymmdd.N: ` 開頭 commit 時，hook 的規則 1 照舊檢查。
  - 結果：通過。
    副本的檔只有 `# 261129` 與 `## 261129.1 - 試一下`；`--try` 被拒絕；`test_hooks.py` 的規則 1 例子讓 spike commit 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-29

#### 當天摘要

- Step 1：收集資料與問問題
  - 列出跟 spike 有關的 21 份檔，找出跟四個欄位有關的部分，見表 1；使用者分兩輪回答 6 題，見表 2。
- Step 2：`check_spikes.py` 與規則 17
  - 刪掉 `check_spikes.py` 與它的 rule doc、twin 與 test；`hooks.py`、`hooks.md` 與 twin、`test_hooks.py` 拿掉規則 17，55 個例子都過。
  - [[Task 178]] 連到 `check_spikes.py` 的連結改成 inline code。
- Step 3：`new_spike.py`
  - 只寫標題，拿掉 `--try`；`new_spike.md` 與 twin、`test_new_spike.py` 跟著改，8 個例子都過。
- Step 4：`spike-rules.md` 與 AGENTS
  - `spike-rules.md` 與 twin 拿掉兩節，從 111 行變成 65 行；`AGENTS-tmp.md` 的 Spikes 一節只留 `new_spike.py` 的指令，`gen_config.py` 重寫 `AGENTS.md`。
- Step 5：驗證
  - 三項驗證都通過，見「5. 驗證」。
- Step 6：spike 也可以回答問題
  - Spike 261129.3 改成問答的形式之後，使用者說 spike 除了試，也可以回答問題。
  - `spike-rules.md` 的開頭與 Numbers 一節各加一句：spike 也可以回答問題，回答問題的 spike 先寫答案；原本還寫了「記錄怎麼找到答案」，使用者沒選這一點，拿掉了。
  - twin 用 chinese 的 run 261129.88 與 261129.93，`check_parity.py` 與 `diff_md.py --verify` 0 個 failure，`check_ste.py` 給 PASS。
  - `AGENTS-tmp.md` 的 Spikes 一節加一句，`gen_config.py` 重寫 `AGENTS.md`。
- Step 7：拿掉重覆的內容
  - 使用者問 `spike-rules.md` 有沒有重覆的內容：How to Do a Spike 的「Correct the procedure and try again until the result is correct, or until you stop.」與開頭的定義重覆。
  - 那一項只留「Record each correction of the procedure in the spike.」，少一行；twin 用 chinese 的 run 261129.94，`check_parity.py` 與 `diff_md.py --verify` 0 個 failure，`check_ste.py` 給 PASS。
  - 開頭預告 task 採用 spike 的一句、Commits 一節與 AGENTS 的摘要，照使用者的回答保留；只改措辭、不改做法，所以 CHANGES.md 不加條目。
- Step 8：後續問題怎麼寫
  - Spike 261129.3 回答了標題沒寫的第二個問題，使用者因此拿掉它的表 2、表 3，再問下一個問題要怎麼寫在原來的 spike。
  - `spike-rules.md` 的 Numbers 一節加三句：同一個主題的下一個問題接在同一個 spike 後面；先用一行粗體寫出問題，再寫答案；不同主題開新的 spike。
  - twin 用 chinese 的 run 261129.101，`check_parity.py` 與 `diff_md.py --verify` 0 個 failure，`check_ste.py` 給 PASS；AGENTS 不加、不放例子，照使用者的回答；CHANGES.md 一則。
- Step 9：spike 怎麼寫另成一節
  - 使用者問「在標題下面，用這次試作需要的形式寫這個 spike」適不適合放在 Numbers：不適合，Numbers 講編號，這一項講內容。
  - Numbers 之後加「The Text of a Spike」一節，有三項：照試作需要的形式寫；回答問題先寫答案，與後續問題的三句；記錄做法的每一次修正，從 How to Do a Spike 移來。
  - 只搬位置與拆項，做法不變，所以 CHANGES.md 不加條目；twin 用 chinese 的 run 261129.102，`check_parity.py` 與 `diff_md.py --verify` 0 個 failure，`check_ste.py` 給 PASS。

#### 當天成果

- 狀態：完成——spike 不再有四個欄位：`check_spikes.py` 與 hook 的規則 17 已刪，`new_spike.py` 只取號、寫標題，`spike-rules.md` 與 AGENTS 讓寫的人決定 spike 的形式。
- commit 是 45402e3c、30f7fd02、3767734a、bc8478e1 與本次結案，都只在本地的 m1。
- twin 用 chinese 的 run 261129.77、261129.78 與 261129.79。
- `spikes/261129.md` 照使用者的回答，留著四個欄位的舊形式。

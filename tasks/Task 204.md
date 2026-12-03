# Task 204 - 禁止同名的 skill 與 chore，並修正 spike-rules.md 的 spikesDir

**Status**：
- 完成——`locate.py` 遇到同名的 skill 或 chore 就 FAIL，chore 改名為 `checkpoints-cleanup`，`spike-rules.md` 的指令帶 `--spikes-dir {spikesDir}`。

**Goal**：
- 兩個 skill、一個 skill 與一個 chore、兩個 chore 都不得同名；`locate.py` 找到同名就 FAIL。
  - chore `clean-checkpoints` 與 skill 同名，chore 改名為 `checkpoints-cleanup`。
- `spike-rules.md` 與 `locate.md` 說的，和程式與 AGENTS.md 一致。
  - `spike-rules.md` L24–L25 說可以在 `config.yaml` 設 `spikesDir`，但它 L44 的指令沒帶 `--spikes-dir`，而 `new_spike.py` L66 不讀 config，預設 `spikes`。
  - `locate.md` L53 說 AGENTS.md 要你做第一個 skill group 的 skill，但 AGENTS.md 沒有說「第一個」。

**Raised**：
- 2026-12-01，Spike 261201.1 逐行查 AGENTS.md 時，找到這 2 處說的和程式或 AGENTS.md 不一致

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 203]] - 縮短 AGENTS：照 Spike 261201.1 刪行與合併 | 同一個 spike 找到的不準確；AGENTS 的 2 處由它改，已完成；這 2 處不在 AGENTS，由本 task 改。 |

## 1. 背景

- `spike-rules.md` 的 Files 一節：「A workspace can keep its spikes in a different directory. Then set `spikesDir` in `config.yaml`.」
- `new_spike.py` L66：`ap.add_argument('--spikes-dir', type=Path, default=Path('spikes'))`，沒有讀 `config.yaml`；AGENTS.md 的 Spikes 一節給的指令帶 `--spikes-dir spikes`，`spike-rules.md` L44 的指令沒帶。
- `gen_config.py` 執行 `gen_agents_md.py`，它讀 `config.yaml` 的 `spikesDir`，沒設時用 `spikes`，填進 `AGENTS-tmp.md` L160 指令的 `--spikes-dir {spikesDir!q}`；`config-forge-tmp.yaml` L20 也說明怎麼設 `spikesDir`。
- `locate.md` rule 的 Cause：「`AGENTS.md` tells you to do the skill of the first skill group that has the name.」；AGENTS.md 的 Skills 一節只說找到 `skill <group> <path>` 就讀那個 `SKILL.md`。

### 白話說明

兩份 rule doc 各有一句和實際不符。
一份說 spike 的資料夾可以在設定檔改，但它自己給的指令沒帶那個設定；另一份說守則要你用第一個 skill group 的 skill，但守則沒這樣寫。
使用者決定乾脆不允許同名：找 skill 或 chore 時遇到兩個同名的就報錯，現有同名的 chore 改名。
三個 step 都做完了。
一句話：讓每個名稱只指一個 skill 或 chore，並讓 spike-rules.md 說的和程式一致。

## 2. 結論

- 一個名稱只能是一個 skill 或一個 chore：`locate.py` 的 rule 6 遇到同名就 FAIL，exit 2，列出每一個；不再印 `also` 行。
- 現有唯一的同名，chore `clean-checkpoints`，改名為 `checkpoints-cleanup`；skill `clean-checkpoints` 不變。
- `locate.md` 的 rule 3 不再說要用第一個 skill group 的 skill，和 AGENTS.md 一致。
- AGENTS-tmp.md 刪掉「A request that gives the name of a skill is not a chore.」；gen-skill Step 7 的例子改成另一個 skill 或 chore 同名。
- `spike-rules.md` 的指令帶 `--spikes-dir {spikesDir}`，和 AGENTS.md 的指令一樣。
- `CHANGES.md` 告訴 Forge 跑 `gen_config.py`，並把同名的 skill 或 chore 改名。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `config.yaml` 有沒有 `spikesDir`，`gen_config.py` 會不會把它放進 AGENTS 的指令。
- ✅ `locate.md` 與它的中文版還有哪些句子說到 AGENTS.md。

### 收集的資料

- spikesDir：本 workspace 的 `config.yaml` 沒設；設了時，`gen_agents_md.py` 把它放進 AGENTS.md 的 `new_spike.py` 指令，所以照 AGENTS.md 做的會生效。
  - 不一致的只有 `spike-rules.md` L44：它的指令沒帶 `--spikes-dir`，只照它做的會寫進預設的 `spikes/`。
- `locate.md` 提到 AGENTS.md 的有 L13、L53 與 L90：L13 與 L90 和 AGENTS.md 一致，只有 L53 不準確；選第一個 skill group 的是 `locate.py` 自己，L52 的 Rule 已經這樣說。

### 要問使用者的問題

- ✅ spikesDir（Step 3 前問）：`spike-rules.md` L44 的指令改帶 `--spikes-dir {spikesDir}`，還是讓 `new_spike.py` 讀 `config.yaml`，還是拿掉 L24–L25 那句。
- ✅ locate.md：改 Cause 的句子，還是在 AGENTS.md 加上「第一個」。
- ✅ 禁止同名怎麼擋、範圍、現有的同名與 step。

### 使用者的回答

- 不允許同名的 skill；`locate.py` 找到兩個 skill group 都有這個 skill 就 FAIL、exit 2，列出兩個路徑，skill 不再有 `also` 行。
- chore 與 skill 同名、本 workspace 的 chore 與 agency 的 chore 同名，也都禁止；Forge 的 skill 與 common 的同名也禁止，`CHANGES.md` 告訴 Forge 改名。
- 現有的同名是 chore `clean-checkpoints` 與 skill `clean-checkpoints`：改 chore 的名稱，名稱在 Step 1 定。
- AGENTS-tmp.md L145「A request that gives the name of a skill is not a chore.」刪掉，跑 `gen_config.py`。
- 放進本 task，標題改成說明禁止同名；分 3 個 step，各 commit 一次。
- 2026-12-03：chore 的新名稱是 `checkpoints-cleanup`；Task 103 連到它的連結改成新名稱，它的日誌記一筆。
- 2026-12-03：任何同名都讓 `locate.py` FAIL、exit 2，列出每個路徑，包括本 workspace 與 agency 的 chore 同名；只在找一個名稱時擋，不掃全部。
- 2026-12-03：`locate.md` 的 rule 6 改寫成「一個名稱只有一個 skill 或 chore」，編號不變；rule 3 拿掉「第一個」，L53 的 Cause 跟著改。
- 2026-12-03：spikesDir：`spike-rules.md` L44 的指令加 `--spikes-dir {spikesDir}`，和 AGENTS.md 的指令一樣。

## 4. 要做的

- ✅ Step 1 - 定 chore `clean-checkpoints` 的新名稱並改名：chore 檔、chore summary 與連到它的檔案。
- ✅ Step 2 - 禁止同名：改 `locate.py`、`locate.md` 與中文版、`test_locate.py`，刪 AGENTS-tmp.md L145 並跑 `gen_config.py`，`CHANGES.md` 加一則。
- ✅ Step 3 - `spike-rules.md` 與中文版 L44 的指令加 `--spikes-dir {spikesDir}`。

## 5. 驗證

- `test_locate.py` 有同名的 skill、skill 與 chore、兩個 chore 的 FAIL 例子，全部通過；`locate.py` 對每個現有的 skill 與 chore 都只給一行。
- `spike-rules.md` 說的 `spikesDir` 和 `new_spike.py` 的行為一致；`locate.md` 的 Cause 和 AGENTS.md 一致；兩份文件的中文版跟著改。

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

- 開 task
  - 使用者在開 [[Task 203]] 時，決定這 2 處另開本 task；只開 task 並 commit，之後再開始。

#### 當天成果

- 狀態：尚未開始——Spike 261201.1 找到這 2 處，還沒查要改文件還是改程式。
- 開了本 task，列出 2 處不準確。

### 2026-12-02

#### 當天摘要

- 查資料
  - `gen_agents_md.py` 把 `spikesDir` 放進 AGENTS.md 的指令，不一致的只有 `spike-rules.md` L44；`locate.md` 只有 L53 不準確。
- 禁止同名
  - 使用者決定禁止同名的 skill 與 chore，答了 8 題；現有的同名只有 `clean-checkpoints`，chore 改名。

#### 當天成果

- 狀態：尚未開始——使用者決定禁止同名的 skill 與 chore，分 3 個 step；spikesDir 的做法留到 Step 3 再問。

### 2026-12-03

#### 當天摘要

- 問完所有 step 的問題
  - 開始前問了兩輪 7 題，使用者都選了建議。
- 禁止同名
  - Step 1：chore `clean-checkpoints` 改名為 `checkpoints-cleanup`，chore summary 與 Task 103 的連結跟著改。
  - Step 2：`locate.py` 的 rule 6 遇到同名就 FAIL；`locate.md`、gen-skill Step 7 與中文版跟著改，AGENTS-tmp.md 刪掉一句，`CHANGES.md` 加一則。
  - `test_locate.py` 17 個例子都通過；5 個 workspace 的 134 個名稱都只給一行。
- spikesDir
  - Step 3：`spike-rules.md` 與中文版的指令加 `--spikes-dir {spikesDir}`，中文版由 chinese run 261203.3 改。

#### 當天成果

- 狀態：完成——`locate.py` 遇到同名的 skill 或 chore 就 FAIL，chore 改名為 `checkpoints-cleanup`，`spike-rules.md` 的指令帶 `--spikes-dir {spikesDir}`。
- Step 1 是 commit 69996672，Step 2 是 commit 19100eec，Step 3 與收尾是當天最後一個 task 204 的 commit；commit 只在本機。

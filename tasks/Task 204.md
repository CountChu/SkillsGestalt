# Task 204 - spike-rules.md 的 spikesDir 與 locate.md 的第一個 skill group 不準確

**Status**：
- 尚未開始——Spike 261201.1 找到這 2 處，還沒查要改文件還是改程式。

**Goal**：
- `spike-rules.md` 與 `locate.md` 說的，和程式與 AGENTS.md 一致。
  - `spike-rules.md` L24–L25 說可以在 `config.yaml` 設 `spikesDir`，但 `new_spike.py` L66 不讀 config，只用 `--spikes-dir`，預設 `spikes`。
  - `locate.md` L53 說 AGENTS.md 要你做第一個 skill group 的 skill，但 AGENTS.md 沒有說「第一個」。

**Raised**：
- 2026-12-01，Spike 261201.1 逐行查 AGENTS.md 時，找到這 2 處說的和程式或 AGENTS.md 不一致

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 203]] - 縮短 AGENTS：照 Spike 261201.1 刪行與合併 | 同一個 spike 找到的不準確；AGENTS 的 2 處由它改，這 2 處不在 AGENTS，由本 task 改。 |

## 1. 背景

- `spike-rules.md` 的 Files 一節：「A workspace can keep its spikes in a different directory. Then set `spikesDir` in `config.yaml`.」
- `new_spike.py` L66：`ap.add_argument('--spikes-dir', type=Path, default=Path('spikes'))`，沒有讀 `config.yaml`；AGENTS.md 的 Spikes 一節給的指令帶 `--spikes-dir spikes`，`spike-rules.md` L44 的指令沒帶。
- `locate.md` rule 的 Cause：「`AGENTS.md` tells you to do the skill of the first skill group that has the name.」；AGENTS.md 的 Skills 一節只說找到 `skill <group> <path>` 就讀那個 `SKILL.md`。

### 白話說明

兩份 rule doc 各有一句和實際不符。
一份說 spike 的資料夾可以在設定檔改，但開 spike 的程式根本不讀那個設定；另一份說守則要你用第一個 skill group 的 skill，但守則沒這樣寫。
這個 task 查清楚該改文件還是改程式，再讓兩邊一致。
目前只開了 task，還沒開始。
一句話：讓 spike-rules.md 與 locate.md 說的和程式、守則一致。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ `config.yaml` 有沒有 `spikesDir`，`gen_config.py` 會不會把它放進 AGENTS 的指令。
- ⬜ `locate.md` 與它的中文版還有哪些句子說到 AGENTS.md。

### 收集的資料

—

### 要問使用者的問題

- ⬜ spikesDir：改 `spike-rules.md` 拿掉那句，還是讓 `new_spike.py` 讀 `config.yaml`。
- ⬜ locate.md：改 Cause 的句子，還是在 AGENTS.md 加上「第一個」。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料，問完「要問使用者的問題」。

## 5. 驗證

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

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- 使用者在開 [[Task 203]] 時，決定這 2 處另開本 task；只開 task 並 commit，之後再開始。

# Spike Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-29`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-29`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：feedback、scratchpad、spike。

這些規則說明怎麼做 spike，以及怎麼記錄它。
spike 是一次立刻得到 feedback 的短試作。
你試一個做法、看結果、修正做法，直到結果對了，或你停下。
spike 也可以回答一個問題。
spike 不需要 task，可以用 skill，也可以不用。
結果對的 spike 可以成為一個 task 的一部分。

做得完的工作是 task，[task-rules.md](task-rules.md) 說明怎麼寫它。
每次某個條件出現就要再做一次的工作是 chore，[chore-rules.md](chore-rules.md) 說明怎麼寫它。

## Files

- **每個 workspace 把它的 spike 放在根目錄的 `spikes/` 裡，每天一個檔。**
  檔名是日期加 `.md`，例如 `spikes/261129.md`。
  檔以標題 `# 261129` 開頭。
- **workspace 可以把它的 spike 放在別的目錄。**
  這時在 `config.yaml` 設 `spikesDir`。
- **spike 沒有摘要表。**
  檔名就是索引，依日期排列。
- **每個 spike 檔都用繁體中文寫，跟寫 task 檔一樣。**
  [tw-keep-english.md](../references/tw-keep-english.md) 列出的每個 term 保留英文。
- **那一天過完之後，不改那一天的檔。**
  spike 的價值在於試作的記錄，之後的改動可能蓋掉你看到的東西。
  一個 task 在那一天之後才採用某個 spike 時，可以在那個 spike 的下面加上連到那個 task 的連結。

## Numbers

- **每個 spike 的編號是 `{yymmdd}.{N}`，例如 261129.1。**
  `{N}` 每天從 1 開始。
- **每個 spike 都用 [new_spike.py](../scripts/new_spike.py) 開始。**
  它找出編號，並把這個 spike 的標題加進那一天的檔。
  所以沒有一個 clone、也沒有一個 session 會再用到同一個編號。
  [new_spike.md](../scripts/new_spike.md) 說明它怎麼找出編號。

```bash
python {skillGroups.common}/scripts/new_spike.py --spikes-dir {spikesDir} --title "<title>"
```

## The Text of a Spike

- **在標題下面，用這次試作需要的形式寫這個 spike。**
  例如寫出你試了什麼、看到什麼、決定什麼。
- **回答問題的 spike，先寫答案。**
  同一個主題的下一個問題，接在同一個 spike 的後面回答。
  先用一行粗體寫出問題，再寫它的答案。
  不同主題的問題，開一個新的 spike。
- **做法的每一次修正都記在這個 spike 裡。**

## How to Do a Spike

- **在 scratchpad 或複本上試，不在 repository 的檔上試。**
  這樣，一次錯的試作不會改到別的 session 會讀的東西。
- **一個 task 採用這個 spike 時，由那個 task 改 repository 的檔。**
  task 的一個 Step 做這個改動，它的 commit 以 `task N: ` 開頭。
  spike 寫出那個 task，task 的「日誌」寫出這個 spike 的編號。

## Commits

- **每個 spike 單獨 commit，只含它那一天的檔。**
  commit 的主旨以 `spike {yymmdd}.{N}: ` 開頭，例如 `spike 261129.1: `。
- **用 [commit_own.py](../scripts/commit_own.py) commit。**
  它只 commit 你的改動，別的 session 同時改同一個檔時也一樣。
- **`commit-msg` hook 的規則 1 檢查 spike commit 的主旨。**
  `pre-commit` 與 `commit-msg` hook 執行 `hooks.py`。

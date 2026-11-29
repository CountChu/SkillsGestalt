# imp-home Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：fingerprint、gate、hash、history、hub、lifecycle、lifecycle record、phase、port、rule doc、rule script、seed、seed entry、setup tool、SHA-256、target、target code、target documents、target frame。

這些規則說明 `imp-home` skill 的 `gate.py` 在一次 run 開始工作之前，怎麼檢查 target 與 prompt。
`gate.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在你改一條規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_gate.py`：它以本檔的例子檢查 script。

本 skill 的 Step 0 以 prompt 的 target 與 command 執行這支 script。
每個 command 的最後一個 step 以 `--compare` 再執行它一次。
script 不寫任何檔：

```
python gate.py --target artifacts/bios-home --command update
python gate.py --target artifacts/bios-home --command gen --run-step 2
python gate.py --compare checkpoints/imp-home/261128.3/step_0.yaml
```

每條規則給出編號、規則、原因、例外、結果與例子。
每條規則給出一行 `[PASS]`，或每個問題一則訊息。
最後一行給出 verdict。
FAIL 讓 exit status 成為 2，run 停下。
WARN 不改 exit status。

## 1. The Lifecycle Runs One Way

- **規則**：target 的 lifecycle record 允許這個 command 執行。
  `setup` 需要一個沒有 lifecycle record 的 target。
  `gen` 需要一份 history 裡沒有 `update` 的 lifecycle record。
  `update` 需要 lifecycle record、target code 與 target documents。
  `test` 與 `run` 需要 lifecycle record 與 target code。
- **原因**：第一次 `update` 之後，hub 有了它自己的修改。
  這時的 `gen` 會以 seed 蓋掉這些修改，第二次 `setup` 會重新寫出 target frame。
  這時每一項改動，即使很小，都改在 target 的檔裡。
  只有 hub 還沒有自己的修改時，`gen` 才是對的。
- **例外**：無。
- **結果**：FAIL。
- **對**：在 phase 為 `gen` 的 target 上 `--command test`。
- **錯**：在 history 有 `update` 的 target 上 `--command gen`。
- **訊息**：`[FAIL] rule 1: t - gen is refused after the first update: the target is past the point of no return, run update`。

## 2. An Update Reads Documents Again After a Gen

- **規則**：對 `update` 而言，history 裡最後一次 `gen` 不在 target documents 最後一次修改之後。
- **原因**：`gen` 在文件最後一次修改之後才執行時，程式碼可能已經與文件不同。
  更新這樣的文件，是從錯的設計開始。
- **例外**：`update` 以外的 command。
- **結果**：WARN。
  這次 run 在改任何檔之前，先重讀 target documents。
- **對**：target documents 在最後一次 `gen` 之後改過。
- **錯**：`gen` 在 target documents 最後一次修改之後才執行。
- **訊息**：`[WARN] rule 2: t - a gen ran after the last change to the target documents: re-read them before you change anything`。

## 3. No Command Changes the Seed

- **規則**：seed，也就是本 skill 的 `server/` 與 `references/`，在 run 結束時的 fingerprint 與在 Step 0 的相同。
  Step 0 的 `[PASS]` 行給出 fingerprint，Step 0 把它放進 `step_0.yaml` 的 `seedFingerprint`。
  command 的最後一個 step 以 `--compare` 比對它。
  fingerprint 是 seed 每個檔的路徑與內容的 SHA-256 hash 的前 12 個字元。
- **原因**：每個 target 都從 seed 開始，`setup` 之後每個 target 有自己的程式碼與設計。
  只有 setup tool 寫出 target frame，run 期間改了 seed 是這次 run 的錯。
- **例外**：無。
- **結果**：FAIL。
- **對**：run 期間 `server/` 與 `references/` 沒有任何檔改變。
- **錯**：這次 run 改了本 skill 的 `server/server.js`。
- **訊息**：`[FAIL] rule 3: the seed changed during the run (23ffa0429968 -> 1a2b3c4d5e6f) - no command after setup edits the seed: put it back, and tell the user`。

## 4. Two Targets Do Not Share a Seed Entry or a Port

- **規則**：workspace 裡沒有別的 target 與這個 target 有相同的 seed entry 或相同的 port。
- **原因**：同一個 seed entry 的兩個 target 有相同的 port，兩個 hub 不能同時使用一個 port。
  使用者必須在第二個 hub 啟動之前知道。
- **例外**：無。
- **結果**：WARN。
- **對**：workspace 的每個 target 各有自己的 seed entry 與 port。
- **錯**：兩個 target 的 seed entry 都是 `bios-home`。
- **訊息**：`[WARN] rule 4: t (hub bios-home, port 8791) - other targets have the same seed entry or port: u (hub bios-home, port 8800): two hubs cannot both bind one port, so tell the user`。

## 5. Run Step N Continues the Same Target and Command

- **規則**：prompt 有 `run step N` 而 N 不是 0 時，最後一次 run 的 `step_0.yaml` 與 prompt 有相同的 target 與 command。
- **原因**：`run step N` 接續最後一次 run，並從它的 step file 讀前面 step 的輸出。
  target 或 command 不同時，這些輸出是另一次 run 的。
- **例外**：`run step 0`，它開始一次新的 run。
- **結果**：FAIL。
- **對**：`--command gen --run-step 2`，而最後一次 run 是同一個 target 的 `gen`。
- **錯**：`--command test --run-step 4`，而最後一次 run 是 `gen`。
- **訊息**：`[FAIL] rule 5: run step 4 - the last run, 261128.2, has the target t and the command gen: give the same target and command, or run step 0`。

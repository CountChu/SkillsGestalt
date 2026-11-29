# imp-app Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：adopted、app documents、app dir、code files、code hashes、gate、history、lifecycle、lifecycle record、phase、platform、requirement、rule doc、rule script、skill config、target、targets list。

這些規則說明 `imp-app` skill 的 `gate.py` 在一次 run 開始工作之前，怎麼檢查 app dir 與 prompt。
`gate.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在你改一條規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_gate.py`：它以本檔的例子檢查 script。

本 skill 的 Step 0 以 prompt 的 app dir 與 command 執行這支 script。
script 不寫任何檔：

```
python gate.py --app-dir artifacts/InvCov --command update
python gate.py --app-dir artifacts/InvCov --command doc --requirements
python gate.py --app-dir artifacts/InvCov --command deploy --target lab-pc
```

`--requirements` 表示 prompt 有 requirement 行。
`--target` 給出 deploy 的一個 target 名稱，或 `all`。

每條規則給出編號、規則、原因、例外、結果與例子。
每條規則給出一行 `[PASS]`，或每個問題一則訊息。
最後一行給出 verdict。
FAIL 讓 exit status 成為 2，run 停下。
WARN 不改 exit status。

## 1. The Lifecycle Runs One Way

- **規則**：app dir 的 lifecycle record 允許這個 command 執行。
  沒有 code files 的 app dir 只接受 `vibe`。
  `vibe` 需要 phase 是 `vibe`，或沒有 phase。
  `reverse` 需要一份沒有 `update` 也沒有 `doc` 的 history。
  `update` 與 `doc` 需要 app documents。
  `doc` 也需要 lifecycle record 裡的 code hashes，或 prompt 裡的 requirement。
- **原因**：第一次 `reverse` 之後，app documents 給出設計；`update` 或 `doc` 之後，它們帶著原始碼看不出來的決定。
  這時的 `vibe` 或第二次 `reverse` 會刪掉這些決定。
  這些決定是使用者接受的問題、使用者否決的替代方案，或 `doc` 記下的缺陷。
  第一次 `update` 之後，只有 `doc` 改 app documents，而且它改的是 app dir 裡的檔。
- **例外**：adopted 的 app dir 有 code files，但沒有 lifecycle record。
  script 給出一則 WARN 與它的 phase：app documents 在時是 `reverse`，不在時是 `vibe`。
  接著由 Step 0 寫出 lifecycle record。
- **結果**：FAIL。
- **對**：在 phase 為 `reverse` 的 app dir 上 `--command update`。
- **錯**：在 history 有 `update` 的 app dir 上 `--command reverse`。
- **訊息**：`[FAIL] rule 1: app - reverse is refused after an update or a doc: the documents carry decisions that the source cannot show, run doc`。

## 2. Each Command Tells When the Code Moved

- **規則**：lifecycle record 有 code hashes 時，code files 的 hash 與它們相同。
  script 執行 `code_hashes.py --compare`，並給出它的結果。
- **原因**：只有 `doc` 把修改寫進 app documents 時，文件才跟上程式碼。
  使用者必須知道程式碼在文件之後改過。
- **例外**：沒有 code hashes 的 lifecycle record。
- **結果**：WARN。
- **對**：最後一次 `doc` 之後沒有 code file 改過。
- **錯**：最後一次 `doc` 之後 `server.js` 改過。
- **訊息**：`[WARN] rule 2: app - the code moved since the documents last caught up with it: changed server.js: doc writes it into the documents`。

## 3. A Deploy Names Its Targets from the Targets List

- **規則**：`deploy` 給出一個或多個 target，每一個都是 skill config 的 targets list 裡的名稱，或 `all`。
- **原因**：deploy 寫到另一台電腦，所以它不是預設。
  prompt 裡的路徑不在使用者檢查過的 targets list 上。
- **例外**：`deploy` 以外的 command。
- **結果**：FAIL。
- **對**：`--command deploy --target lab-pc`，而 targets list 有 `lab-pc`。
- **錯**：沒有 target 的 `--command deploy`，或 `--target C:/apps/x`。
- **訊息**：`[FAIL] rule 3: deploy names no target - give the name of a target, or all: lab-pc, home-pc`。

## 4. Reverse and Doc Run on macOS and Linux Only

- **規則**：對 `reverse` 與 `doc` 而言，這台電腦的 platform 是 macOS 或 Linux。
- **原因**：這兩個 command 讓 c4 skill 做出 C4 model，而 c4 skill 只在 macOS 與 Linux 上執行。
- **例外**：其他 command。
- **結果**：FAIL。
- **對**：在 macOS 上 `--command doc`。
- **錯**：在 Windows 上 `--command reverse`。
- **訊息**：`[FAIL] rule 4: the platform is win32 - reverse has the c4 skill draw the C4 model, which runs on macOS and Linux only: run it on a Mac or on Linux`。

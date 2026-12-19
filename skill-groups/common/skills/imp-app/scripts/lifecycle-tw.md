# imp-app Lifecycle Record Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：adopted、app dir、code hashes、entry、gate、history、lifecycle record、note、phase、rule doc、rule script、Run Number、target。

這些規則說明 `imp-app` skill 的 `lifecycle.py` 在把一筆 entry 寫進 lifecycle record（app dir 裡的 `.imp-app.json`）之前，怎麼檢查它。
`lifecycle.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在你改一條規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_lifecycle.py`：它以本檔的例子檢查 script。

除了 `test` 與 `start`，每個 command 在結尾執行這個 script。
對 adopted 的 app dir，Step 0 也執行它，但 `test` 與 `start` 不執行：

```
python lifecycle.py --app-dir artifacts/InvCov --command update --run 261129.2 --note "Added a Swap button."
python lifecycle.py --app-dir artifacts/InvCov --command deploy --run 261129.2 --note "Copied to the lab PC." --target lab-pc
python lifecycle.py --app-dir artifacts/InvCov --command adopted --run 261129.2 --note "Found server.js and docs/." --phase reverse
```

script 在 `history` 的最後加一筆 entry。
這筆 entry 有 `command`、`at`、`run` 與 `note`，deploy 還有 `target`。
script 把 `phase` 設成這個 command。
deploy 不改 phase，`adopted` 設成 `--phase` 給的 phase。
script 不改其他的 key，例如 `code_hashes.py` 寫的 code hashes。
它不檢查 command 的先後順序，因為 gate 在 Step 0 已經檢查過。

每條規則給出編號、規則、原因、例外、結果與例子。
一筆 entry 不合某條規則時，script 不寫 lifecycle record，並給出一則訊息。
FAIL 讓 exit status 為 2。

## 1. The Command Writes the Lifecycle Record

- **規則**：`--command` 是 `adopted`、`vibe`、`reverse`、`update`、`deploy` 或 `doc`。
- **原因**：`test` 與 `start` 不改 code file，也不改 app document，所以它們不改 phase。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--command update`。
- **錯**：`--command test`。
- **訊息**：`[FAIL] rule 1: test - test and start change no code file and no app document, so they write no entry`。

## 2. The Lifecycle Record Is There, or the Command Starts It

- **規則**：app dir 存在，而且它有一份 lifecycle record，裝著一個帶 list `history` 的 JSON 物件。
  只有第一次 `vibe` 與 `adopted` 會開始一份 lifecycle record，而 `adopted` 只用於沒有 lifecycle record 的 app dir。
- **原因**：不是第一個的 command，在 Step 0 從 lifecycle record 讀出它的 phase。
  lifecycle record 不在時，gate 找不到 phase。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--command update`，而 app dir 有 `.imp-app.json`。
- **錯**：`--command update`，而 app dir 沒有 `.imp-app.json`。
- **訊息**：`[FAIL] rule 2: .../app/.imp-app.json - no lifecycle record: only a first vibe, or adopted in Step 0, starts it`。

## 3. The Entry Gives Its Run Number and Its Note

- **規則**：`--run` 是 Run Number `{yymmdd}.{N}`，而且 `--note` 不是空的。
- **原因**：這筆 entry 說明做這個 command 的 run，以及這個 command 做的事。
  後面的 run 讀 history，找出前面 command 做的事。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--run 261129.2 --note "Added a Swap button."`。
- **錯**：`--run 261129 --note "Added a Swap button."`。
- **訊息**：`[FAIL] rule 3: --run 261129 - a Run Number is {yymmdd}.{N}`。

## 4. A Deploy Gives Its Target, and Adopted Gives Its Phase

- **規則**：`deploy` 有 `--target`，其他 command 沒有。
  `adopted` 有 `--phase`（`vibe` 或 `reverse`），其他 command 沒有。
- **原因**：deploy 不改 phase，它的 entry 說明 app 去了哪個 target。
  adopted 的 app dir 的 phase 是 `gate.md` 規則 1 給的那一個。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--command deploy --target lab-pc`。
- **錯**：`--command deploy`。
- **訊息**：`[FAIL] rule 4: a deploy names its --target, and only a deploy has one`。

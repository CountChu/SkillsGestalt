# Step Saver Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：Checkpoint Dir、findings file、model、save、rule doc、rule script、run record、Run Number、skill group、step file、step saver、Temp Dir、Working Dir。

這些規則說明 step saver `save_step.py` 在寫出 Run Number、step file 或 run record 之前，怎麼檢查這次寫入。
`save_step.py` 是這些規則的 rule script，本檔是它的 rule doc。
[run-data-rules.md](../rules/run-data-rules.md) 寫出一次執行把資料寫在哪裡。
本檔的「The Shape of the Run Data」一節給出 script 寫出的資料的形狀。
只在你改一條規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_save_step.py`：它以本檔的例子檢查 script。

每個 skill 的 Step 0 以 `--new-run` 取得 Run Number。
每個 step 以 `--run` 與 `--step` 存下它的輸出並更新 run record：

```
python save_step.py --skill chinese --new-run --prompt "/chinese a.md" --model "claude-opus-5-5"
python save_step.py --skill c4 --run 261128.3 --step 2 --set dsl=workspace.dsl --json views=4
python save_step.py --skill c4 --run 261128.3 --step 6 --last
```

當一個 command 再做一次時，它的 step 以 `--append` 在它的 step file 加一筆。
做出名稱帶編號的檔的 command，以 `--next-k` 取得編號 `{K}`，script 不寫任何檔：

```
python save_step.py --skill imp-app --run 261129.2 --step 3 --append updates=@checkpoints/imp-app/261129.2/step_3-updates.json
python save_step.py --skill imp-app --run 261129.2 --next-k "update-{K}-probes.txt" --next-k "update-{K}-server.log"
```

`--json` 或 `--append` 的值是 JSON，或是 `@` 加上一個裝著 JSON 的檔的路徑。
值裡有文字時，把值寫進一個檔，再以 `@` 給出這個檔的路徑。
Windows PowerShell 5.1 把參數交給 Python 之前，會去掉參數裡的雙引號。
所以像 `--json confirmed='["a", "b"]'` 這樣的參數在 bash 可以運作，在 Windows PowerShell 5.1 卻會失敗。
把這個檔放在這次執行的 Working Dir，名稱是 `step_<N>-<key>.json`，例如 `step_2-confirmed.json`。
給出它從目前目錄算起的路徑，和 `--summary` 一樣。
沒有文字的值，例如 `true`、`3` 或 `[]`，可以直接寫在參數裡。

script 從 skill 的 `SKILL.md` 的 CONFIGURATION 一節找出 Working Dir。
用 Checkpoint Dir 的 skill 把 step file 寫在 `checkpoints/<skill>/<run>/`，用 Temp Dir 的 skill 寫在 `temp/<skill>/<run>/`。
沒有 Working Dir 的 skill 不寫 step file，存檔只更新它的 run record。

## The Shape of the Run Data

- **一次執行的 Run Number 是 `{yymmdd}.{N}`。**
  `{yymmdd}` 是這次執行開始的日期。
  `{N}` 是這個 skill 在那一天的執行序號，從 1 開始。
  `--new-run` 立刻寫出 run record，所以另一次執行不會取得同一個編號。
- **step N 的 step file 是 Working Dir 中的 `step_{N}.yaml`。**
  它只包含它那個 step 的輸出。
  它不包含 step 的標題，也不包含時間。
  存檔會取代同一個 step 之前一次存檔寫的 step file。
  帶 `--append` 的存檔保留這個 step file，並把這一項加在它那個 key 的 list 最後。
  它只改它給的那幾個 key。
- **Working Dir 的檔可以在名稱裡帶編號 `{K}`，例如 `update-{K}-probes.txt`。**
  `{K}` 是符合 `--next-k` 某個 pattern 的檔裡最大的 `{K}` 加 1，沒有檔符合時是 1。
  一個 command 一起做出的檔符合同一個 `--next-k` 的那幾個 pattern，並取得同一個 `{K}`。
  所以同一次 run 後面的 command 不會再寫一次前面 command 的檔。
- **一次執行的 run record 是 `database/skill-runs/{skill}/{yymmdd}.{N}.yaml`。**
  它不引用 step file，而且和 Working Dir 有同一個編號。
- **run record 有下列欄位：**
  - `skill`：skill 的名稱。
  - `run`：這次執行的編號 `{yymmdd}.{N}`。
  - `prompts`：一份清單，這次執行做的每個 command 一個項目。
  - `result`：執行完成最後一個 step 時是 `completed`，在那之前是 `stopped`。
  - `stopped_at`：只在 `result` 是 `stopped` 時寫，是沒有完成的 step，例如 `step_3`。
  - `stopped_reason`：只在執行停下的那個 step 的存檔給了 `--stopped` 時寫，是它給的原因。
    沒有 step file 的 skill，run record 也保留這個原因。
  - `end`：只在 `result` 是 `completed` 時寫，是最後一個 command 的最後一個 step 停下的時間。
- **`prompts` 的每個項目有下列欄位：**
  - `prompt`：canonical skill invocation，也就是 [report-md-rules.md](../rules/report-md-rules.md) 中的 `{USER_PROMPT}`。
  - `model`：執行這個 command 的 AI 模型。
  - `begin`：這個 command 加上它的項目的時間，在它的第一個 step 開始時。
- **只做一個 command 的執行，也有一份 `prompts` 清單，裡面有一個項目。**
  接續之前已開始的一次執行的後一個 command，例如 asd-ste 的 `replace` command，是那次執行的另一個 command，把它的項目加進清單。
  它重新寫出 `result: stopped` 與 `stopped_at`，並移除 `end`，直到它的最後一個 step 再寫出它們。
  skill 的一個 command 取得新的 Run Number 時，它寫出一份新的 run record。
- **script 以 `yyyy-MM-dd HH:mm:ss` 的格式寫出每個時間，從本機的系統時鐘讀取。**
- **每次存檔都重新寫出 `stopped_at`。**
  如果這個 step 完成了，而且不是最後一個 step，`stopped_at` 是下一個 step。
  如果執行在這個 step 停下，`stopped_at` 是這個 step，而 `stopped_reason` 是 `--stopped` 給的原因。
  之後的存檔會移除 `stopped_reason`。
  最後一個 step 的存檔加上 `--last`，寫出 `result: completed` 與 `end`，並移除 `stopped_at`。
  所以執行在最後一個 step 之前停下、沒有寫出結果時，它的 run record 會說出它停在哪一個 step。
- **run record 不記每個 step 的時間。**
  它沒有 step 的清單。
- **有 `prompt` 與 `steps` 欄位的 run record，是 2026-11-28 之前的執行的格式。**
  照原樣留著。

## The Rules

每條規則給出編號、規則、原因、例外、結果與例子。
一次寫入不合某條規則時，script 不寫任何檔，並給出一則訊息。
FAIL 讓 exit status 成為 2。
WARN 不擋下寫入：script 照樣寫入、給出訊息，而 exit status 是 0。

## 1. The Skill Is in a Skill Group

- **規則**：`--skill` 給出 `config.yaml` 的 `skillGroups` 中某個 skill group 的 skill 名稱。
- **原因**：script 從這個 skill 的 `SKILL.md` 讀出 Working Dir，並把 run record 寫在這個 skill 的目錄。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--skill chinese`。
- **錯**：`--skill chineese`。
- **訊息**：`[FAIL] rule 1: chineese - no skill group of skillGroups in config.yaml has this skill: give the name of a skill`。

## 2. A New Run Gives Its Prompt and Its Model

- **規則**：`--new-run` 有 `--prompt` 與 `--model`。
- **原因**：run record 的 `prompts` 第一項有這個 command 的 canonical skill invocation 與 AI model。
  script 從時鐘讀出時間。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--new-run --prompt "/chinese a.md" --model "claude-opus-5-5"`。
- **錯**：`--new-run --prompt "/chinese a.md"`。
- **訊息**：`[FAIL] rule 2: a new run needs --prompt, the canonical skill invocation, and --model`。

## 3. A Save Names a Run That Has a Run Record

- **規則**：存檔有 `--run` 與 `--step`，而 `--run` 是一個有 run record 的 Run Number `{yymmdd}.{N}`。
- **原因**：存檔更新 Step 0 寫出的 run record。
  沒有它，這次存檔就沒有 run。
- **例外**：無。
- **結果**：FAIL。
- **對**：Step 0 取得 Run Number `261128.3` 之後，`--run 261128.3 --step 2`。
- **錯**：`--run 261128.9 --step 1`，而沒有任何 run 是這個編號。
- **訊息**：`[FAIL] rule 3: --run 261128.9 - demo has no run record database/skill-runs/demo/261128.9.yaml: Step 0 gets the Run Number with --new-run`。

## 4. A Prompt and a Model Go Together

- **規則**：有 `--prompt` 的存檔也有 `--model`，有 `--model` 的存檔也有 `--prompt`。
- **原因**：接續一次 run 的後一個 command，第一次存檔時在 `prompts` 加一項，這一項有這兩個值。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--run 261128.3 --step 0 --prompt "/asd-ste replace doc.md" --model "claude-opus-5-5"`。
- **錯**：`--run 261128.3 --step 0 --prompt "/asd-ste replace doc.md"`。
- **訊息**：`[FAIL] rule 4: --prompt and --model go together: give both, or neither`。

## 5. A Skill Without a Working Dir Gives No Outputs

- **規則**：沒有 Working Dir 的 skill，存檔時沒有 `--set`、`--json`、`--summary` 與 `--append`。
- **原因**：輸出寫進 step file，而 step file 在 Working Dir 裡。
  這樣的 skill 只更新它的 run record。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--skill chinese --run 261128.4 --step 2`。
- **錯**：`--skill chinese --run 261128.4 --step 2 --set twin=a-tw.md`。
- **訊息**：`[FAIL] rule 5: chinese has no Working Dir, so a step file has no place: give no --set, --json, --summary or --append`。

## 6. A Run in a Different Run Is of a Skill Without a Working Dir

- **規則**：`--in-run <skill>/<run>` 給沒有 Working Dir 的 skill 用，並指名另一個 skill 的一次 run。
  那次 run 的 Working Dir 存在。
- **原因**：照 run-data-rules.md，沒有 Working Dir 的 skill 可以在另一個 skill 的 run 裡執行。
  它的檔放進那次 run 的 Working Dir，它保留自己的 run record。
- **例外**：無。
- **結果**：FAIL。
  新 run 的 JSON 以 `in_run_dir` 給出那個 Working Dir。
- **對**：`--skill chinese --new-run ... --in-run imp-app/261128.2`。
- **錯**：`--skill c4 --new-run ... --in-run imp-app/261128.2`，因為 c4 有自己的 Working Dir。
- **訊息**：`[FAIL] rule 6: --in-run imp-app/261128.2 - only a skill with no Working Dir operates in a run of a different skill, and that run must have a Working Dir: give <skill>/<yymmdd.N> of a run that is there`。

## 7. The Findings File Is a JSON Object

- **規則**：`--summary` 給出一份裝著 JSON 物件的 findings file。
- **原因**：step file 取得 findings file 的路徑與 verdict，script 從那個物件讀出它們。
- **例外**：沒有 `--summary` 的存檔。
- **結果**：FAIL。
- **對**：`--summary step_3-findings.json`，而這個檔裝著 `{"verdict": "PASS"}`。
- **錯**：`--summary none.json`，而這個檔不存在。
- **訊息**：`[FAIL] rule 7: none.json - cannot read the findings file: ...`。

## 8. Each Value Is key=value, One Time

- **規則**：每個 `--set` 與 `--json` 都是 `key=value`，`--json` 的值是 JSON，或是 `@` 加上一個裝著 JSON 的檔，而且沒有一個 key 同時在 `--summary` 與 `--set` 或 `--json` 裡。
- **原因**：script 在 step file 裡每個 key 只寫一次。
  讀不懂的值，或同一個 key 的第二個值，會在沒有訊息的情況下改掉 step file。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--set source=a.md --json count=3 --json confirmed=@step_2-confirmed.json`，而這個檔裝著 `["asd/old", "top.log"]`。
- **錯**：`--set oops`。
- **訊息**：`[FAIL] rule 8: oops - not key=value`。
- **錯**：`--json confirmed=@none.json`，而這個檔不在。
- **訊息**：`[FAIL] rule 8: confirmed - cannot read @none.json: ...`。

## 9. An Appended Item Goes Into a List

- **規則**：每個 `--append` 都是 `key=value`，它的值是 JSON，或是 `@` 加上一個裝著 JSON 的檔，而且這次存檔有 step file。
  這個 key 不同時在 `--set`、`--json` 或 `--summary` 裡。
  同一個 key 的每個 `--append` 各加一項，照參數的順序。
  在已有的 step file 裡，這個 key 的值是一個 list，或者沒有這個 key。
- **原因**：一個 command 再做一次時，它的 step 加一筆，並保留之前幾次的那幾筆。
  如果一項加進不是 list 的值，step file 會在沒有訊息的情況下改變。
  一個 key 同時在 `--append` 與 `--set` 裡，也會在沒有訊息的情況下改掉它。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--append updates=@step_3-updates.json`，這個檔裝著 `{"n": 2}`，而 `step_3.yaml` 的 `updates` 有一項。
- **錯**：`--append appDir=@step_1-appDir.json`，這個檔裝著 `{"n": 1}`，而 `step_1.yaml` 裝著 `appDir: x`。
- **訊息**：`[FAIL] rule 9: appDir - checkpoints/demo/261129.1/step_1.yaml holds a value that is not a list: --append adds an item only to a list`。

## 10. A Pattern of --next-k Gives {K} One Time

- **規則**：`--next-k` 與 `--run` 一起給、不給 `--step`，用於有 Working Dir 的 skill。
  每個 pattern 有一次 `{K}`，而且是 Working Dir 裡一個檔或一個目錄的名稱。
  pattern 裡的 `*` 是任何一段文字，或沒有文字。
- **原因**：script 找出符合 pattern 的名稱裡的編號，並印出下一個編號。
  沒有 `{K}` 的 pattern，或帶目錄部分的 pattern，沒有編號可找。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--next-k "update-{K}-probes.txt"`、`--next-k "vibe-{K}-*"` 或 `--next-k "doc-{K}/"`。
- **錯**：`--next-k "update-probes.txt"`。
- **訊息**：`[FAIL] rule 10: update-probes.txt - a pattern gives {K} one time, and is the name of one file or directory in the Working Dir, for example update-{K}-probes.txt`。

## 11. A Save of Step 0 Without a Prompt Goes Into a New Run

- **規則**：存檔有 `--step 0` 而沒有 `--prompt` 時，它那次 run 的 run record 有 `result: stopped`，且 `stopped_at` 是 `step_0` 或 `step_1`。
- **原因**：Step 0 以 `--new-run` 取得新的 Run Number，之後 run record 有 `stopped_at: step_0`。
  run record 是別的狀態時，這次存檔就寫進了另一次 run，例如另一個 session 的 run。
  在這條規則之前，這樣的存檔把另一個 session 已完成的 run 改成了 `stopped`。
- **例外**：有 `--prompt` 與 `--model` 的存檔。
  接續這次 run 的 command，例如 asd-ste 的 `replace` command，在 `prompts` 加上它的一項。
  因此，它的 Step 0 可以再次打開一次已完成的 run。
- **結果**：FAIL。
- **對**：`--new-run` 取得 Run Number `261128.3` 之後，`--run 261128.3 --step 0 --set source=a.md`。
- **對**：`--run 261128.3 --step 0 --prompt "/demo replace x" --model "claude-opus-5-5"`，而這次 run 有 `result: completed`。
- **錯**：`--run 261128.3 --step 0 --set source=a.md`，而這次 run 有 `result: completed`，或它停在 `step_3`。
- **訊息**：`[FAIL] rule 11: --run 261128.3 --step 0 - the run record has result completed: a save of Step 0 without --prompt goes only into a run that Step 0 started, with result stopped and stopped_at step_0 or step_1 - get a new Run Number with --new-run, or give --prompt and --model for a command that continues the run`。

## 12. A Save Into a Completed Run Keeps It Completed

- **規則**：一次 run 的 run record 有 `result: completed` 時，存進這次 run 的存檔有 `--last` 或 `--prompt`。
- **原因**：沒有 `--last` 的存檔寫出 `result: stopped` 與 `stopped_at`。
  有些 step 在最後一個 step 之後執行，並再次存進已完成的 run。
  例如，一個 step 套用使用者在報告中指名的條目。
  沒有 `--last` 時，run record 說這次 run 停下了，但它其實已完成。
- **例外**：有 `--prompt` 與 `--model` 的存檔：接續這次 run 的 command 在它的最後一個 step 之前都寫 `result: stopped`。
- **結果**：WARN。
  script 照樣寫出 step file 與 run record。
- **對**：`--run 261128.3 --step 6 --last`，而這次 run 有 `result: completed`。
- **錯**：`--run 261128.3 --step 6`，而這次 run 有 `result: completed`。
- **訊息**：`[WARN] rule 12: --run 261128.3 --step 6 - the run record has result completed, and this save has no --prompt and no --last: it sets the result to stopped - give --last to keep it completed, or --prompt and --model for a command that continues the run`。

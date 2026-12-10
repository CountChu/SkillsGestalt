# c4 Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：gate、platform、rule doc、rule script、session、Windows。

這些規則說明 c4 skill 的 `gate.py` 在一次 run 開始工作之前，怎麼檢查這台電腦。
`gate.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在你改一條規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_gate.py`：它以本檔的例子檢查 script。

c4 skill 的 Step 0 執行這支 script，script 不寫任何檔：

```
python gate.py
```

每條規則給出編號、規則、原因、例外、結果與例子。
每條規則給出一行 `[PASS]`，或每個問題一則訊息。
最後一行給出 verdict。
FAIL 讓 exit status 成為 2，run 停下。

## 1. The Skill Runs on macOS and Linux Only

- **規則**：這台電腦的 platform 是 macOS 或 Linux。
- **原因**：**open_viewer.py** 以 process tools 找出執行中的伺服器，並在獨立的 session 中啟動伺服器。
  Windows 沒有這種 session。
- **例外**：無。
- **結果**：FAIL。
- **對**：`python gate.py --platform darwin`，或 `--platform linux`。
- **錯**：`python gate.py --platform win32`。
- **訊息**：`[FAIL] rule 1: the platform is win32 - the c4 skill runs on macOS and Linux only: run it on a Mac or on Linux`。

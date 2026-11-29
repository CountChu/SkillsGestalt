# gen-rsdc-skill Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：fingerprint、gate、hash、RSDC、RSDC Checker、RSDC standard、RSDC template、rule doc、rule script、SHA-256、Source Scanner、twin。

這些規則說明 `gen-rsdc-skill` skill 的 `gate.py` 怎麼檢查一次 run 不可以改的檔。
`gate.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在你改一條規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_gate.py`：它以本檔的例子檢查 script。

本 skill 的 Step 0 以 `--record` 執行這支 script，Step 12 以 `--compare` 執行它。
script 不寫任何檔：

```
python gate.py --record
python gate.py --compare <Working Dir>/step_0.yaml
```

`--record` 以 JSON 給出每個檔的 fingerprint，Step 0 把它放進 `step_0.yaml` 的 `fingerprints`。
`--compare` 拿 `step_0.yaml` 的每個 fingerprint 與檔案現在的內容比對。
fingerprint 是檔案的 SHA-256 hash 的前 12 個字元。

每條規則給出編號、規則、原因、例外、結果與例子。
每條規則為每個檔給出一行 `[PASS]` 或 `[FAIL]`。
最後一行給出 verdict。
FAIL 讓 exit status 成為 2。

## 1. The Run Does Not Change the Guarded Files

- **規則**：這份清單的每個檔，在 Step 12 的 fingerprint 與在 Step 0 的相同。
  清單：RSDC standard、RSDC template 與它的 twin、Source Scanner 與 RSDC Checker。
- **原因**：這些檔說明 RSDC 有哪些項目，以及檢查怎麼檢查它。
  一次 run 改了這些檔之一時，RSDC 的問題可能通過檢查。
  如果你認為某個檢查不對，告訴使用者。
  使用者在另一次修改中改它。
- **例外**：無。
- **結果**：FAIL。
  Step 12 把每一行 `[FAIL]` 寫進 MD report，並顯示給使用者。
- **對**：清單中沒有任何檔在 Step 0 與 Step 12 之間改變。
- **錯**：這次 run 在 Step 9 改了 `check_rsdc.py`。
- **訊息**：`[FAIL] rule 1: scripts/check_rsdc.py changed during the run (570042d47f4e -> 1a2b3c4d5e6f) - the run must not change the RSDC Checker: tell the user, and settle the change in a change of its own`。

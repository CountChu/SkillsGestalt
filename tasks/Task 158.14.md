# Task 158.14 - check_rsdc.py 現有的檢查加上編號，寫進 rule doc 與 test

**Status**：
- 完成——`check_rsdc.py` 的每個檢查都有編號，規則 1 到 42，寫進 `check_rsdc.md`、twin 與 `test_check_rsdc.py` 的 61 個例子；訊息以 `rule N:` 開頭，FAIL 行寫出修法；docstring 縮成用法。

**Goal**：
- `check_rsdc.py` 現有的約 110 項檢查都有規則編號，訊息帶 `rule N`，寫進 [check_rsdc.md](../skill-groups/common/scripts/check_rsdc.md) 與 twin。
  - 每條規則寫出原因、例外、結果、對錯例子與訊息，照 [[Task 158.7]] 寫的規則 1 到 3。
  - `test_check_rsdc.py` 對每條規則有對錯例子。

**Raised**：
- 2026-11-28，使用者在 [[Task 158.7]] 結案時決定另開：它只替新加的三條規則寫了 rule doc 與 test，現有的約 110 項還沒有編號。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.7]] - check_rsdc.py 加檢查 | 它加了規則 1 到 3、`check_rsdc.md` 與 `test_check_rsdc.py`，本 task 接著替現有的檢查編號。 |
| [[Task 158.13]] - 整理 rule script 與 rule doc 的呼叫時機 | `check_rsdc.md` 是它的表要列的 rule doc 之一。 |

## 1. 背景

- `check_rsdc.py` 有約 1900 行、三種 mode，約 110 項檢查分在 20 個函式；`Report` 類別每項印一行 `[PASS]`、`[FAIL]` 或 `[WARN]`。
- [[Task 158.7]] 的 Step 2 加了規則 1 到 3：`--forbid`、`--record-hash` 與 `--verify-hash`、第 2 章的名稱；只有這三條有編號，其他的由 script 的 docstring 寫出。
- [[Task 158.5]] 與 [[Task 158.2]] 的做法：rule script 旁邊有 rule doc、twin 與 test script，訊息帶 `rule N`，改了就跑 test。

## 2. 結論

- 做到的：
  - `check_rsdc.py` 的每個檢查都有編號，規則 1 到 42，照 mode 再照函式分組：
    - 規則 1 到 3 是 [[Task 158.7]] 加的 `--forbid`、hash 與第 2 章的名稱。
    - 4 與 5 是 `--standard`，6 到 13 是 pair，14 到 17 是 `--skill`。
    - 18 到 30 是一份 RSDC 的文字，31 到 36 是它的 Dataflow，37 到 42 是它的 C4 model。
    - 同一件事只有一個編號：一份 RSDC 的 BOM、fence 與舊式 placeholder 用規則 6，`--skill-name` 用規則 14。
  - 每行訊息以 `rule N:` 開頭；`Report.check` 多了 `fix`，FAIL 行在冒號之後寫出修法。
  - [check_rsdc.md](../skill-groups/common/scripts/check_rsdc.md) 與 twin 寫出每條規則的原因、例外、結果、對錯例子與訊息，`check_ste.py --ste` 給 PASS。
  - `test_check_rsdc.py` 有 61 個例子，每條規則都有對的與錯的例子。
  - docstring 由 114 行縮成 49 行：用途、各 mode 的參數與規則範圍、template、輸出、路徑與結束碼，規則只寫在 rule doc。
  - caller 只看行首與結束碼，所以不必改；10 份 README 與 twin 重記 `check_rsdc.py`。
  - 不寫 CHANGES.md 的 entry：repo 裡沒有別的檔比對訊息的字，Forge 沒有事要做。
- 驗證：
  - 「5. 驗證」第一條：每個 Step 都把它的每條規則改壞程式一次，共 45 次，每次都有對應的例子失敗。
  - 「5. 驗證」第二條：`--standard`、4 份 RSDC 只給 `--rsdc` 與給 `--tw`、imp-home 與 compile-skill 的 `--skill` 都跑了，沒有一行不帶編號；FAIL 只有改之前就有的兩個，見下面。
  - `run_tests.py` 與 7 個 skill 的 `run_skill_checks.py` 都沒有 failure。
- 沒做到的：
  - `experiment/` 的 UnitConv173-RSDC 不是 STE，給規則 27 的 FAIL；它是 imp-app 的 test app，[[Task 141]] 已記下，下一次 test 會重做。
  - compile-skill 的 `SKILL.md` 沒有連到 `SkillCompiler-RSDC.md`，給規則 17 的 FAIL；與 [[Task 158.7]] 記下的第 2 章少三個名稱一起，留給 compile-skill。
  - check-rsdc 的 `SKILL.md` L276–299 把這些檢查另寫了 9 項，縮短交給 [[Task 158.12]]。
  - `test_check_rsdc.py` 要跑約 80 秒，因為一份 RSDC 的例子都跑 `structurizr` 與 STE；使用者選了照實跑，嫌慢時再改成平行跑。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 現有每項檢查的位置、它查什麼、FAIL 或 WARN，與它的訊息。
  見表 1。
- ✅ 哪些 skill 讀 `check_rsdc.py` 的訊息：訊息改成帶 `rule N` 時，誰要跟著改。
  沒有人要跟著改，見表 1 下面的說明。

### 收集的資料

- `check_rsdc.py` 有 2013 行；`Report` 的 `ok`、`fail`、`warn` 與 `check` 共有 117 處呼叫，其中 8 處是規則 1 到 3，其他 109 處沒有編號。
  一處呼叫在迴圈裡可以印出很多行。

**表 1：沒有編號的檢查，照 mode 與函式**

| Mode | 函式 | 呼叫 | 查什麼 |
| --- | --- | --- | --- |
| `--standard` | `check_version`、`check_pins` | 3 | template 與 twin 記下的 standard 版本與 fingerprint |
| `--rsdc` | `check_rsdc` | 19 | 沒有 placeholder 與 instruction、標題、連到 standard 與 template、四章標題、section 的編號與順序 |
| `--rsdc` | `check_requirements`、`check_forward`、`check_context`、`check_ste`、`check_goals`、`check_tables` | 18 | 第 1 章沒有寫程式碼、forward reference、System Context、STE、goals 表、其他表 |
| `--rsdc` | `check_dataflow`、`check_rw_table`、`check_defect`、`check_link_styles` | 17 | Dataflow 的 stage、read/write 表、data-types.md 的兩種 defect、圖的線型 |
| `--rsdc` | `check_views`、`check_c4`、`check_c4_views`、`check_c4_relationships` | 15 | Containers 與 Components 的 view、與 C4 model 比對 |
| `--tw` | `check_pair`、`check_shared_wording` | 22 | twin 逐行對照英文、共用句與 template 的 twin 一致、keep-English |
| `--skill` | `check_skill` | 13 | SKILL.md 引用 RSDC 的 section 與名稱 |

- 誰讀訊息：check-rsdc、gen-rsdc-app、gen-rsdc-skill、imp-home 與 imp-app 的 SKILL.md 只看行首的 `[PASS]`、`[FAIL]`、`[WARN]` 與結束碼，沒有比對訊息的字；`renumber_rsdc.py` 只 import 它的 regex。
  - test 裡只有 `test_check_rsdc.py` 比對訊息；`test_check_change_tree.py` 與 gen-rsdc-skill 的 `test_gate.py` 只寫到檔名。
  - 所以訊息加上 `rule N:` 不必改 caller。
- check-rsdc 的 `SKILL.md` L276–299 把這些檢查另寫了 9 項，是一份重複的說明。
- Step 2 動手前在 repo 跑了一次：`--standard` 與 4 個 pair 都 PASS；`--skill` 對 imp-home PASS，對 compile-skill 有 1 個 FAIL：它的 `SKILL.md` 沒有連到 `SkillCompiler-RSDC.md`。
  asd-ste 也有 FAIL，但 `ReviewPage-RSDC.md` 是它擁有的 app RSDC，它不引用 RSDC，`--skill` 本來就不對它跑。
- Step 3 動手前，只給 `--rsdc` 對 repo 的 4 份 RSDC 各跑一次，各約 3 到 5 秒：ReviewPage、SkillCompiler 與 Home 都 PASS；`experiment/` 的 UnitConv173 不是 STE，給 1 個 FAIL，[[Task 141]] 已記下。

### 要問使用者的問題

- ✅ 怎麼分組編號：照 mode 與函式，或照 RSDC 的章節。
- ✅ 一次全部編號，還是分批。

### 使用者的回答

- Step 1 分兩輪問了 8 題：
  - 分組：照 mode，再照函式；`--rsdc` 那一組再照函式分小節。
  - 大小：相關的檢查合成一條，約 35 條；訊息仍寫出哪裡錯。
  - 分批：照 mode 分成幾個 Step，每個 Step 各自 commit、各自跑 test。
  - test：每條規則有對的與錯的例子，用真的 RSDC 的複本，改壞一處當錯的例子。
  - 規則 1 到 3 保留，新的從 4 開始編。
  - check-rsdc 的 `SKILL.md` L276–299 的 9 項交給 [[Task 158.12]]；本 task 只改 script、rule doc、twin 與 test。
  - docstring 縮成每個 mode 的參數與結束碼，規則只寫在 `check_rsdc.md`。
  - `[PASS]` 行也帶 `rule N:`。
- Step 2 分兩輪問了 8 題：
  - 三組合成 14 條：`--standard` 是規則 4 與 5，`--tw` 是規則 6 到 13，`--skill` 是規則 14 到 17。
  - 一條規則可以有 FAIL 也有 WARN，rule doc 的「結果」分開寫；哪個是 FAIL 照現在的程式，不改。
  - 訊息前面加 `rule N:`，FAIL 行在冒號之後補上修法；PASS 與 WARN 的字不動。
  - `check_version` 與 `check_pins` 讀不到時以 exit 2 停下的 5 處不編號，寫進規則的「例外」。
  - 「RSDC 不提 skill 的名字」在 `--skill` 與 `--skill-name` 兩處都用規則 14。
  - test 用 `RSDC-Standard.md` 與 RSDC template pair、ReviewPage pair，與 imp-home 的 `SKILL.md`、README 與 Home-RSDC 的複本。
  - compile-skill 的 FAIL 寫進資料，不在本 task 修。
  - commit 寫 No Forge change，Step 5 再看要不要 CHANGES.md 的 entry。
- Step 3 分兩輪問了 8 題：
  - 合成 13 條，規則 18 到 30：18 template 的 placeholder 與說明行、19 header quote、20 title 與 twin 的連結、21 章與節的編號、22 template 的節、23 標題與 bullet 的寫法、24 第 1 章、25 forward reference、26 System Context、27 STE、28 goals 表、29 component 與 stage、30 Verification Obligations。
  - 一份 RSDC 的 BOM、fence 與舊式 placeholder 用規則 6，標題改成「The Script Can Read Each File」。
  - test 照實跑 structurizr 與 STE，接受較慢。
  - 對的例子用 SkillCompiler-RSDC 與它的 `c4/`，app 才有的用 ReviewPage-RSDC。
  - 規則 27 只寫對與錯，「not checked」寫進例外。
  - UnitConv173 不是 STE 的 FAIL 寫進資料，不修。
  - 「每個 stage 有一個 component」照函式放在規則 29。
- Step 4 分兩輪問了 7 題：
  - 合成 12 條：31 Dataflow 的外形、32 read/write 表的格子與名稱、33 誰寫與 Made from、34 `data-types.md` 的兩種 defect、35 順序那句與例外路徑、36 圖的 linkStyle、37 Containers 與 Components 嵌入的 view、38 component 與 model、39 view 與 dynamic view、40 嵌入的圖是現在的匯出、41 read/write 表與 model 的關係、42 讀得到 model。
  - 「沒有 model、沒有 structurizr、model 太舊、匯出失敗」這 4 處跳過的 WARN 自成規則 42；規則 38 到 41 的例外寫「規則 42 給 WARN 時不檢查」。
  - RSDC 裡圖的 linkStyle 另編規則 36，不併進規則 16。
  - C4 的錯的例子改 RSDC 的複本，必要時改 `workspace.dsl` 的複本；test 只比對目標規則的那一行。
  - 規則 42 只測「沒有 model」與「model 太舊」，另兩種寫進例外。
  - 這一步就把 rule doc 與 docstring 改成「每個檢查都有編號」。
  - 規則 34 的錯的例子，FAIL 與 WARN 各一個。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
  見表 1 與「使用者的回答」。
- ✅ Step 2 - `--standard`、`--tw` 與 `--skill` 三組：`check_version`、`check_pins`、`check_pair`、`check_shared_wording` 與 `check_skill` 的檢查合成規則，從 4 開始編，訊息帶 `rule N:`；寫進 `check_rsdc.md`、twin 與 `test_check_rsdc.py`。
  檢查：test 全部通過，每條規則改壞一處，對的例子會失敗；repo 的 RSDC 與 pair 沒有新的 FAIL；`check_ste.py --ste` 對 `check_rsdc.md` 給 PASS，`check_parity.py` 對 twin 沒有 FAIL。
  見日誌。
- ✅ Step 3 - `--rsdc` 的前半：`check_rsdc`、`check_requirements`、`check_forward`、`check_context`、`check_ste`、`check_goals` 與 `check_tables`，做法與檢查同 Step 2。
  見日誌。
- ✅ Step 4 - `--rsdc` 的後半：`check_dataflow`、`check_rw_table`、`check_defect`、`check_link_styles`、`check_views`、`check_c4`、`check_c4_views` 與 `check_c4_relationships`，做法與檢查同 Step 2。
  見日誌。
- ✅ Step 5 - docstring 縮成每個 mode 的參數與結束碼，`check_rsdc.md` 拿掉「其他檢查沒有編號」那段；照「5. 驗證」驗證並結案；要不要 CHANGES.md 的 entry，看訊息的改動會不會讓 Forge 有事要做。
  見結論。

## 5. 驗證

- 每條規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
- repo 現有的 RSDC 都通過，或列出要修的檔。

## 6. 知識

### 適合寫成新 topic

- ⬜ RSDC 引用自己的章節寫 `2.3` 或 `(2.3)`；`§2.3` 是別的檔引用 RSDC 的寫法，例如 `SKILL.md`，`check_rsdc.py` 的 `CITE_RE` 不把它當成 RSDC 的引用。
- ⬜ 改壞程式的檢查要在一份完整的複本裡平行跑：真的 script 不被改到，也能同時跑好幾次；用 symlink 不行，因為 `depends_on.py` 的 `find_note` 不跟著 symlink 找 template。

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-28

#### 當天摘要

- 提出
  - [[Task 158.7]] 結案時，使用者決定另開這個 sub task，替 `check_rsdc.py` 現有的檢查編號。
- Step 1：收集資料與問問題
  - `Report` 有 117 處呼叫，規則 1 到 3 佔 8 處，沒有編號的 109 處，寫成表 1；caller 只看行首與結束碼。
  - 分兩輪問了 8 題，寫成 Step 2 到 Step 5。
- Step 2：`--standard`、`--tw` 與 `--skill` 成為規則 4 到 17
  - `Report.check` 多了 `fix`；規則 2 的 Step 0 改成 Step 1，那是 [[Task 158.7]] 沒跟上的地方。
  - 29 個例子，16 次改壞程式都被抓到。
- Step 3：`--rsdc` 的前半成為規則 18 到 30
  - 一份 RSDC 的 BOM、fence 與舊式 placeholder 併進規則 6；寫 test 時發現 RSDC 的引用寫 `2.3`，不是 `§2.3`。
  - 46 個例子；改壞程式改在 common 的複本裡平行跑，15 次都被抓到。
- Step 4：Dataflow 與 C4 model 成為規則 31 到 42
  - 每個檢查都有編號；twin 把 external input 與 role 改回英文。
  - 61 個例子，其中 3 個改 `workspace.dsl` 的複本；14 次改壞程式都被抓到。

#### 當天成果

- 狀態：進行中——Step 4 完成：Dataflow 與 C4 model 的 34 處檢查成為規則 31 到 42，`check_rsdc.py` 的每個檢查都有編號；Step 5 還沒開始。
- commit：`f82daf8d`、`0c9dfa71` 與 `bed071b8`；Step 4 在 2026-11-29 commit。
- twin 用 chinese skill 的 run 261128.48 到 261128.50。

### 2026-11-29

#### 當天摘要

- Step 4 的 commit
  - Step 4 commit 成 `4a84eb34`。
- Step 5：結案
  - 動手前分兩輪問了 6 題：docstring 怎麼縮、不寫 CHANGES.md 的 entry、驗證跑哪些、兩項知識、compile-skill 的 FAIL 與 test 的速度。
  - docstring 由 114 行縮成 49 行；10 份 README 與 twin 再次重記 `check_rsdc.py`。
  - 照「5. 驗證」跑了一次，見結論。

#### 當天成果

- 狀態：完成——`check_rsdc.py` 的每個檢查都有編號，規則 1 到 42，寫進 `check_rsdc.md`、twin 與 `test_check_rsdc.py` 的 61 個例子；訊息以 `rule N:` 開頭，FAIL 行寫出修法；docstring 縮成用法。
- commit：`4a84eb34` 與這次的結案。

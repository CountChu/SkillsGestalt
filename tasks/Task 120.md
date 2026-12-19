# Task 120 - 修正 check-skill run 261114.1 找到的 4 個 checker 缺陷

**Status**：
- 完成——4 個 checker 缺陷修好了，compile-skill 4.1 與 4.2 照 Step 6 修好了，表 4 第 2、3 項另開 [[Task 122]]；使用者決定不再重新檢查就結案。

**Goal**：
- 修好 check-skill run 261114.1 找到、記在第 3 章表 1 的 4 個 checker 缺陷。
  - 改之前與改之後的 facts 比對，只有預期的變化。
  - check-skill README 列的檢查都通過：`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷；它找到的 item 照 Step 6 處理。

**Raised**：
- 2026-11-14，[[Task 118]] 重新檢查時找到；使用者決定另開 task，讓 Task 118 修完它的 item 就能結案。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 118]] - 修正 check-skill run 261113.4 找到的 2 個 checker 缺陷 | 在它的重新檢查（run 261114.1）找到這些缺陷，記在它的表 4；它照 Step 6 修的 compile-skill，與在檢查之後改了準則的 check-skill，在 Skills Dashboard 上會標著 needs check，留給本 task 第 4 章第 3 項的檢查清掉。 |
| [[Task 122]] - 修正 check-skill run 261114.2 找到的 2 個 checker 缺陷 | 表 4 的第 2、3 項記在那裡；它修好之後的檢查，清掉本 task 留下的 needs check。 |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 定期以 check-skill 檢查每個 skill 的 chore；這些缺陷修好之後，那個 chore 的結果更可靠。 |

## 1. 背景

[[Task 118]] 修好 check-skill 的 2 個 checker 缺陷之後，以 check-skill run 261114.1 再檢查 check-skill、compile-skill 與 gen-skill，6 個 check 全做。
那次報告另外列出 5 個 checker 缺陷：第 2 個是 Task 118 給準則 4.7 加的修法沒說清楚，在 Task 118 補了一行；其餘 4 個記在本 task。
checker 缺陷是 check-skill 自己的問題：它讓 check 漏判或誤判，但不計入任何 skill 的 finding。
check-skill 不寫 MD report，那次的報告只在對話裡，所以每一項的重點都寫在第 3 章的表裡；行號是 commit `3d78906` 的。

## 2. 結論

- 表 1 的 4 個 checker 缺陷修好了，修法見表 2；commit 是 `1b2b8da`，只在本機的 `m1`。
- 重新檢查（run 261114.2）：check-skill ✅ 0·0、compile-skill ⚠️ 0·2、gen-skill ✅ 0·0，三列的 needs check 都清掉了；表 1 的缺陷都沒有再出現，item 見表 3，新的 checker 缺陷見表 4。
- 表 4 第 1 項是本 task 給準則 6.2 加的那句沒說清楚 rule doc 是什麼，在本 task 補了一句；報告另外指出 check-skill README.md:227 漏列 `load_config`，也在本 task 補上；check-skill 因此在 Skills Dashboard 上又標了 needs check。
- 表 3 的 2 個 item 照 Step 6 修好了；commit 與這段紀錄是同一個，也只在本機的 `m1`。
- 表 4 的第 2、3 項另開 [[Task 122]]（`fbbe310`）。
- 使用者決定不再重新檢查就結案：Skills Dashboard 上 check-skill 與 compile-skill 標著 needs check，留給 [[Task 122]] 修好 checker 之後的那次檢查。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 1：run 261114.1 找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | `scan_skill.py:356` 的 term 比對與 :275，準則 4.3 | 標題裡的大寫被當成 term 的變體：掃描器與準則 4.3 都只容許字首的大小寫與複數，而每個 step 標題的每個字都大寫開頭 | check-skill SKILL.md:230 的 "## Step 2 - Scan the Checked Skills" 被記成 **checked skill** 的變體；那次執行沒有報它 |
| 2 | 準則 4.4 | 沒說縮短的 term 算不算另一個名稱；那次執行只要縮短的說法在那一段只指一個東西就接受 | check-skill SKILL.md:104 的 "the dashboard"、compile-skill SKILL.md:240 的 "the script" 與 :180 的 "the source" |
| 3 | 準則 6.2 與 DFD.md:48 到 50 | step 把設定值或 rule doc 的文字寫進 record 時，6.2 要藍色、DFD.md 要黑色；三份 README 的圖例照 DFD.md | gen-skill README.md:55 與 check-skill README.md:52 的 `config.yaml` 箭頭、compile-skill README.md:67 的 compile SOP 箭頭 |
| 4 | check-skill README.md:213 | 沒有準則讀 README 的 When the Skill Is Changed；check-skill 自己的那一節列出 skill-writing.md 管的準則時，漏了 4.7 | README.md:213 只列 1.4、1.7、1.10 到 1.14 與 5.6 |

- 第 3 項要先決定哪一邊對：DFD.md 是畫 Dataflow 的規則，準則 6.2 照它判，兩者應該一致。

#### 修法

- 使用者確認了 4 項的修法與措辭，以及 CHANGES.md 的一筆；commit 等重新檢查之後再決定。
- 改之前的 facts：以 HEAD 的掃描器掃描 common 的每個 skill，留在沙盒的 run 991231.11；另一個 session 之後改了 check-rsdc，所以又以 HEAD 的掃描器對同一批檔案掃一次（run 991231.14），只比掃描器的差別。

**表 2：修法**

| 缺陷 | 改在哪裡 | 修法 |
| --- | --- | --- |
| 表 1 第 1 項 | `scan_skill.py` 的 term 比對、準則 4.3、SKILL.md Step 2 第 7 項 | 標題行裡 term 的 title case，例如 "Checked Skills"，算成 term 的使用，不算變體；準則 4.3 加一句說明，第 7 項也寫明 |
| 表 1 第 2 項 | 準則 4.4 | 縮短的 term，例如 "the dashboard"，在它那一段只能指一個東西時就是 term 本身，可能指兩個東西時才是另一個名稱 |
| 表 1 第 3 項 | 準則 6.2 | 照 DFD.md：參數、設定與 rule doc 即使有某個值或某句話被寫進 record，箭頭仍是黑色；三張圖不改 |
| 表 1 第 4 項 | check-skill README.md:213 與 README-tw.md | skill-writing.md 管的準則補上 4.7；不新增檢查 When the Skill Is Changed 的準則，因為那一節是改 skill 的人照著做的地圖，AGENTS.md 已經要求改之前先讀 |

- 同一批檔案上，新的掃描器只把 12 個標題裡的 title case 從變體改成使用，分布在 8 個 skill，例如 check-skill 的 "Checked Skills"、chinese 的 "Parity Check"、gen-rsdc-skill 的 "MD Report"；其他 fact 沒有變。
- 三份 twin 經 chinese run 261114.13 到 261114.15 更新，parity 與 verify 都是 0 failure。
- CHANGES.md 在 2026-11-14 加了一筆：4.3 的變體可能變少，4.4 可能多出一個說法指兩個東西的 finding。
- 檢查：`scan_skill.py` 可以編譯；掃描 asd-ste、gen-skill 與 check-skill，README 沒有缺少的 heading 或 step；三組 twin 的 `check_parity.py` 沒有 `[FAIL]`；check-skill README 的 `depends_on.py check` 是 UNCHANGED；md-style 沒有改動。

#### 重新檢查

- 以 `/check-skill check-skill, compile-skill, gen-skill` 6 個 check 全做（run 261114.2，subagent 跑 Steps 0 到 5）。
  check-skill ✅ 0·0、compile-skill ⚠️ 0·2、gen-skill ✅ 0·0；三列的 needs check 都清掉了。
- 表 1 的 4 個缺陷都沒有再出現：三個 skill 都沒有標題裡的變體；"the dashboard" 判為 term 本身，compile-skill 的 "the script" 判出 4.1 與 4.2；`config.yaml` 與 compile SOP 的箭頭判為黑色；check-skill README 列了 4.7。

**表 3：run 261114.2 的 item**

| Skill | Item | 種類 | 問題 | 報告的修法 |
| --- | --- | --- | --- | --- |
| compile-skill | 4.1 | recommendation | MUST FOLLOW 與 Steps 0、2、3、4 有 8 行寫 "the script"，而那些段也提到 **Source Scanner** 或 **Contract Checker**，所以可能指兩個程式（準則 4.4） | 8 行都改用 **Compiled Script**，twin 跟著改 |
| compile-skill | 4.2 | recommendation | Step 3 的標題 "Check the Script Contracts" 把 **Compiled Script** 叫成 Script（準則 4.6） | 改名為 "Step 3 - Check the Compiled Script Contracts"，README 的 Dataflow、Step Purposes、Files Each Step Uses 與 twin 跟著改 |

**表 4：重新檢查找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | 準則 6.2（本 task 加的那句） | 沒說 rule doc 是什麼；照字面讀，template 與宣告的檔案也算，那麼把它們的標題、term 與指紋帶進 record 的藍色箭頭就該變黑 | check-skill README.md:60 到 62、gen-skill README.md:70 到 71 |
| 2 | 準則 1.8、`scan_skill.py:54` 的 `PLACEHOLDER` | 沒有準則比對 skill 自己的定義與它依據的 template；gen-skill 的 **placeholder** 定義也涵蓋 `{N}`，它的掃描會叫執行去掉 template 給的 `{yymmdd}.{N}`，而掃描器要大括號後有兩個字元才算 placeholder，所以 1.8 看不到 | gen-skill SKILL.md:29、:227 與 :275；SKILL-tmp.md:19、:55、:60 |
| 3 | 準則 4.4 與 4.7 | 沒有準則判「不是 term、卻指兩個東西」的說法 | gen-skill SKILL.md:261 的 "this skill" 指新的 skill，:62、:65 與 :76 的指 gen-skill 自己 |

- 報告外另外指出：check-skill README.md:227 列出 scan_skill.py 從 depends_on.py 載入的函式時，漏了 `load_config`（scan_skill.py:1207）。

#### 使用者的決定與補充

- 使用者決定：compile-skill 4.1 與 4.2 照 Step 6 修；表 4 第 1 項在本 task 修；第 2、3 項另開新 task；README.md:227 在本 task 補；check-skill 的檔案在檢查之後才改，所以替它標 needs check；先 commit 本 task 的修正；Step 6 修完並 commit 後結案，不再重新檢查。
- 準則 6.2 補一句：rule doc 是內容告訴 step 怎麼做的檔案，例如準則、DFD.md 或 compile SOP；record 記的是某個檔案本身的標題、term 或指紋時，從那個檔案來的箭頭是藍色；CHANGES.md 那一筆跟著補一句。
- check-skill README.md:227 與 README-tw.md 補上 `load_config`。
- 兩份 twin 在 chinese run 261114.14 與 261114.15 裡一起更新，parity 與 verify 都是 0 failure；md-style 沒有改動；Skills Dashboard 上 check-skill 標了 needs check。
- commit 本 task 的修正（`1b2b8da`），再以 [[Task 122]] 記下表 4 的第 2、3 項（`fbbe310`）；另一個 session 已經用了 121，所以新 task 用 122。

#### Step 6

- 照 check-skill 的 Step 6 修 compile-skill 的兩個 item：4.1 把 MUST FOLLOW 與 Steps 0、2、3、4 的 8 處 "the script" 改成 **Compiled Script**；4.2 把 Step 3 改名為 "Step 3 - Check the Compiled Script Contracts"，README 的 Dataflow、Step Purposes 與 Files Each Step Uses 跟著改。
- twin 經 chinese run 261114.16 與 261114.17 更新，parity 與 verify 都是 0 failure。
- 檢查：掃描 compile-skill，README 的 Step Purposes、Files Each Step Uses 與 Dataflow 都對得上新的 Step 3 標題；四組 twin 的 `check_parity.py` 沒有 `[FAIL]`；README 的 `depends_on.py check` 是 UNCHANGED；md-style 沒有改動。
- compile-skill 在 Skills Dashboard 上標了 needs check；run 261114.2 的 run record 加了 Step 6。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

—

## 5. 驗證

- 改之前與改之後的 facts 比對：標題裡的大寫不再記成變體，其他 fact 沒有意外的變化。
- check-skill README 列的檢查都通過：掃描 asd-ste、gen-skill、check-skill，`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷。
- 結果：同一批檔案上，新的掃描器只把 12 個標題裡的 title case 改成使用；README 的檢查都通過；run 261114.2 沒有再列出表 1 的缺陷；見第 3 章。
- Step 6 之後沒有再跑 `/check-skill`：使用者決定留給 [[Task 122]]；也沒有跑 compile-skill 的沙盒測試，因為這次的修改不影響 Compiled Script 該是什麼。

## 6. 知識

—

## 7. 日誌

### 2026-11-14

#### 當天摘要

- 提出
  - 提出：[[Task 118]] 重新檢查（run 261114.1）時找到，使用者決定另開 task。
- 修四個缺陷
  - 開始：使用者確認了 4 個缺陷的修法與措辭；改好掃描器、準則 4.3、4.4、6.2、SKILL.md、README、三份 twin 與 CHANGES.md；開始重新檢查，還沒 commit；見第 3 章。
- 重新檢查
  - 重新檢查（run 261114.2）：表 1 的缺陷都沒有再出現；item 記在表 3，新的 checker 缺陷記在表 4；使用者決定修 compile-skill 4.1 與 4.2，表 4 第 1 項與 README.md:227 在本 task 補，其餘另開新 task；commit 掃描器、準則、SKILL.md、README、三份 twin 與 CHANGES.md；見第 3 章。
- 結案
  - 結案：照 Step 6 修好 compile-skill 4.1 與 4.2；表 4 第 2、3 項另開 [[Task 122]]；Skills Dashboard 上 check-skill 與 compile-skill 標著 needs check。

#### 當天成果

- 狀態：完成——4 個 checker 缺陷修好了，compile-skill 4.1 與 4.2 照 Step 6 修好了，表 4 第 2、3 項另開 [[Task 122]]；使用者決定不再重新檢查就結案。

### 2026-11-27

#### 當天摘要

- 改用語
  - 照 keep-English list，5 處譯成中文的 rule doc 改成英文，意思沒有改（[[Task 158.11]]）。

#### 當天成果

- 狀態：完成——4 個 checker 缺陷修好了，compile-skill 4.1 與 4.2 照 Step 6 修好了，表 4 第 2、3 項另開 [[Task 122]]；使用者決定不再重新檢查就結案。

### 2026-12-13

#### 當天摘要

- 改 Related 的標題
  - [[Task 54]] 的標題把 Chore 3 改成 chore recheck-skills，Related 表跟著改；意思沒有改。

#### 當天成果

- 狀態：完成——4 個 checker 缺陷修好了，compile-skill 4.1 與 4.2 照 Step 6 修好了，表 4 第 2、3 項另開 [[Task 122]]；使用者決定不再重新檢查就結案。

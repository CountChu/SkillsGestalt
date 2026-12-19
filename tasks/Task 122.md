# Task 122 - 修正 check-skill run 261114.2 找到的 2 個 checker 缺陷

**Status**：
- 完成——2 個 checker 缺陷修好了，表 3 的 4 個 item 照 Step 6 修好了，沙盒測試也通過；表 4 第 2 到 4 項另開 [[Task 124]]，使用者決定不再重新檢查就結案。

**Goal**：
- 修好 check-skill run 261114.2 找到、記在第 3 章表 1 的 2 個 checker 缺陷。
  - 改之前與改之後的 facts 比對，只有預期的變化。
  - check-skill README 列的檢查都通過：`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷；它找到的 item 照 Step 6 處理。

**Raised**：
- 2026-11-14，[[Task 120]] 重新檢查時找到；使用者決定另開 task，讓 Task 120 修完它的 item 就能結案。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 120]] - 修正 check-skill run 261114.1 找到的 4 個 checker 缺陷 | 在它的重新檢查（run 261114.2）找到這些缺陷，記在它的表 4；它照 Step 6 修的 compile-skill，與在檢查之後改了準則與 README 的 check-skill，在 Skills Dashboard 上會標著 needs check，留給本 task 第 4 章第 3 項的檢查清掉。 |
| [[Task 124]] - 修正 check-skill run 261115.3 找到的 3 個 checker 缺陷 | 表 4 的第 2 到 4 項記在那裡；它修好之後的檢查，清掉本 task 留下的 needs check。 |
| [[Task 115]] - 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | 修沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題；表 1 第 1 項的 gen-skill **placeholder** 定義與它相關。 |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 定期以 check-skill 檢查每個 skill 的 chore；這些缺陷修好之後，那個 chore 的結果更可靠。 |

## 1. 背景

[[Task 120]] 修好 check-skill 的 4 個 checker 缺陷之後，以 check-skill run 261114.2 再檢查 check-skill、compile-skill 與 gen-skill，6 個 check 全做。
那次報告另外列出 3 個 checker 缺陷：第 1 個是 Task 120 給準則 6.2 加的那句沒說清楚 rule doc 是什麼，在 Task 120 補了一句；其餘 2 個記在本 task。
checker 缺陷是 check-skill 自己的問題：它讓 check 漏判或誤判，但不計入任何 skill 的 finding。
check-skill 不寫 MD report，那次的報告只在對話裡，所以每一項的重點都寫在第 3 章的表裡；行號是 commit `1b2b8da` 的。

## 2. 結論

- 表 1 的 2 個 checker 缺陷修好了，修法見表 2；commit 是 `c486a16`，只在本機的 `m1`。
- 重新檢查（run 261115.3）：check-skill ⚠️ 0·2、compile-skill ✅ 0·0、gen-skill ❌ 1·1，check-skill 與 compile-skill 的 needs check 清掉了；兩條新準則都判出了東西，item 見表 3，新的 checker 缺陷見表 4。
- 表 4 第 1 項是本 task 給準則 1.8 加的那行說窄了，在本 task 補上「或 step 刻意寫入的 token」。
- 表 3 的 4 個 item 照 Step 6 修好了，gen-skill 1.1 選 (a)；commit 與這段紀錄是同一個，也只在本機的 `m1`。
- 表 4 的第 2 到 4 項另開 [[Task 124]]（`5402640`）。
- 沙盒測試：gen-skill 寫出的暫時 skill 沒有殘留的 placeholder，`{yymmdd}.{N}` 與 `step_{N}.yaml` 都原樣留著；check 1 的 1.2 與 1.8 都通過。
- 使用者決定不再重新檢查就結案：Skills Dashboard 上 check-skill 與 gen-skill 標著 needs check，留給 [[Task 124]] 修好 checker 之後的那次檢查。
- 沙盒測試看到 gen-skill 的指示有 10 處不清楚或不對，見表 5；已併進 [[Task 115]] 的表 3，其中 8 處是那裡原有的。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 1：run 261114.2 找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | 準則 1.8、`scan_skill.py:54` 的 `PLACEHOLDER` | 沒有準則比對 skill 自己的定義與它依據的 template；掃描器要大括號後有兩個字元才算 placeholder，所以 1.8 看不到單一字元的 `{N}` | gen-skill SKILL.md:29 的 **placeholder** 定義也涵蓋 `{N}`，:227 與 :275 的掃描因此會叫執行去掉 SKILL-tmp.md:19、:55、:60 給的 `{yymmdd}.{N}` |
| 2 | 準則 4.4 與 4.7 | 沒有準則判「不是 term、卻指兩個東西」的說法：4.4 只管縮短的 term，4.7 只讀大寫或粗體的名稱 | gen-skill SKILL.md:261 的 "this skill" 指新的 skill，:62、:65 與 :76 的指 gen-skill 自己 |

- 第 1 項也是 gen-skill 自己的問題：它的 **placeholder** 定義與掃描規則會刪掉 template 要留下的 `{N}`；修 checker 時，gen-skill 的這一處要一起看。

#### 修法

- 使用者確認了修法與措辭，以及 CHANGES.md 的一筆；gen-skill 本身的兩個問題等重新檢查判出來，再照 Step 6 修；commit 等重新檢查之後再決定。

**表 2：修法**

| 缺陷 | 改在哪裡 | 修法 |
| --- | --- | --- |
| 表 1 第 1 項 | 準則 1.8、SKILL.md 裡 check 1 的輸入、README 的樹 | 照 template 寫檔的 skill，它的 step 給的殘留 placeholder 規則若也符合 template 要留下的 token，例如 `{yymmdd}.{N}` 的 `{N}`，就是 issue；check 1 為此也讀那條規則 |
| 表 1 第 2 項 | 準則 4.4 | 不是 term 的說法若指兩個東西，例如 "this skill" 有時指 skill 自己、有時指它寫出的 skill，讀者可能弄混時就是另一個名稱 |

- 兩項都是準則的改動，掃描器不改，所以 facts 不會變。
- 另一個 session 的 [[Task 123]] 在這之前改寫了 DFD.md 與 README-tmp.md，也替 check-skill、compile-skill 與 gen-skill 的 README 重新 record 了指紋；三份 README 的 `depends_on.py check` 都是 UNCHANGED，不必另外處理。
- 三份 twin 經 chinese run 261115.3 到 261115.5 更新，parity 與 verify 都是 0 failure。
- CHANGES.md 在 2026-11-15 加了一筆：1.8 與 4.4 可能多出 finding。
- 檢查：掃描 asd-ste、gen-skill 與 check-skill，README 沒有缺少的 heading 或 step；三組 twin 的 `check_parity.py` 沒有 `[FAIL]`；check-skill README 的 `depends_on.py check` 是 UNCHANGED；md-style 沒有改動。

#### 重新檢查

- 以 `/check-skill check-skill, compile-skill, gen-skill` 6 個 check 全做（run 261115.3，subagent 跑 Steps 0 到 5）。
  check-skill ⚠️ 0·2、compile-skill ✅ 0·0、gen-skill ❌ 1·1；check-skill 與 compile-skill 的 needs check 清掉了，[[Task 120]] 修的 compile-skill 兩項都不見了。
- 表 1 的 2 個缺陷都判得出來了：準則 1.8 判出 gen-skill 的殘留規則會刪掉 `{N}`，準則 4.4 判出 gen-skill :261 與 check-skill 兩處的 "this skill"。

**表 3：run 261115.3 的 item**

| Skill | Item | 種類 | 問題 | 報告的修法 |
| --- | --- | --- | --- | --- |
| check-skill | 4.1 | recommendation | Step 4 的 "**Verdict** — the check's **verdict** for this skill." 指被檢查的 skill，而 check-skill 其他地方的 this skill 都指自己（準則 4.4） | 改成 "for the section's **checked skill**" |
| check-skill | 4.2 | recommendation | Step 6 的 "A **checker defect** is fixed in this skill only when ..." 指 check-skill，但 Step 6 正在改被檢查的 skill（準則 4.4） | 改成 "fixed in check-skill itself" |
| gen-skill | 1.1 | issue，要選 | **placeholder** 的定義與 :227、:275 的殘留掃描都會找到 `{N}`，照做會弄壞新 skill 的 Run Number、Working Dir 與 run record 路徑（準則 1.8） | (a) 至少兩個字元：定義改成「一個大寫字母再加一個以上的大寫字母、數字或底線」，:30 說明 `{N}` 是 template 要留的值，兩條掃描規則跟著改；(b) 保留一個字元，另外列出可以留下的 `{N}`；報告建議 (a) |
| gen-skill | 4.1 | recommendation | :261 的 "draws this skill" 指新的 skill，而 gen-skill 其他地方的 this skill 都指自己（準則 4.4） | 改成 "draws the new skill" |

**表 4：重新檢查找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | 準則 1.8（本 task 加的那行） | 只說 template 要留下的 token；README-tmp.md 沒有 `{N}`，所以 gen-skill :275 會刪掉 step 自己寫入的 `{N}` 這件事，是靠 :227 重複同一句才判到 | gen-skill SKILL.md:200 為 `{WORKING_DIR}` 寫入 `{N}` |
| 2 | 準則 5.6 | 只判工具名稱，不判只對某個 agent 成立、因而漏掉一個動作的假設 | gen-skill SKILL.md:147 說不必登記，理由是 VS Code 的 `chat.agentSkillsLocations`；AGENTS.md 卻要求新增 skill 後跑 `gen_config.py` 更新 skill 表 |
| 3 | 準則 4.4 | 只判一個方向：不判 glossary 的定義重述 MUST FOLLOW 的規則 | compile-skill SKILL.md:37 的 **compile SOP** 重述 :87、:88 與 :91，兩份已經不一樣 |
| 4 | 準則 6.3 | 沒說「檢查檔案在不在、不在就停止」算不算讀取 | compile-skill SKILL.md:180 到 181 檢查 skill.py，圖上沒有箭頭；check-skill README.md:56 則畫了 |

- 表 4 第 2 項也是 gen-skill 自己的問題：照它寫出的新 skill 不會出現在 AGENTS.md 的 skill 表裡，agent 找不到。

#### 使用者的決定與 1.8 的補充

- 使用者決定：表 3 的 4 個 item 照 Step 6 修，gen-skill 1.1 選 (a)；表 4 第 1 項在本 task 修；第 2 到 4 項另開新 task，並寫明 gen-skill 少了跑 `gen_config.py`；先 commit 本 task 的修正；Step 6 修完並 commit 後結案，不再重新檢查。
- 準則 1.8 那行改成「template 要留下、或 step 刻意寫入的 token」；twin 在 chinese run 261115.4 裡一起更新，parity 與 verify 都是 0 failure；CHANGES.md 那一筆跟著改。
- commit 本 task 的修正（`c486a16`），再以 [[Task 124]] 記下表 4 的第 2 到 4 項（`5402640`）。

#### Step 6

- 照 check-skill 的 Step 6 修表 3 的 4 個 item：check-skill 4.1 改成 "for the section's **checked skill**"，4.2 改成 "fixed in check-skill itself"；gen-skill 1.1(a) 把 **placeholder** 的定義改成「一個大寫字母，再加上一個以上的大寫字母、數字或底線」，:30 說明 `{N}` 是 template 要留的值，:227 與 :275 的掃描規則跟著改；gen-skill 4.1 把 :261 改成 "draws the new skill"。
- twin 經 chinese run 261115.6 與 261115.7 更新，parity 與 verify 都是 0 failure。
- 檢查：掃描 asd-ste、gen-skill 與 check-skill，README 沒有缺少的 heading 或 step；五組 twin 的 `check_parity.py` 沒有 `[FAIL]`；兩份 README 的 `depends_on.py check` 都是 UNCHANGED；md-style 沒有改動。
- check-skill 與 gen-skill 在 Skills Dashboard 上標了 needs check；run 261115.3 的 run record 加了 Step 6。

#### 沙盒測試

- gen-skill 的 README 要求修改影響它寫出的 skill 時跑一次沙盒測試；使用者同意，由 subagent 在 scratchpad 的沙盒 workspace 裡做：common group 指向真的 `skill-groups/common`，新 skill 寫進沙盒自己的 skill group。
- gen-skill（沙盒的 run 261115.1）寫出 `count-words`：Working Dir 選 Temp Dir，只寫 step file，沒有 twin。
- 寫出的 SKILL.md、README.md 與 script stub 沒有任何大寫開頭的 `{...}` token；`{yymmdd}.{N}` 與 `step_{N}.yaml` 都原樣留在 Run Number、Step file、Working Dir、Run record 與指令的行裡。
- check-skill 只做 check 1（沙盒的 run 261115.1）：1.2 與 1.8 都通過；唯一的 issue 是 1.16 的斷掉連結，原因是沙盒的 common group 在 workspace 外，不是這次修改造成的。
- 測試完刪掉了 `count-words`，真正的 workspace 沒有任何改動。
- 測試也看到 gen-skill 的指示有幾處不清楚或不對。

**表 5：沙盒測試看到的 gen-skill 問題**

| # | 問題 |
| --- | --- |
| 1 | common group 不在 workspace 底下時，`{COMMON_DIR}` 與 `{COMMON_PATH}` 變成很長的 `../` 路徑寫進 README.md；template 的 `skill-groups/common/...` 連結原樣複製，就成了斷掉的連結 |
| 2 | Step 0 只給「通用的放 common」的規則，沒有問使用者要放哪個 skill group |
| 3 | Step 2 只寫「複製」；拿掉 STE 的 header quote 行與 header note，只寫在 MUST FOLLOW |
| 4 | Step 3 沒有指名要拿掉 template 給寫作者的說明，例如 TERMINOLOGY 的 "Remove each term…" |
| 5 | "Edit the MUST FOLLOW section" 底下的子項目，其實在改 CONFIGURATION 與 TERMINOLOGY |
| 6 | Step 3 把含反斜線的 `temp\…` 路徑放進可執行指令的範例，和它自己的規則與準則 5.2 衝突 |
| 7 | 沒說新 skill 要不要保留 template 的 `run step N`，也沒說 step 的 script 自己寫 step file 時要怎麼寫 |
| 8 | 照字面讀，Step 3 與 Step 5 的「skill 讀的每個檔案」會把 `config.yaml` 與每次執行的輸入檔都算進去 |
| 9 | 殘留掃描只比對開頭，不要求結尾的大括號，而 glossary 說「在大括號之間」；比較嚴，這次沒有漏掉什麼 |
| 10 | 不必登記的那一項，沒有提到 AGENTS.md 要求的 `gen_config.py`；已記在 [[Task 124]] |

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

—

## 5. 驗證

- 改之前與改之後的 facts 比對：表 1 的例子出現在 facts 裡，其他 fact 沒有意外的變化。
- check-skill README 列的檢查都通過：掃描 asd-ste、gen-skill、check-skill，`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷。
- 結果：準則只改措辭，掃描器沒動，facts 不變；README 的檢查都通過；run 261115.3 判出表 1 的兩種問題；沙盒測試通過；見第 3 章。
- Step 6 之後沒有再跑 `/check-skill`：使用者決定留給 [[Task 124]]。

## 6. 知識

—

## 7. 日誌

### 2026-11-14

#### 當天摘要

- 提出
  - 提出：[[Task 120]] 重新檢查（run 261114.2）時找到，使用者決定另開 task。

#### 當天成果

- 狀態：尚未開始——check-skill run 261114.2 找到的 2 個 checker 缺陷都還沒改。

### 2026-11-15

#### 當天摘要

- 修兩個缺陷
  - 開始：使用者確認了 2 個缺陷的修法與措辭；改好準則 1.8 與 4.4、SKILL.md、README、三份 twin 與 CHANGES.md；開始重新檢查，還沒 commit；見第 3 章。
- 重新檢查
  - 重新檢查（run 261115.3）：兩條新準則都判出了東西；item 記在表 3，新的 checker 缺陷記在表 4；使用者決定修 4 個 item，gen-skill 1.1 選 (a)，表 4 第 1 項在本 task 補 1.8，其餘另開新 task；commit 準則、SKILL.md、README、三份 twin 與 CHANGES.md；見第 3 章。
- 結案
  - 結案：照 Step 6 修好表 3 的 4 個 item，沙盒測試通過，見第 3 章；表 4 第 2 到 4 項另開 [[Task 124]]；Skills Dashboard 上 check-skill 與 gen-skill 標著 needs check。
- 表 5 併進 Task 115
  - 表 5 併進 [[Task 115]] 的表 3，內容不變。

#### 當天成果

- 狀態：完成——2 個 checker 缺陷修好了，表 3 的 4 個 item 照 Step 6 修好了，沙盒測試也通過；表 4 第 2 到 4 項另開 [[Task 124]]，使用者決定不再重新檢查就結案。

### 2026-11-27

#### 當天摘要

- 改用語
  - 照 keep-English list，1 處譯成中文的 rule doc 改成英文，意思沒有改（[[Task 158.11]]）。

#### 當天成果

- 狀態：完成——2 個 checker 缺陷修好了，表 3 的 4 個 item 照 Step 6 修好了，沙盒測試也通過；表 4 第 2 到 4 項另開 [[Task 124]]，使用者決定不再重新檢查就結案。

### 2026-12-13

#### 當天摘要

- 改 Related 的標題
  - [[Task 54]] 的標題把 Chore 3 改成 chore recheck-skills，Related 表跟著改；意思沒有改。

#### 當天成果

- 狀態：完成——2 個 checker 缺陷修好了，表 3 的 4 個 item 照 Step 6 修好了，沙盒測試也通過；表 4 第 2 到 4 項另開 [[Task 124]]，使用者決定不再重新檢查就結案。

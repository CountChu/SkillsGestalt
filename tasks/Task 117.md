# Task 117 - 修正 check-skill run 261113.3 找到的 3 個 checker 缺陷

**Status**：
- 完成——3 個 checker 缺陷修好了，表 3 的 7 個 item 照 Step 6 修好了，表 4 第 1、2 項另開 [[Task 118]]；使用者決定不再重新檢查就結案。

**Goal**：
- 修好 check-skill run 261113.3 找到、記在第 3 章表 1 的 3 個 checker 缺陷。
  - 改之前與改之後的 facts 比對，只有預期的變化。
  - check-skill README 列的檢查都通過：`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷；它找到的 item 照 Step 6 處理。

**Raised**：
- 2026-11-13，[[Task 116]] 重新檢查時找到；使用者決定另開 task，讓 Task 116 修完它的 item 就能結案。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 116]] - 修正 check-skill 重新檢查時找到的 10 個 checker 缺陷 | 在它的重新檢查（run 261113.3）找到這些缺陷，記在它的表 6；它照 Step 6 修的 check-skill、compile-skill 與 gen-skill 在 Skills Dashboard 上會標著 needs check，留給本 task 第 4 章第 3 項的檢查清掉。 |
| [[Task 118]] - 修正 check-skill run 261113.4 找到的 2 個 checker 缺陷 | 表 4 的第 1、2 項記在那裡；它修好之後的檢查，清掉本 task 的 Step 6 留下的 needs check。 |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 定期以 check-skill 檢查每個 skill 的 chore；這些缺陷修好之後，那個 chore 的結果更可靠。 |

## 1. 背景

[[Task 116]] 修好 check-skill 的 10 個 checker 缺陷之後，以 check-skill run 261113.3 再檢查 check-skill、compile-skill 與 gen-skill，6 個 check 全做。
那次報告另外列出 3 個 checker 缺陷，記在本 task。
checker 缺陷是 check-skill 自己的問題：它讓 check 漏判或誤判，但不計入任何 skill 的 finding。
check-skill 不寫 MD report，那次的報告只在對話裡，所以每一項的重點都寫在第 3 章的表裡；行號是 commit `0db8a03` 的。

## 2. 結論

- 表 1 的 3 個 checker 缺陷修好了，修法見表 2；commit 是 `3f3901f`，只在本機的 `m1`。
- check-skill README 的 `depends_on.py` 讀過改動後重新 record 了。
- 重新檢查（run 261113.4）：check-skill ⚠️ 0·4、compile-skill ⚠️ 0·1、gen-skill ⚠️ 0·2，三列的 needs check 都清掉了；表 1 的缺陷都沒有再出現，item 見表 3，新的 checker 缺陷見表 4。
- 表 4 第 3 項是本 task 給準則 4.4 加的那行說窄了，在本 task 修好了。
- 表 3 的 7 個 item 照 Step 6 修好了，check-skill 3.1 選 (a)，改法見表 5；commit 與這段紀錄是同一個，也只在本機的 `m1`。
- 表 4 的第 1、2 項另開 [[Task 118]]（`305045b`）。
- 使用者決定不再重新檢查就結案：Skills Dashboard 上 check-skill、compile-skill 與 gen-skill 又標著 needs check，留給 [[Task 118]] 修好 checker 之後的那次檢查。
- 留下的問題：asd-ste 的 README 宣告的 `depends_on.py` 也是 CHANGED（countdell 的 Task 113 改的），本 task 不處理；下次修改或檢查 asd-ste 時，讀過改動再 record。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 1：run 261113.3 找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | `scan_skill.py:76` 的 `FILE_LITERAL` | 檔名有大括號就不算 literal，所以 `step_{N}.yaml` 從不被記錄，而它正是準則 4.1 自己的例子 | check-skill、compile-skill 與 gen-skill 的 **Step file** 都得到 `literals: []` |
| 2 | SKILL.md:294 的 check 4 輸入，準則 4.4 與 4.6 | check 4 只讀 `terminology` fact group，裡面只有含 term 字詞的行；沒用 term 的表格標頭、換了說法重述的定義，都不在任何 fact 裡 | check-skill SKILL.md:224 的 **Skills table** 與它的欄位 |
| 3 | SKILL.md:295 與 :36，準則 5.7 | Step 3 的表說 check 5 不讀 fact group，**facts file** 的定義也只列 check 1、2、4、6；準則 5.7 卻要讀 `template_shape.working_dir` | run 261113.3 為 5.7 讀了它 |

#### 修法

- 使用者確認了 3 個缺陷的修法與措辭，以及 CHANGES.md 的一筆；commit 等重新檢查之後再決定。
- 改之前的 facts：以 HEAD 的掃描器掃描 23 個 common skill，留在沙盒的 run 991231.1。

**表 2：修法**

| 缺陷 | 改在哪裡 | 修法 |
| --- | --- | --- |
| 表 1 第 1 項 | `scan_skill.py` 的 `FILE_LITERAL` | 檔名裡的 placeholder，例如 `{N}`，算作檔名的一部分，所以 `step_{N}.yaml` 記成 **Step file** 的 literal |
| 表 1 第 2 項 | SKILL.md 裡 check 4 的輸入、準則 4.4 與 4.6、README 的樹 | check 4 也讀整份 `SKILL.md`；4.4 與 4.6 各加一行，說要讀整份 `SKILL.md`，因為換了說法重述的定義，與沒用 term 字詞的表格標頭和 heading，都不在任何 fact 裡 |
| 表 1 第 3 項 | SKILL.md 裡 check 5 的輸入、**facts file** 的定義與 Step 3 的開頭 | check 5 為準則 5.7 讀 `template_shape.working_dir`；**facts file** 是每一項 check 的輸入，由 Step 3 給各 check 讀哪些 fact group 或 fact，不再列 check 的號碼 |

- 改之後的掃描（run 991231.3）與改之前比：13 個 skill 的 **Step file** 多了 `step_{N}.yaml` 這個 literal，gen-rsdc-skill SKILL.md:116 的 MUST FOLLOW 多了一處直接寫出的 `step_{N}.yaml`；其他 fact 沒有變，check-skill 自己只多了這次編輯造成的行號與行文變化。
- 三份 twin 經 chinese run 261113.30 到 261113.32 更新，parity 與 verify 都是 0 failure。
- CHANGES.md 加了一筆：下次檢查時，4.1、4.4 與 4.6 可能多出 finding。
- check-skill README 的 header quote 裡，`depends_on.py` 是 CHANGED：countdell 的 Task 113 讓它在沒有 PyYAML 時用 `.venv` 重跑自己，輸出也改成 UTF-8。
  check-skill 用到的函式與 header quote 的格式都沒變，所以使用者同意重新 record；README 與 README-tw 都記成 `77c6d6159b67`。
- gen-skill 與 asd-ste 的 README 也宣告 `depends_on.py`，同樣是 CHANGED；使用者決定 gen-skill 交給重新檢查，asd-ste 不在本 task 的範圍，記在第 2 章。
- 檢查：`scan_skill.py` 可以編譯；掃描 asd-ste、gen-skill 與 check-skill，README 沒有缺少的 heading 或 step；三組 twin 的 `check_parity.py` 沒有 `[FAIL]`；check-skill README 的 `depends_on.py check` 是 UNCHANGED；md-style 沒有改動。

#### 重新檢查

- 以 `/check-skill check-skill, compile-skill, gen-skill` 6 個 check 全做（run 261113.4，subagent 跑 Steps 0 到 5）。
  check-skill ⚠️ 0·4、compile-skill ⚠️ 0·1、gen-skill ⚠️ 0·2，沒有 issue；三列的 needs check 都清掉了，上次的 issue 都不見了。
- 表 1 的 3 個缺陷都沒有再出現：三個 skill 的 **Step file** 都記到 `step_{N}.yaml`；check 4 讀整份 `SKILL.md`，判出 4 個 4.4 與 4.6 的 item；check 5 的輸入與準則 5.7 一致。

**表 3：run 261113.4 的 item**

| Skill | Item | 種類 | 問題 | 報告的修法 |
| --- | --- | --- | --- | --- |
| check-skill | 3.1 | recommendation，要選 | description 沒寫每次執行都留下的 facts file（準則 3.2），而 description 已有 1018 字元 | (a) 改成 "it keeps a facts file in its Working Dir, a run record and the Skills Dashboard in the vault, a row per skill with each check's newest verdict."，1021 字元；(b) 留下 dashboard 的檔名，少掉 "a row per skill with each check's"，1012 字元；報告建議 (a) |
| check-skill | 4.1 | recommendation | Steps 2、3 把 **checked skill** 叫成 selected skill（準則 4.4） | SKILL.md:232、233、293 到 296、298 改用 **checked skill**，twin 跟著改 |
| check-skill | 4.2 | recommendation | Step 6 的 "the checked skill's directory" 重述 **skill directory** 的定義（準則 4.4） | 改成 "Never edit outside the skill directory." |
| check-skill | 4.3 | recommendation | Step 2 的標題 "Scan the Selected Skills" 沒用 term（準則 4.6） | 改名為 "Step 2 - Scan the Checked Skills"，README 三處與 twin 跟著改；與 4.1 一起修 |
| compile-skill | 4.1 | recommendation | "the Step 1 script" 等說法代替 **Source Scanner** 與 **Contract Checker**（準則 4.4） | SKILL.md:44、140、208 改用 term，twin 跟著改 |
| gen-skill | 1.1 | recommendation | README 的 header quote 裡 `depends_on.py` 是 CHANGED（準則 1.13） | 讀過改動後，重新 record README 與 README-tw |
| gen-skill | 6.1 | recommendation | SKILL.md 到 Step 4 的箭頭是黑色，但 SKILL.md 寫的 script 與 reference 會變成 stub（準則 6.2） | linkStyle 加上第 18 條箭頭，圖例第 104 行加一句，twin 跟著改 |

**表 4：重新檢查找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | `scan_skill.py:65` 的 `OPENING_SPAN` | 定義開頭的 code span 只有緊接在破折號或 the、a、an 之後，才記成 literal；準則 4.1 因此看不到這些檔名被直接寫出 | check-skill SKILL.md:55 **Skills Dashboard** 的 "the unstamped `skills.md`"，gen-skill SKILL.md:36 **Dependency Checker** 的 "the shared `depends_on.py`" |
| 2 | `scan_skill.py:73` 的 `TITLE_NAME`，準則 4.7 | 只找每個字都大寫開頭的名稱，含小寫字的粗體名稱從不檢查 | compile-skill SKILL.md:214 的 **Classification table**、:266 的 **Result table** |
| 3 | 準則 4.3、4.4 與 4.6 | 同一個東西的另一個名稱沒有準則判；本 task 給 4.4 加的那行還說重述的定義「不含 term 的任何字詞」，照字面讀，含 skill 一字的 selected skill 就不算 | check-skill SKILL.md:232 的 "selected skill"，這次以 4.4 的理由判出 |

- 報告也列出幾個判斷，供使用者參考：3.1 依準則 3.2 判出，但 working data 對選 skill 沒有幫助，不修也可以；4.4 只判以別的說法代替 term 的文字，glossary 與 MUST FOLLOW 之間重複、但用了 term 的規則不算；compile SOP 是 step 遵守的 rule doc，所以它的箭頭維持黑色。

#### 使用者的決定與 4.4 的修正

- 使用者決定：表 3 的 7 個 item 全修，check-skill 3.1 選 (a)；表 4 第 3 項在本 task 修，第 1、2 項另開新 task；先 commit 本 task 的修正，再照 Step 6 修 item；修完 commit 後結案，不再重新檢查。
- 表 4 第 3 項的修法，使用者確認了措辭：準則 4.4 也判「用另一個名稱稱呼那個東西」，它的 Read 行改成重述的定義或另一個名稱都不含這個 term，並以 selected skill 為例；4.6 的 Read 行改成「不含這個 term」；SKILL.md 裡 check 4 的輸入與 CHANGES.md 那一筆跟著改。
- 兩份 twin 在 chinese run 261113.30 與 261113.31 裡一起更新，parity 與 verify 都是 0 failure。
- commit 本 task 的修正（`3f3901f`），再以 [[Task 118]] 記下表 4 的第 1、2 項（`305045b`）。

#### Step 6

- 照 check-skill 的 Step 6 一項一項改，改法照報告。
  twin 經 chinese run 261114.1 到 261114.4 更新：check-skill 的 SKILL.md 與 README、compile-skill 的 SKILL.md、gen-skill 的 README。

**表 5：run 261113.4 的 Step 6**

| Skill | Item | 改了什麼 |
| --- | --- | --- |
| check-skill | 4.1、4.3 | Steps 2、3 的 "selected skill" 改用 **checked skill**；Step 2 改名為 "Step 2 - Scan the Checked Skills"，README 的 Dataflow、Step Purposes 與 Files Each Step Uses 跟著改 |
| check-skill | 4.2 | Step 6 改成 "Never edit outside the skill directory." |
| check-skill | 3.1(a) | description 改成 "it keeps a facts file in its Working Dir, a run record and the Skills Dashboard in the vault, ..."，共 1021 字元 |
| compile-skill | 4.1 | SKILL.md:44、140、208 改用 **Source Scanner** 與 **Contract Checker** |
| gen-skill | 1.1 | README 與 README-tw 的 header quote 重新 record `depends_on.py`，記成 `77c6d6159b67` |
| gen-skill | 6.1 | Dataflow 的第 18 條箭頭（`SKILL.md` 到 Step 4）改成藍色；圖例加上 `SKILL.md` 寫到、Step 4 做成 stub 的 script 與 reference |

- README.md:106 的 "the selected skill names" 不在 4.1 指名的行內，照 Step 6「只改 item 指名的東西」留著；準則 4.4 裡的 "selected skill" 是例子，也不動。
- SKILL-tw.md 裡 Step 2 開頭那句因為 4.1 重譯，照 keep-English list 改用 script；同一份 twin 其他句子的「腳本」警告不在 change set 內，留給 keep-english chore。
- 檢查：掃描 asd-ste、gen-skill、check-skill 與 compile-skill，README 沒有缺少的 heading 或 step，Dataflow 與樹都對得上新的 Step 2 標題；九組 twin 的 `check_parity.py` 沒有 `[FAIL]`；三份 README 的 `depends_on.py check` 都是 UNCHANGED；md-style 沒有改動。
- 三個 skill 在 Skills Dashboard 上標了 needs check；run 261113.4 的 run record 加了 Step 6。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

—

## 5. 驗證

- 改之前與改之後的 facts 比對：`step_{N}.yaml` 記成 literal，其他 fact 沒有意外的變化。
- check-skill README 列的檢查都通過：掃描 asd-ste、gen-skill、check-skill，`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷。
- 結果：改之後的 facts 只多了預期的 literal；README 的檢查都通過；run 261113.4 沒有再列出表 1 的缺陷；見第 3 章。
- Step 6 之後沒有再跑 `/check-skill`：使用者決定留給 [[Task 118]]；也沒有跑 compile-skill 與 gen-skill 的沙盒測試，因為這次的修改不影響 Compiled Script 該是什麼，也不影響 gen-skill 寫出的 skill。

## 6. 知識

—

## 7. 日誌

### 2026-11-13

#### 當天摘要

- 提出
  - 提出：[[Task 116]] 重新檢查（run 261113.3）時找到，使用者決定另開 task。
- 改名
  - 改名：countdell 上的 SkillsGestalt 已把 Task 103 到 113 用於別的事，所以本 task 由 Task 107 改成 Task 117；Task 104 到 107 依序改成 114 到 117，彼此的連結跟著改，內容不變。
    在這之前的 commit 以 `task 107:` 開頭。
- 修三個缺陷
  - 開始：使用者確認了 3 個缺陷的修法與措辭；改好掃描器、SKILL.md、準則、README、三份 twin 與 CHANGES.md，check-skill README 重新 record `depends_on.py`；開始重新檢查，還沒 commit；見第 3 章。
- 重新檢查
  - 重新檢查（run 261113.4）：表 1 的缺陷都沒有再出現；item 記在表 3，新的 checker 缺陷記在表 4。

#### 當天成果

- 狀態：尚未開始——check-skill run 261113.3 找到的 3 個 checker 缺陷都還沒改。

### 2026-11-14

#### 當天摘要

- 結案
  - 使用者決定：表 3 全修，check-skill 3.1 選 (a)；表 4 第 3 項在本 task 修，第 1、2 項另開新 task；修好 4.4 的措辭，commit 掃描器、準則、SKILL.md、README、三份 twin 與 CHANGES.md；見第 3 章。
  - 結案：照 Step 6 修好表 3 的 7 個 item，見表 5；表 4 第 1、2 項另開 [[Task 118]]；Skills Dashboard 上三個 skill 標著 needs check。

#### 當天成果

- 狀態：完成——3 個 checker 缺陷修好了，表 3 的 7 個 item 照 Step 6 修好了，表 4 第 1、2 項另開 [[Task 118]]；使用者決定不再重新檢查就結案。

### 2026-11-27

#### 當天摘要

- 改用語
  - 照 keep-English list，1 處譯成中文的 rule doc 改成英文，意思沒有改（[[Task 158.11]]）。

#### 當天成果

- 狀態：完成——3 個 checker 缺陷修好了，表 3 的 7 個 item 照 Step 6 修好了，表 4 第 1、2 項另開 [[Task 118]]；使用者決定不再重新檢查就結案。

### 2026-12-13

#### 當天摘要

- 改 Related 的標題
  - [[Task 54]] 的標題把 Chore 3 改成 chore recheck-skills，Related 表跟著改；意思沒有改。

#### 當天成果

- 狀態：完成——3 個 checker 缺陷修好了，表 3 的 7 個 item 照 Step 6 修好了，表 4 第 1、2 項另開 [[Task 118]]；使用者決定不再重新檢查就結案。

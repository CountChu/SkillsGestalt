# Task 186 - reduce 兩份 skill template，再清掉 18 份 SKILL.md 的同句

**Status**：
- 進行中——Step 2 完成：`SKILL-tmp.md` 從 245 行刪到 171 行，twin 跟著改；接著做 Step 3，讓 gen-skill 與 check-skill 跟著新的 template。

**Goal**：
- 用 reduce-md 縮短 `SKILL-tmp.md` 與 `README-tmp.md`，再把勾掉的句子從其他 skill 的 `SKILL.md` 拿掉，讓每個 skill 不必各刪一次。
  - 兩份 template 的 twin 一起改。
  - 18 份還有這些句子的 `SKILL.md` 與它們的 twin 一起改；改到的檔若有 task 在做，那個 task 加一條日誌。
  - gen-skill 與 check-skill 的 `scan_skill.py` 依賴 template 的 heading 與 term 定義；template 刪了什麼，它們在本 task 跟著改。
  - reduce-md 的 Step 1 比對 template：和 template 一樣的行，出處標成 `SKILL-tmp.md:<行>`，review page 提醒這行該改 template。

**Raised**：
- 2026-11-30，比對 Task 182 兩次試跑刪掉的行，imp-app 與 check-md-deps 各刪了 SKILL-tmp.md 原有的約 10 個相同的句子；使用者決定另開本 task

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 182]] - reduce-md skill：逐行標記 md 能不能刪，先用在 imp-app 的 SKILL.md | 本 task 用它建的 reduce-md，比對的是它兩次試跑刪掉的行；它的 3 個缺口已修好。 |
| [[Task 184]] - 修正 Task 181 的試跑與 check-skill 找到的既有問題 | 它的第 2 項是 imp-app 的 `SKILL.md` 重述 template，第 3 到 8 項改 gen-skill 的 `SKILL.md`；兩個 task 會改到同樣的檔。 |

## 1. 背景

- 逐句比對 Task 182 兩次試跑刪掉的行與 `SKILL-tmp.md`，相同或相近的行有：
  - imp-app，commit `23637a1c`：刪了 270 行，23 行。
  - check-md-deps，commit `1d28b7f5`：刪了 28 行，12 行。
- 其中約 10 行兩份都刪了，例如 "Each skill uses these terms with the same definition."、"The values that this skill uses in a run."、"The inputs and tools, which the run reads or runs:"、"The analysis of the efficiency of a skill uses it."，與 **Workspace configuration**、**Run record** 的定義。
- 另外 18 份 `SKILL.md` 還有這些句子，gen-skill 也照 template 把它們寫進新的 skill。
- check-skill 的 `scan_skill.py` 用 `SKILL-tmp.md` 的 heading 當參考，並比對 TERMINOLOGY 的定義。
- `SKILL-tmp.md` 有 245 行，`README-tmp.md` 有 221 行。

### 白話說明

每個 skill（給 AI agent 照著做的一份操作說明）都從同一份 template（寫新文件時照抄的樣板）抄出來，所以 template 裡多餘的句子會被抄進每一個 skill。
之前縮短兩個 skill 時，兩邊都刪了 template 原有的約 10 個相同的句子，代表問題出在 template 本身。
這個 task 要先縮短兩份 template，再把同樣的句子從其他 18 個 skill 拿掉，讓每個 skill 不必各刪一次。
目前第一份 template `SKILL-tmp.md` 已從 245 行刪到 171 行，它的 twin（同一份文件的繁體中文版）也跟著改好了。
下一步是讓 gen-skill（寫新 skill 的 skill）與 check-skill（檢查 skill 的 skill）跟著新的 template 改，之後再縮短第二份 template、清掉 18 個 skill 裡的同句。
一句話：先把 template 縮短，再把 template 刪掉的句子從所有 skill 一起拿掉。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些 script 與 skill 讀 `SKILL-tmp.md` 與 `README-tmp.md`，各依賴它的哪些 heading、placeholder 與句子。
- ✅ 18 份 `SKILL.md` 各有 template 的哪些句子，有沒有改寫過的。
- ✅ reduce-md 怎麼標記有 placeholder 的 template 行，出處要從哪裡找。

### 收集的資料

- 讀兩份 template 的有：
  - gen-skill：複製 `SKILL-tmp.md` 後，它的 Step 2 有一長串刪改指示，照 template 的句子寫，例如「TERMINOLOGY 裡 "Each skill uses these terms with the same definition." 之後的兩句」、「不呼叫 Azure DevOps 就刪 `ADO_PAT` 的兩個 bullet」。
  - check-skill 的 `scan_skill.py`：拿 template 的 heading 當參考，並比對每份 `SKILL.md` 的 TERMINOLOGY 定義與 template 的字是否相同。
  - `checking-criteria.md` 的 1 Template alignment，與 `skill-writing.md`、gen-rsdc-skill 的 README template。
  - 20 份 skill 的 README 在 header quote 記了兩份 template；template 一改，`depends_on.py check` 對它們都會給 CHANGED。
- 沒有 script 寫死 template 的句子；`scan_skill.py` 每次都從 template 讀。
- `SKILL-tmp.md` 有 245 行，表 1 是它的各類行在 20 份 `SKILL.md` 的保留情形。
- `README-tmp.md` 有 221 行，107 行可標記，其中 15 行不在任何一份 README 裡；README 只有改 skill 的人讀，run 不讀。
- 13 份 skill 有 `SKILL-tw.md`；改一份 twin 要一次 chinese run。
- reduce-md 的 `list_lines.py` 會把 `{skillGroups.common}` 換成真的路徑來找出處；`{SKILL_NAME}` 這類 placeholder 的行照樣可以標記。
  - template 的出處和 skill 不同：該問的是「生成的 skill 需不需要這行」，除了 rule doc，還要看 gen-skill 的 Step 2 與 20 份 skill 保留它的情形。
- Task 184 的第 3 到 8 項改 gen-skill 的 `SKILL.md` L145–370，和本 task 要改的 Step 2 刪改指示重疊。

**表 1：`SKILL-tmp.md` 的行在 20 份 `SKILL.md` 的保留情形**

| 類 | template 的行 | 保留的 skill 數 | 例子 |
| --- | --- | --- | --- |
| 給寫 skill 的人的說明 | L15–16、L45–46、L169 | 0 | "Remove each term that this skill does not use." |
| `ADO_PAT` 的取得與驗證 | L150–166 | 0 | "Get the PAT with ..." |
| MD report 的說明 | L32–33、L52、L65–67、L78、L91、L95–99、L104、L142、L187、L205、L237 | 0 到 6 | "Do not hard-code the report directory." |
| 每段開頭的引言 | L14、L37、L44、L48、L55、L60 | 11 到 17 | "The values that this skill uses in a run." |
| term 的定義 | L18–30 | 2 到 16 | **Run record**、**Working Dir** |
| MUST FOLLOW 與 Step 0 的規則 | L71–105、L134–189 | 0 到 19 | "Run the workflow one step at a time ..." 有 19 份 |

### 要問使用者的問題

- ✅ 範圍：template 加 18 份 skill。
- ✅ `README-tmp.md`：兩份都做。
- ✅ reduce-md 的 Step 1 比對 template：放在本 task。
- ✅ 與 Task 182 的關係：不相依，可以先跑。
- ✅ 依賴 template 的 gen-skill 與 `scan_skill.py`：同一個 task 一起改。
- ✅ 標題：reduce 兩份 skill template，再清掉 18 份 SKILL.md 的同句。
- ✅ 0 份 skill 保留的行：給寫 skill 的人的說明與 `ADO_PAT` 那段怎麼處理。
- ✅ 18 份 `SKILL.md` 怎麼拿掉 template 刪掉的句子。
- ✅ `README-tmp.md` 刪掉的句子要不要從 20 份 README 拿掉。
- ✅ 與 Task 184 的順序。
- ✅ 改寫過的共用 term 定義怎麼處理。
- ✅ reduce-md 比對 template 放在哪一步。
- ✅ commit 怎麼分。

### 使用者的回答

- 範圍是兩份 template 加 18 份 `SKILL.md`，一個 task 做完。
- `SKILL-tmp.md` 與 `README-tmp.md` 都 reduce。
- reduce-md 比對 template 的改動放在本 task，不放進 Task 182。
- 不等別的 task，可以先跑。
- template 刪了 term 或 heading，gen-skill 與 `scan_skill.py` 在本 task 跟著改。
- 給寫 skill 的人的說明與 `ADO_PAT` 那段直接從 template 刪，不經 reduce-md 標記；gen-skill 的 Step 2 刪它們的指示一起拿掉。
- 18 份 `SKILL.md` 由一支一次性的 script 刪掉和 template 刪掉的句子完全相同的行，對不上的行列給使用者看；13 份 twin 各跑一次 chinese run，用 subagent 分頭跑。
- 20 份 README 也拿掉 `README-tmp.md` 刪掉的句子，再用 `depends_on.py record` 重記 header quote。
- 本 task 先做；Task 184 之後重看它的第 3 到 8 項，本 task 在 Task 184 記一條日誌。
- 共用 term 的定義，清 skill 時一律改成新 template 的字；對不上的列給使用者看。
- reduce-md 比對 template 的改動最後做。
- 每個 Step 一個 commit，commit 前先問使用者。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」，再寫之後的 step。
- ✅ Step 2 - 縮短 `SKILL-tmp.md` 與 twin。
  - 直接刪掉給寫 skill 的人的說明與 `ADO_PAT` 那段。
  - 其他行用 `/reduce-md skill-groups/common/templates/SKILL-tmp.md` 標記，使用者在 review page 勾。
  - 標記時要問的是「生成的 skill 需不需要這行」，出處也看 rule doc、gen-skill 的 Step 2 與表 1 的保留數。
  - twin 經 chinese run 改；md-style 與 `check_parity.py` 0 failure。
  - ✅ reduce-md 的 Step 2 規定 note 用繁體中文：這次 run 的 note 是英文，因為給 subagent 的指示是英文；README 的 Step Purposes 跟著寫，twin 經 chinese run 261130.12 與 261130.13。
- ⬜ Step 3 - gen-skill 與 check-skill 跟著新的 `SKILL-tmp.md` 改。
  - gen-skill 的 Step 2 拿掉刪已不存在的句子的指示，其他指示照新的句子改。
  - `scan_skill.py` 與 `checking-criteria.md` 中提到 template 句子或 term 的地方跟著改。
  - `lint_skill.py` 的規則 15 改成看 CONFIGURATION 的 **Step saver** 那一行：template 已沒有 **Run record** 那一行，規則 15 原本只在有它時才檢查；test 跟著改。
  - 照兩個 skill README 的 When the Skill Is Changed，`run_skill_checks.py` 0 failure；twin 經 chinese run 改。
- ⬜ Step 4 - 縮短 `README-tmp.md` 與 twin。
  - 用 `/reduce-md skill-groups/common/templates/README-tmp.md` 標記，使用者勾；gen-skill 寫 README 的指示跟著改。
- ⬜ Step 5 - 清掉 18 份 `SKILL.md` 的同句。
  - 一次性的 script 放在 scratchpad：刪掉和 template 刪掉的句子完全相同的行，共用 term 的定義改成新 template 的字，對不上的行列成表給使用者看。
  - 13 份 twin 各跑一次 chinese run，用 subagent 分頭跑。
  - 每個改到的 skill，`run_skill_checks.py` 0 failure。
- ⬜ Step 6 - 清掉 20 份 README 的同句，重記 header quote。
  - 照 Step 5 的做法刪掉 `README-tmp.md` 刪掉的句子；twin 經 chinese run 改。
  - 每份 README 用 `depends_on.py record` 重記兩份 template。
- ⬜ Step 7 - reduce-md 的 Step 1 比對 template。
  - 和 template 一樣的行，出處標成 `SKILL-tmp.md:<行>` 或 `README-tmp.md:<行>`，review page 提醒這行該改 template。
  - 照 reduce-md README 的 When the Skill Is Changed，`test_reduce_md.py` 加 case。
- ⬜ Step 8 - 驗證並結案。
  - gen-skill 在 clone 裡用新 template 試寫一個 skill，所有檢查都過。
  - check-skill 跑 gen-skill 與一份清過的 skill。
  - `CHANGES.md` 加一筆；Task 184 記一條日誌，請它重看第 3 到 8 項。

## 5. 驗證

- 兩份 template 與 twin 的 `check_parity.py` 0 failure，md-style 通過。
- 每個改到的 skill，`run_skill_checks.py <skill>` 0 failure。
- gen-skill 用新的 template 試寫一個 skill，所有檢查都過。
- 18 份 `SKILL.md` 不再有 template 刪掉的句子。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-30

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- 使用者問 reduce `SKILL.md` 時要不要也看 `SKILL-tmp.md`；比對 Task 182 兩次試跑刪掉的行，兩份 skill 都刪了 template 原有的約 10 個句子。
- 使用者答了 6 題，定了範圍、`README-tmp.md`、reduce-md 的改動、相依、依賴者與標題。

#### Step 1 收集資料

- 逐行算出 `SKILL-tmp.md` 的每一行有幾份 `SKILL.md` 保留：給寫 skill 的人的說明與 `ADO_PAT` 那段 0 份，MUST FOLLOW 的第一行 19 份。
- gen-skill 的 Step 2 照 template 的句子寫刪改指示，`scan_skill.py` 比對 TERMINOLOGY 的字；template 刪什麼，兩者都要跟著改。
- 20 份 README 的 header quote 記了兩份 template，13 份 skill 有 twin。
- 使用者第二批答了 7 題：0 份保留的行直接刪；script 清 skill、twin 各跑 chinese；README 一起清並重記；本 task 先於 Task 184；term 定義改成 template 的字；reduce-md 的改動最後做；每個 Step 一個 commit，先問再 commit。
- Step 1 完成，寫好 Step 2 到 8。

#### 改號

- 本 task 原本是 Task 185；別的 clone 已用了 185，使用者改成 186。
- 改號前的 commit `22664975` 與 `c0bb6be3` 以 `task 185: ` 開頭，標題不改。

#### Step 2 的 reduce-md run 261130.3

- 直接從 `SKILL-tmp.md` 刪掉 23 行：給寫 skill 的人的說明與 `ADO_PAT` 那段。
- reduce-md run 261130.3：138 行、2 段；cut-restated 30、cut-enforced 2、cut-idle 10、keep-rule 89、keep-reason 4、keep-example 3，預設勾 26 個。
- review page 的「說明」欄是英文；使用者答了 5 題：subagent 只把 note 翻成中文、重做 page，reduce-md 的 Step 2 加一條 note 用繁體中文的規則，記在本 Step，先單獨 commit，不加程式檢查。
- 使用者勾了全部 42 行，包括 CONFIGURATION 的 **Run record** 那一行；`apply_cuts.py` 刪 42 行，併掉 9 個空行。
- 使用者答了 3 題：L123 與 L139 拿掉 save_step.md 已講的後半句；`lint_skill.py` 規則 15 在 Step 3 改成看 **Step saver**；先 commit Step 2。
- header 的技術用字拿掉 8 個已不用的詞，STE 檢查 PASS；twin 經 chinese run 261130.14 刪掉對應的行，parity 0 failure。
- `SKILL-tmp.md` 245 → 171 行；gen-skill 的 Step 2 還引用刪掉的句子，Step 3 改。

# Task 186 - reduce 兩份 skill template，再清掉 18 份 SKILL.md 的同句

**Status**：
- 完成——`SKILL-tmp.md` 從 245 行縮到 175 行、`README-tmp.md` 從 221 行縮到 194 行，17 份 `SKILL.md` 與 20 份 README 清掉同樣的句子，gen-skill、check-skill 與 reduce-md 跟著改；試寫與 check-skill 找到的其他問題記進 Task 184。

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

- `SKILL-tmp.md` 245 → 175 行，`README-tmp.md` 221 → 194 行；兩份都由 reduce-md 標記、使用者勾選，給寫 skill 的人的說明與 `ADO_PAT` 那段直接刪。
- 17 份 `SKILL.md` 刪掉 202 行，共用 term 的定義與 template 一字不差；20 份 README 刪掉同樣的句子並重記兩份 template；24 份 twin 經 chinese run 跟著改。
- gen-skill 的 Step 3 照新 template 寫：只用一個 step 的檔寫在那個 step，兩個以上 step 用的工具在 `{TOOL_1}` 那一行給粗體名稱。
- `lint_skill.py` 的規則 15 改成每個 skill 的 Workflow 要執行 step saver；check-skill 判準 1.3 改成新的 CONFIGURATION 順序。
- reduce-md 的 note 用繁體中文；它找出 skill 中 template 也有的行，review page 不讓勾，要先改 template。
- 試寫與 check-skill 找到的其他問題記成 Task 184 表 1 的第 14 到 22 項。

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
- ✅ Step 3 - gen-skill 與 check-skill 跟著新的 `SKILL-tmp.md` 改。
  - gen-skill 的 Step 2 拿掉刪已不存在的句子的指示，其他指示照新的句子改。
  - ✅ gen-skill：Step 3 拿掉給寫 skill 的人的說明、Working Dir term 的改句與 `ADO_PAT` 的指示；CONFIGURATION 的指示改成兩個以上 step 用的工具才在 `{TOOL_1}` 那一行給粗體名稱，其他檔寫在用它的 step；template 的 CONFIGURATION 加上 `{TOOL_1}` 那一行。
  - `scan_skill.py` 與 `checking-criteria.md` 中提到 template 句子或 term 的地方跟著改。
  - ✅ `lint_skill.py` 的規則 15 改成每個 skill 的 `# Workflow` 都要有一行指名 step saver：template 已沒有 **Run record** 那一行，規則 15 原本只在有它時才檢查；看 **Step saver** 那一行會永遠通過，使用者改選這個做法；test 跟著改。
  - ✅ `checking-criteria.md` 的判準 1.3 改成新 template 的順序：兩個以上 step 用的工具、Working Dir、最後的輸出；省略區段的例子把 `ADO_PAT` 換成 Handoff file。
  - 照兩個 skill README 的 When the Skill Is Changed，`run_skill_checks.py` 0 failure；twin 經 chinese run 改。
- ✅ Step 4 - 縮短 `README-tmp.md` 與 twin。
  - 用 `/reduce-md skill-groups/common/templates/README-tmp.md` 標記，使用者勾；gen-skill 寫 README 的指示跟著改。
- ✅ Step 5 - 清掉 18 份 `SKILL.md` 的同句。
  - 一次性的 script 放在 scratchpad：刪掉和 template 刪掉的句子完全相同的行，共用 term 的定義改成新 template 的字，對不上的行列成表給使用者看。
  - 13 份 twin 各跑一次 chinese run，用 subagent 分頭跑。
  - 每個改到的 skill，`run_skill_checks.py` 0 failure。
- ✅ Step 6 - 清掉 20 份 README 的同句，重記 header quote。
  - 照 Step 5 的做法刪掉 `README-tmp.md` 刪掉的句子；twin 經 chinese run 改。
  - 每份 README 用 `depends_on.py record` 重記兩份 template。
- ✅ Step 7 - reduce-md 的 Step 1 比對 template。
  - 和 template 一樣的行，出處標成 `SKILL-tmp.md:<行>` 或 `README-tmp.md:<行>`，review page 提醒這行該改 template。
  - 照 reduce-md README 的 When the Skill Is Changed，`test_reduce_md.py` 加 case。
- ✅ Step 8 - 驗證並結案。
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

- template 一改，每個 skill 都要跟著清，並重記 header quote：這已寫進 `CHANGES.md` 與 reduce-md 的 template line，不必另寫 topic。

## 7. 日誌

### 2026-11-30

#### 當天摘要

- 開 task 與 Step 1
  - 比對 Task 182 兩次試跑刪掉的行，約 10 句是 `SKILL-tmp.md` 原有的；使用者答了 13 題，定了範圍與 Step 2 到 8。
  - 別的 clone 已用了 185，本 task 從 Task 185 改號成 186；改號前的 commit `22664975` 與 `c0bb6be3` 以 `task 185: ` 開頭。
- Step 2 與 Step 4 縮短兩份 template
  - `SKILL-tmp.md`：先直接刪 23 行，reduce-md run 261130.3 標 138 行，使用者勾 42 行；reduce-md 因此規定 note 用繁體中文。
  - `README-tmp.md`：reduce-md run 261130.4 改問「改 skill 的人需不需要這行」，標 70 行，使用者勾 24 行；刪後接不上的兩處另改。
- Step 3 gen-skill 與 check-skill
  - gen-skill 的 Step 3 照新 template 寫，template 加 `{TOOL_1}` 那一行。
  - `lint_skill.py` 規則 15 改成看 Workflow 是否執行 step saver，因為看 **Step saver** 那一行會永遠通過；判準 1.3 改成新順序。
- Step 5 與 Step 6 清 skill
  - 一次性的 script 從 17 份 `SKILL.md` 刪 202 行、20 份 README 刪掉同樣的句子；第一行不同的 9 個共用 term，6 個改成 template 的字，3 個搬到 DEDICATED TERMINOLOGY。
  - 24 份 twin 由 8 個 subagent 做 chinese run 261130.21 到 261130.44。
- Step 7 與 Step 8
  - reduce-md 找出 template line，review page 不讓勾；`test_reduce_md.py` 9 個 case 都過。
  - 試寫 zz-trial 沒有 FAIL；check-skill run 261130.3 對 gen-skill 與 reduce-md；本 task 造成的 4 項改掉，其他記進 Task 184。

#### 當天成果

- 狀態：完成——`SKILL-tmp.md` 從 245 行縮到 175 行、`README-tmp.md` 從 221 行縮到 194 行，17 份 `SKILL.md` 與 20 份 README 清掉同樣的句子，gen-skill、check-skill 與 reduce-md 跟著改；試寫與 check-skill 找到的其他問題記進 Task 184。
- 兩份 template、17 份 `SKILL.md`、20 份 README 與 24 份 twin 變短；`CHANGES.md` 有 2026-11-30 的一筆。
- reduce-md 能找出 template line；`lint_skill.py` 的規則 15 與判準 1.3 跟著新 template。

### 2026-12-01

#### 當天摘要

- 修 lint 規則 15 造成的 test_hooks.py 失敗
  - 在 Mac 跑 `test_hooks.py` 時有 5 個 case 失敗：測試自己做的小 skill 沒有 `# Workflow`，Step 3 改過的規則 15 就報 FAIL；Step 3 改的是 check-skill，不是 hook，所以 commit 時沒有跑 `test_hooks.py`。
  - 使用者選規則 15 只在 `SKILL.md` 有 `# Workflow` 時檢查，缺少的一節由 check-skill 判斷；`lint_skill.md` 與中文版寫出這個例外，chinese run 261201.4。
  - `test_lint_skill.py` 加 1 個 case，39 個都過；`lint_skill.py --all` 20 個 skill 0 failure。

#### 當天成果

- 狀態：完成——`SKILL-tmp.md` 從 245 行縮到 175 行、`README-tmp.md` 從 221 行縮到 194 行，17 份 `SKILL.md` 與 20 份 README 清掉同樣的句子，gen-skill、check-skill 與 reduce-md 跟著改；lint 規則 15 不再擋沒有 `# Workflow` 的 `SKILL.md`。
- `lint_skill.py` 的規則 15 有了例外，`test_hooks.py` 的小 skill 不再被它擋下。

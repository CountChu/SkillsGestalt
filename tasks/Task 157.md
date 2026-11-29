# Task 157 - skill 的 README 開頭加上概述

**Status**：
- 完成——19 份 README 都有 Overview，gen-skill 為新 skill 寫出它，check-skill 的判準 1.23 檢查它，CHANGES.md 告訴 Forge 補上。

**Goal**：
- README-tmp.md 與 README-tmp-tw.md 在標題下的說明段後面有一章 `# Overview`：
  - 一段短文：這個 skill 做什麼、何時用。
  - 一張 step 表：有幾個 step、每個 step 做什麼，以及輸入與輸出。
  - 一個清單：SKILL.md 以外最重要的檔，例如 script 與 reference。
  - 細節只寫一句，連到 Step Purposes 與 Files Each Step Uses，不重寫一次。
- gen-skill 照新的 README-tmp.md 寫出新 skill 的 Overview。
- check-skill 檢查 README 有 `# Overview` 章，且它的 step 數與名稱和 SKILL.md 一致。
- common 現有的 19 份 README，以及 12 份 README-tw.md，都補上 Overview。

**Raised**：
- 2026-11-20，使用者問要不要把 README 拆成給 AI 與給人看的兩份；結論是不拆，改在開頭加概述，讓人先讀到全貌。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 143]] - 決定 skill README 的 Dataflow 怎麼寫，並檢查 README-tmp | 記下大的 DFD 圖太複雜，沒有處理；概述讓人不必先讀那張圖。 |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | 照 README-tmp.md 寫出現有的 README。 |
| [[Task 66]] - README 的共用句子換成 STE template 的寫法 | 也是把 README-tmp.md 的改動帶到現有的 README。 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它改 gen-skill 與 check-skill 的 SKILL pair 與 `scan_skill.py`；兩邊改同一批檔時錯開。 |
| [[Task 158.5]] - run_skill_checks.py 一次跑完 README 的檢查，手動測試改成 test script | 它改了 README-tmp.md 與中文版的「After a change」清單，以及 common 的 19 份 README 與中文版；本 task 也改同一批檔，以它改完的版本為準。 |

## 1. 背景

- skill 的 `README.md` 是改 skill 時讀的檔：Dataflow、Step Purposes、Files Each Step Uses、When the Skill Is Changed 與 Tracked Dependencies；跑 skill 時只讀 `SKILL.md`，不讀 README（[skill-writing.md](../skill-groups/common/rules/skill-writing.md)）。
- 現在的 README 一開頭是說明段，接著就是 `# When the Skill Runs` 的 DFD 圖；人要讀完大圖與後面幾節，才知道這個 skill 做什麼、有幾個 step。
- 使用者問要不要拆成給 AI 與給人看的兩份 README；結論是不拆，因為兩邊要的資訊相同，拆開會讓檔數加倍、容易不一致，並牽動 template、gen-skill、check-skill 與 20 份 README。
- 相關的檔：
  - [README-tmp.md](../skill-groups/common/templates/README-tmp.md) 與 README-tmp-tw.md。
  - [gen-skill 的 SKILL.md](../skill-groups/common/skills/gen-skill/SKILL.md) 的 Step 5，照 README-tmp.md 寫新 skill 的 README。
  - check-skill 的 [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 與 [scan_skill.py](../skill-groups/common/skills/check-skill/scripts/scan_skill.py)，把 README 和 README-tmp.md 比對。
  - common 的 19 個 skill 都有 `README.md`，其中 12 個有 `README-tw.md`。

## 2. 結論

- README 不拆成兩份；README-tmp.md 在開頭加 `# Overview`，給人一次看到 skill 做什麼、有幾個 step、每個 step 讀寫什麼，以及 skill 目錄裡的檔。
- common 的 19 份 README 與 12 份 twin 都有 Overview；gen-skill 為新 skill 寫出它；check-skill 以 `scan_skill.py` 的 `readme_shape.overview` 與判準 1.23 檢查它，缺章由判準 1.2 回報。
- Forge 照 CHANGES.md 的一筆補上自己 skill 的 Overview。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ README-tmp.md 標題下說明段的範圍，以及 `# Overview` 放進去後，check-skill 現有的哪幾個判準與 scan_skill.py 的哪些 fact 會受影響。
- ✅ 記錄 README-tmp.md 的檔：它一改，哪些 README 的 `depends_on.py check` 會報 CHANGED。
- ✅ 19 份 README 的 step 數，以及能不能從 SKILL.md 的 step 標題自動列出 step 表的初稿。

### 收集的資料

- README-tmp.md 的開頭：標題、header quote、STE 的 header note，接著三段說明（README 的用途、改 skill 之前先讀、圖裡的路徑縮寫），然後是 `# When the Skill Runs`；`# Overview` 放在第三段之後。
- check-skill：
  - 判準 2 的 `readme_shape.required_headings` 由 `scan_skill.py` 的 `required_headings` 從 README-tmp.md 自己的頂層標題讀出；template 一加 `# Overview`，沒有這一章的 README 就會在判準 2 報出，不必改程式。
  - step 表與 SKILL.md 的比對要新寫：可以照判準 10（Step Purposes）的 `readme_shape.step_purposes` 那樣，在 `scan_skill.py` 加一個 fact，再在 checking-criteria.md 加一條判準。
- 記錄 README-tmp.md 的檔：common 的 19 份 README 與 12 份中文版、skill-writing.md 與中文版、check-skill 的 SKILL.md、checking-criteria.md、`lint_skill.md` 與它們的中文版、gen-skill 與 gen-rsdc-skill 的 SKILL.md 與中文版、ste-custom.md 與中文版、README-tmp-tw.md；archived 的 6 份 README 也記錄它。
- 19 個 skill 的 step 數：asd-ste 8、ask-note 5、c4 7、check-md-deps 4、check-rsdc 6、check-skill 7、check-wiki-doc 6、chinese 5、clean-checkpoints 4、compile-skill 5、gen-rsdc-app 5、gen-rsdc-skill 13、gen-skill 8、imp-app 8、imp-home 5、reformat-md 3、write-note-new-files 3、write-note 2、write-topic 2。
  - 有中文版的是 asd-ste、c4、check-md-deps、check-rsdc、check-skill、chinese、compile-skill、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home 共 12 個。
  - step 表的 Step 欄可以從 SKILL.md 的 `## Step N` 標題自動取得，讀與寫可以從 README 的 Files Each Step Uses 取得；「做什麼」要人寫。

### 要問使用者的問題

- ✅ step 表的欄：例如 Step、做什麼、讀、寫。
- ✅ 「最重要的檔」怎麼選：全部列出，或只列幾個。
- ✅ 19 份現有 README 怎麼分批：例如一批幾份、要不要開 sub task。
- ✅ CHANGES.md 要告訴 Forge 什麼：Forge 自己的 skill 的 README 也要補 Overview，否則 check-skill 會報出。

### 使用者的回答

- 概述的內容：這個 skill 做什麼、何時用；有幾個 step、各做什麼；輸入與輸出；最重要的檔。
- 位置：標題下的說明段後面，新的一章 `# Overview`，在 `# When the Skill Runs` 之前。
- 範圍：README-tmp.md 與中文版、gen-skill、check-skill，再補 19 份現有的 README。
- 寫法：一段短文加一張 step 表；README 是 STE 檔，照 STE 寫。
- 和 Step Purposes、Files Each Step Uses 重複的內容：概述只寫一句，細節連到那兩節。
- check-skill：檢查有 `# Overview` 章，且 step 數與名稱和 SKILL.md 一致。
- 開 task 時只建立 task，狀態 ⬜。
- Step 1 又問了 6 個問題：
  - step 表的欄：Step、做什麼、讀、寫；讀與寫只列資料的名稱，細節連到 Files Each Step Uses。
  - 最重要的檔：只列 skill 自己目錄裡的 script 與 reference，不列 common 的共用 script 與 rule。
  - 分批：在本 task 分 4 批，每批約 5 份，每批一個 step、一個 commit，先做有中文版的。
  - check-skill 的等級：沒有 `# Overview`，或 step 表與 SKILL.md 不一致，是 issue。
  - 產生內容：一支只用一次、不進 repo 的 script 先從 SKILL.md 與 Files Each Step Uses 出初稿，短文與「做什麼」由 agent 照 STE 寫。
  - 順序：template、gen-skill、補 19 份、最後 check-skill；template 一改，判準 2 就會報出還沒補的 README。
  - CHANGES.md：告訴 Forge 自己的 skill 的 README 也要補 Overview，否則 check-skill 會報出。

## 4. 要做的

- ✅ Step 1 - 收集「要收集的資料」，問完「要問使用者的問題」。
- ✅ Step 2 - README-tmp.md 在第三段說明之後加 `# Overview` 章：一段短文、四欄的 step 表（Step、做什麼、讀、寫）、skill 自己目錄裡的 script 與 reference 清單，以及連到 Step Purposes 與 Files Each Step Uses 的一句；以 `check_ste.py` 檢查；README-tmp-tw.md 走 chinese skill。
- ✅ Step 3 - gen-skill 的 Step 5 寫出 Overview；先讀 gen-skill 的 README，照它的 When the Skill Is Changed 改並跑它的檢查。
- ✅ Step 4 - 第 1 批：asd-ste、c4、check-md-deps、check-rsdc、check-skill 的 README 與中文版補 Overview，重記 README-tmp.md，commit。
- ✅ Step 5 - 第 2 批：chinese、compile-skill、gen-rsdc-app、gen-rsdc-skill、gen-skill 的 README 與中文版補 Overview，重記 README-tmp.md，commit。
- ✅ Step 6 - 第 3 批：imp-app 與 imp-home 的 README 與中文版，以及 ask-note、check-wiki-doc、clean-checkpoints 的 README 補 Overview，重記 README-tmp.md，commit。
- ✅ Step 7 - 第 4 批：reformat-md、write-note-new-files、write-note、write-topic 的 README 補 Overview，重記 README-tmp.md，commit。
- ✅ Step 8 - check-skill：`scan_skill.py` 加一個 fact，比對 Overview 的 step 表與 SKILL.md 的 step；checking-criteria.md 加一條判準，等級是 issue；先讀 check-skill 的 README，照它改並跑它的檢查。
- ✅ Step 9 - CHANGES.md 加一筆，告訴 Forge 要補 Overview。

## 5. 驗證

- README-tmp.md 與改過的 README 的 `check_ste.py` 沒有新的 FAIL；每組 twin 的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。
- `scan_skill.py` 的 `readme_shape.overview` 對現有的 19 個 skill 都沒有不符，且把 chinese 的副本改錯後，fact 抓得到每一個錯；完整的 `/check-skill` 留給之後對各 skill 的例行 run。
- 記錄 README-tmp.md 的檔，`depends_on.py check` 都是 UNCHANGED。

**表 1：驗證結果**

| 檢查 | 結果 |
| --- | --- |
| `check_ste.py --ste`，19 份 README 與 README-tmp.md | 沒有新的 FAIL；4 份第一次多出的長句與分號已改成短句 |
| `check_parity.py` 與 `diff_md.py --verify`，12 組 README twin、check-skill 的 3 組 twin | 0 failure |
| `readme_shape.overview`，19 個 skill | steps_missing、items_not_steps、files_not_on_disk、files_not_listed 都是空的，order_ok 都是 true |
| `readme_shape.overview`，改錯的 chinese 副本 | 抓到錯的 step 名、刪掉的一列與錯的檔名 |
| `depends_on.py check`，common 裡記錄 README-tmp.md 的檔 | 都是 UNCHANGED |
| `run_skill_checks.py`，19 個 skill | 沒有 FAIL；WARN 只有 lint 原本就有的 forward reference |
| `test_lint_skill.py` | 35 個 case 都通過 |

## 6. 知識

—

## 7. 日誌

### 2026-11-20

#### 當天摘要

- 提出
  - 使用者問 README 要不要拆成給 AI 與給人看的兩份；回答是不拆，建議在開頭加概述；開 task 前分兩輪問了使用者 7 個問題，決定見「規劃」的「使用者的回答」。

#### 當天成果

- 狀態：尚未開始——內容、位置與檢查方式已定，還沒動手。
- 本檔記下 Goal、背景、規劃與 5 個 step；commit：`cc4e34c3` 開 task，只在本機的 repository。

### 2026-11-28

#### 當天摘要

- 跟上現況
  - common 的 README 是 19 份，不是 20 份；數量跟著改，Related 加上 [[Task 158.5]]。
- Step 1 完成：資料與問題
  - 收集 README-tmp.md 的開頭、check-skill 與 `scan_skill.py` 的關係、記錄 README-tmp.md 的檔與 19 個 skill 的 step 數；使用者回答 6 個問題，「要做的」改成 9 個 step。
- Step 2 與 Step 3 完成：template 與 gen-skill
  - README-tmp.md 與中文版加 `# Overview`；gen-skill 的 Step 5 與中文版寫出它。
- Step 4 到 Step 7 完成：4 批 README
  - 一次性的 script 從 SKILL.md 與 Files Each Step Uses 抽出初稿，短文與表格照 STE 寫，19 份 README 與 12 份 twin 都補上 Overview，並重記 README-tmp.md。
  - 第一次多出的長句與分號改成短句；第 4 批的 commit 等另一個 session 的 lint 改動 commit 之後才做。
- Step 8 完成：check-skill 檢查 Overview
  - 使用者先回答 6 個問題；`scan_skill.py` 加 `readme_shape.overview`，checking-criteria.md 加判準 1.23，判準 1.2 加缺章的一句，SKILL.md 與 README 跟著改。
- Step 9 完成：CHANGES.md 與結案
  - CHANGES.md 加一筆告訴 Forge 補 Overview；使用者選擇改寫驗證的第 2 條，以 fact 的結果代替完整的 `/check-skill`，然後結案。

#### 當天成果

- 狀態：完成——19 份 README 都有 Overview，gen-skill 為新 skill 寫出它，check-skill 的判準 1.23 檢查它，CHANGES.md 告訴 Forge 補上。
- README-tmp.md、gen-skill、common 的 19 份 README 與 12 份 twin 都有 `# Overview`；check-skill 以 `readme_shape.overview` 與判準 1.23 檢查它。
- 驗證的結果見「5. 驗證」的表 1。
- commit：`01670e2e`、`b8745422`、`0adb223c`、`536f71a0`、`074687fc`、`3aaded23`、`9e860801`、`34e19d46` 與結案的 commit，只在本機的 repository。
- 留下的：完整的 `/check-skill` 留給之後對各 skill 的例行 run。

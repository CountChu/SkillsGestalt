# Task 184 - 修正 Task 181 的試跑與 check-skill 找到的既有問題

**Status**：
- 尚未開始——由 [[Task 181]] 的 Step 6 開出，表 1 列了要處理的事，還沒問使用者，也還沒改任何檔。

**Goal**：
- 表 1 的每一項都決定改不改，要改的就改。
  - 改 skill 時照它 README 的 When the Skill Is Changed，並跑它的檢查；改 script 時跑它的 test。

**Raised**：
- 2026-11-30，Task 181 的 Step 6 試跑 gen-skill、對 gen-skill、imp-app 與 check-skill 跑 check-skill，找到一些在 Task 181 之前就有的問題；使用者決定另開本 task

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 181]] - 用 script 找 skill 與 chore 的位置 | 本 task 的項目來自它 Step 6 的試跑與 check-skill；它只修了它自己造成的四項。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 它的 `edcbfae8` 讓 imp-app 的 description 從 1018 字元變成 1097 字元；它已完成，所以這一項記在本 task。 |

## 1. 背景

- [[Task 181]] 的 Step 6：一個 subagent 在 clone 裡用 gen-skill 寫出 zz-trial，所有檢查都 PASS，並記下 gen-skill 原本就不清楚的 6 處；另一個 subagent 對 gen-skill、imp-app 與 check-skill 跑 check-skill，run 是 261129.1、261130.1 與 261130.2。
- 報告與 review page 在 `checkpoints/check-skill/261129.1/`、`261130.1/` 與 `261130.2/`。

**表 1：要處理的事**

| # | 來源 | 事 |
| --- | --- | --- |
| 1 | imp-app check-skill 1.5，issue | description 有 1097 字元，超過 skill loader 的 1024 上限，skill 會被略過 |
| 2 | imp-app check-skill 4.1，issue | `SKILL.md` L94 wireframe pair 的條目重述 `assets/Wireframe-tmp.md` L12 |
| 3 | gen-skill 試跑 | `SKILL.md` L145–156：一行的「name: description」prompt，L155 說問使用者，L156 說忽略其他寫法 |
| 4 | gen-skill 試跑 | `SKILL.md` L253：刪掉 Prompt 2 之後，Prompt 3 要不要改號 |
| 5 | gen-skill 試跑 | `SKILL.md` L246–247：沒有 step file 的 skill，step saver 那一行怎麼改寫 |
| 6 | gen-skill 試跑 | `SKILL.md` L305 與 L246：沒有 Working Dir 時 `run-data-rules.md` 留不留 |
| 7 | gen-skill 試跑 | `SKILL.md` L308：`save_step.py` 要不要記進 header quote |
| 8 | gen-skill 試跑 | `SKILL.md` L370：twin 是 `no` 時，讀 twin 的開頭要跳過 |
| 9 | check-skill 的 recommendation | gen-skill 7 項、imp-app 5 項、check-skill 4 項中，不是 Task 181 造成的 |
| 10 | checker defect | `scan_skill.py` 的 `unused_terms` 不看 `# CONFIGURATION` 的 term |
| 11 | checker defect | 沒有判準比對 step 的標題與它做的事 |
| 12 | checker defect | imp-app 的 `lint_skill.py` 規則 13 把 `reverse-K-…` 寫法的兩個檔誤報；`__init__.py` 被列成缺少的 script |
| 13 | script 缺陷 | check-skill 的 `update_dashboard.py` 把 `dashboard/skills.md` 的圖例寫成一行，md-style 的規則 1 會擋下；[[Task 181]] commit 前用 `reformat_md.py` 改回四行 |

### 白話說明

另一個 task 在試用 skill（給 AI agent 照著做的一份操作說明）與檢查工具時，順便發現了 13 個早就存在的問題。
例如 imp-app 這個 skill 的簡介太長，超過系統的字數上限，會被直接略過；有些說明寫得不清楚，檢查程式也有誤報。
這些問題不是那個 task 造成的，所以另開這個 task，逐項決定要不要改、怎麼改。
目前還沒開始，只把 13 項列在表 1，還沒問使用者，也還沒改任何檔。
下一步是查清楚每一項現在怎麼寫、提出建議的改法，再逐項問使用者。
一句話：把試用時發現的 13 個舊問題逐項問清楚，該改的就改。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 表 1 每一項在現在的檔裡怎麼寫，以及建議的改法。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 表 1 的每一項改不改、怎麼改。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料、問完問題之後，再寫成清楚的 step。

## 5. 驗證

- 表 1 的每一項都有決定，要改的都已改；改過的 skill 再跑一次 check-skill，沒有新的 issue。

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

#### 建立 task

- 由 [[Task 181]] 的 Step 6 開出：使用者決定既有的問題另開本 task；imp-app 的 description 原本要記在 [[Task 162]]，但它已完成，所以記在本 task。

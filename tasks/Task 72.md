# Task 72 - 建 Agentic Panel

**Status**：
- 取消——skill 取消 `run step N` 之後，Compiled Script 與 Agentic Panel 的基礎已經不在（spike 261214.2），compile-skill 由 [[Task 247]] 封存；設計留在「收集的資料」。

**Goal**：
- 建好 Agentic Panel：一個獨立的全域 UI 應用程式，透過 Compiled Script 的 introspection 執行 skill 的 step，並遵守「收集的資料」的 What it must keep。

**Raised**：
- 2026-10-04，Agentic Panel 的設計從 SkillCompiler-RSDC 移出，在 compile-skill 的 Tasks.md 留成一項待辦。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 71]] - 把 skill 目錄下的 Tasks.md 交給 tasks 管理 | 把本 task 從 compile-skill 的 Tasks.md 移到這裡；Tasks.md 與中文版已刪除。 |
| [[Task 18.2]] - SkillCompiler-RSDC | 對齊 SkillCompiler-RSDC，本 task 引用的節號同一次改成對齊後的節號。 |

## 1. 背景

本 task 是圍繞 skill compiler、但它的 design document——[SkillCompiler-RSDC.md](../skill-groups/archived/skills/compile-skill/references/SkillCompiler-RSDC.md)——沒有涵蓋的待辦工作。
本 task 依賴那份文件；那份文件從不依賴本 task。
design document 不點名 Agentic Panel：對它來說，panel 只是又一個 caller（§2.1 *Terminology*）——一個依 Compiled Script 的 introspection 建立互動流程的使用者介面（§2.7 *CLI*）。
它自己的設計已從那份文件移出，因為沒有任何 compiler 會產出它，而 design document 也不點名使用它所規定之內容的應用程式。
「收集的資料」是它被移出時的那份設計——給日後實作 Agentic Panel 的人作為起點，也是屆時它自己那份 design document 的雛形。

### 白話說明

這個 task（一項記錄在案、可以跨多次工作接著做的待辦工作）要做 Agentic Panel，一個獨立的視窗程式，讓人用按鈕和表單執行 skill（給 AI agent 照著做的一份操作說明）裡的各個 step（其中的一段操作）。
它先問 Compiled Script（由 skill 轉成的可執行程式）有哪些 step 和參數，再把畫面上填的內容交給它去執行。
需要思考判斷的 step，它不提供執行按鈕，只顯示醒目的提醒，請使用者另外交給 AI agent 去做。
它原本是 skill compiler（把 skill 轉成程式的工具）設計文件裡的一部分，後來移出來成為獨立的待辦。
目前還沒有人開始做，只有移出時留下的設計，以及它必須遵守的幾條規則。
下一步就是照這份設計把程式寫出來，並確認它遵守那些規則。
一句話：照現有的設計做出一個能一個一個 step 執行 skill 的獨立操作介面。

## 2. 結論

- 取消：skill 取消 `run step N` 之後，Compiled Script 與 Agentic Panel 的基礎已經不在（spike 261214.2），compile-skill 由 [[Task 247]] 封存。
- 「收集的資料」留著它從 SkillCompiler-RSDC 移出時的設計，SkillCompiler-RSDC 在 `skill-groups/archived/skills/compile-skill/references/`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

- 還沒有人開始做；Tasks.md 寫的 Status 是 not started。
- 這個 workspace 還沒有 Location 寫的 `system/` 目錄。
- 下面引用的節號，是 SkillCompiler-RSDC 照 template 對齊後的節號（[[Task 18.2]]）。

#### What it must keep

以下是 design document（[SkillCompiler-RSDC.md](../skill-groups/archived/skills/compile-skill/references/SkillCompiler-RSDC.md)）的規則，只引用、不重述，使 Agentic Panel 在規則改變時跟著遵守：

- 它只透過 Compiled Script 的 introspection 與執行來使用 script（§2.7 *CLI*）。
- 它以 exit status 分辨成功、refusal、stale script 的 refusal 與 handoff，絕不把 refusal 或 handoff 當成成功（§2.2 *Artifact Types* 中的 outcome 定義；§2.7 *CLI* 中的 exit status）。
- 它絕不提供執行 Cognitive step 的選項，而是顯示 handoff（§2.7 *CLI*、§2.8 *Invariants*）。
- 它絕不向人索取 credential，也絕不把 credential 放在命令列上傳遞（§2.3 *Dataflow*，它的 Data Read/Write Rules）。

#### Component

**Agentic Panel App**：一個獨立存在的全域 UI 應用程式，負責執行 introspection 指令，將它的 JSON 渲染為 step 列表與 Prompt Area，並針對 Cognitive step 提供明確的 handoff 提示。
人在某個 skill 的目錄上啟動它；它讀取 script 的 introspection，並把人輸入的內容轉成 `skill.py` 的命令列選項來執行一個 step。
在 design document 的 Dataflow 中，它是 Introspect 與 Run a step 的 caller。

#### Location

```text
system/
`-- agentic_panel.py   (Agentic Panel: independent UI panel that parses and drives skills)
```

它位於每一個 skill 的目錄之外，也沒有任何 skill 依賴它。

#### Implementation choices

- 使用 Python 原生的 `subprocess.run` 搭配 `--export-schema` 來擷取目標 skill 的 JSON。
- **UI 框架與渲染**：推薦使用 Textual、Streamlit 或 Gradio。
  讀取每個 step 的 `type` 欄位後：
  - 若為 `deterministic_automated`，因不需使用者輸入 variable，可直接在清單上顯示一鍵執行按鈕。
  - 若為 `deterministic_interactive`，在展開的 Prompt Area 中顯示常規的輸入表單——每個參數一個控制項，依它的 `type` 選擇：`path` 用檔案路徑選擇器，`boolean` 用核取方塊，其餘用文字框——並提供執行按鈕。
  - 若為 `cognitive_automated` 或 `cognitive_interactive`，則**隱藏執行按鈕**，並在 Prompt Area 給予高度顯眼的強調框（如紅色或黃底黑字），顯示：**`Warning: This step is a cognitive task and cannot be processed by this system. Please have the user invoke the Skill separately.`**

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ⊘ Step 1 - 照「收集的資料」的 Component、Location 與 Implementation choices 建 Agentic Panel，並遵守 What it must keep。
  取消：skill 取消 `run step N` 之後，Compiled Script 與 Agentic Panel 的基礎已經不在（spike 261214.2），compile-skill 由 [[Task 247]] 封存。

## 5. 驗證

—

## 6. 知識

—

## 7. 日誌

### 2026-10-04

#### 當天摘要

- 提出
  - 寫進 compile-skill 的 Tasks.md，是那裡唯一的一項，Status 是 not started。

#### 當天成果

- 狀態：尚未開始——寫進 compile-skill 的 Tasks.md，Status 是 not started。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；2 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：尚未開始——設計是它從 SkillCompiler-RSDC 移出時的樣子，還沒有人開始做。

### 2026-12-15

#### 當天摘要

- 取消
  - spike 261214.2 發現 skill 取消 `run step N` 之後，Compiled Script 與 Agentic Panel 的基礎已經不在。
  - [[Task 247]] 封存 compile-skill，並把本 task 改成取消；設計留著。

#### 當天成果

- 狀態：取消——skill 取消 `run step N` 之後，Compiled Script 與 Agentic Panel 的基礎已經不在（spike 261214.2），compile-skill 由 [[Task 247]] 封存；設計留在「收集的資料」。

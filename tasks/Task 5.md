# Task 5 - 將兩份 RSDC template 第 2 章的 Flowchart 改稱 DFD

**Status**：
- 完成——2026-10-09 照評估實作：Dataflow 的第一部分改稱 DFD（標準併入 261010），RSDC Checker 改成依圖、而不是依名稱找。

**Goal**：
- 把兩份 RSDC template 第 2 章 Dataflow 裡名為 Flowchart 的部分改稱 DFD，EN 與 twin 一起改。
  - 標準一起改，併入 261010。
  - RSDC Checker 改成依圖、而不是依名稱找圖，名稱改了也不會靜默跳過圖的檢查。

**Raised**：
- 2026-10-09，檢視兩份 template 的 Dataflow 時提出。

**Depends on**：
- —

**Related**：

- —

## 1. 背景

提議：RSDC-Skill-System-tmp 與 RSDC-App-tmp（EN 與 tw 都改）第 2 章的 Dataflow 裡，把名為 **Flowchart** 的部分改稱 **DFD**。
那張圖本來就是 DFD（標準與 [DFD.md](../skill-groups/common/references/DFD.md) 都這麼說），"Flowchart" 這個名稱容易讓人以為是一般流程圖。

### 評估

評估（2026-10-09）：**值得改**，但 RSDC Checker 要一起改成不依賴名稱。

- **名稱說錯了圖的種類。**
  這張圖是 DFD：標準說 Dataflow "is drawn as a DFD"，[DFD.md](../skill-groups/common/references/DFD.md) 開頭就是 "A DFD — data flow diagram — is how every flow in these documents is drawn"，圖例講的也是 DFD 的形狀與線。
  flowchart 一般指控制流程圖——接下來做什麼、在哪裡分岔——而不是資料往哪裡流。
  這個名稱多半是從 mermaid 的語法 `flowchart TB` 帶過來的。
- **在 MermaidView-RSDC 已經造成混淆。**
  那份設計的主題就是 mermaid 的 flowchart（它追蹤 flowchart 的節點），文件裡三十幾處 "flowchart" 都指它處理的圖；第 125 行它自己的 Dataflow 部分也叫 Flowchart，讀者分不出哪一個是設計本身的圖。
- **成本低。**
  標準與兩份 template 各一兩處；同一天的修改併入 261010（Task 4 定下的做法），template 記的版本不必改。
- **要一起處理的風險。**
  RSDC Checker 寫死 `'Flowchart' in part_at`（現在是第 499 行）：只改名稱，圖的每一項檢查——圓角框、hexagon、節點形狀、藍線、圖例，以及 Task 3 之後從圖取得 stage 名稱的「每個 stage 都有元件執行」與 stage 清單比對——都會悄悄跳過，不報錯。
  不要只把字串換成 `'DFD'`：改成找 Dataflow 裡的第一張 mermaid 圖、找不到就 FAIL，日後再改名，檢查也不會靜默失效。

## 2. 結論

- 標準（併入 261010）的 Required content 第 1 項改為 **DFD**，寫成 "the diagram of the stages"，並新增條目 **The diagram is called a DFD.**
- RSDC-Skill-System-tmp 的 `### Flowchart` 改成 `### DFD`，Execution Flow 指示行改成 "a DFD"；RSDC-App-tmp 的 `**Flowchart.**` 改成 `**DFD.**`；各與 twin 一起改。
- `check_rsdc.py` 改成取 Dataflow 裡的第一張 mermaid 圖，找不到就 FAIL（新的檢查 "the Dataflow holds its DFD"），訊息裡的 flowchart 改成 DFD；跳過 mermaid 關鍵字的兩處不改。
- 驗證通過：EN／tw 逐行一致，樣本 single 與 pair 都 PASS；反向測試顯示 template 與文件都改名而 Checker 不動時，圖的檢查仍全部執行。
- 留下的問題：
  - StopPriceChecker-RSDC 與 MermaidView-RSDC（各與 twin）的 `#### **Flowchart**` 下次對齊時改成 DFD。
  - check-skill 的 `checking-criteria.md` 的 "drawn as a mermaid flowchart" 沒改，留給 check-skill 自己的修改。
- 來源：Status、「評估」、「收集的資料」的「做了什麼」、「要做的」的「留下的」與「驗證」；沒有以 `task 5:` 開頭的 commit。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 做了什麼

做了什麼（2026-10-09，照上面的建議；EN 與 tw 一起改、逐行對齊）：

- **標準**（併入 261010）：Required content 第 1 項改為 **DFD**，寫成 "the diagram of the stages"，避免「DFD：一張 DFD」；261010 開頭補半句，並新增條目 **The diagram is called a DFD.**
- **RSDC-Skill-System-tmp**：`### Flowchart` → `### DFD`；Execution Flow 指示行的 "a flowchart in the notation of the DFD" → "a DFD"（tw「一張 DFD 記法的 flowchart」→「一張 DFD」）。
- **RSDC-App-tmp**：`**Flowchart.**`／`**Flowchart。**` → `**DFD.**`／`**DFD。**`。
- **RSDC Checker**：圖改成「Dataflow 裡的第一張 mermaid 圖」，找不到就 FAIL（新的檢查 "the Dataflow holds its DFD"）；圖例在圖所在的那一部分裡找；訊息裡的 flowchart 改成 DFD，`check_skill` 的兩則也一樣。
  跳過 mermaid 關鍵字的兩處（那裡的 `flowchart` 是語法）不改。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

### 要改的地方

要改的地方（2026-10-09 搜尋的結果）：

- **[RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md)**：第 93 行的 `### Flowchart` 小節標題；tw 檔同一行，標題兩邊要逐字相同。
- **[RSDC-App-tmp.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md)**：第 67 行的粗體小標 `**Flowchart.**`；tw 檔是 `**Flowchart。**`。
- **標準**：[RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) 第 40 行 Dataflow 的 Required content 第 1 項就叫 **Flowchart**（"a DFD of the stages"），tw 同一行。
  template 只改不動標準，兩邊的名稱就不一致；建議標準一起改，並發一個新版本、在 "Changes in This Version" 記下。
- **RSDC Checker**（`.github/common/skills/gen-rsdc-skill/scripts/check_rsdc.py`）：第 494 行寫死 `'Flowchart' in part_at`，Dataflow 的部分名稱雖然從 template 讀取（`DATAFLOW_PARTS`），這一處沒有。
  只改 template 不改這裡，圖的檢查（hexagon、圓角框、節點形狀、藍線、圖例）會悄悄全部跳過，卻不報錯；而且 Task 3 之後 stage 名稱也從這張圖取得，「每個 stage 都有元件執行」與 stage 清單的比對也會跟著跳過。
  同檔第 490～509 行的註解與訊息文字也提到 flowchart，可一起改（2026-10-09 Task 3 完成後的行號）。
- **已寫好的 RSDC**：InvestForge 的 `StopPriceChecker-RSDC.md` 與 tw 各有 1 處 Flowchart，下次對齊時一起改；在那之前，Checker 會報 Dataflow 沒有這一部分。
- **不用改**：mermaid 程式碼裡的 `flowchart TB` 是 mermaid 的語法，不是名稱；`check-wiki-doc`、`check-skill` 的 script 只是跳過 mermaid 的關鍵字。
  template 3.2 Execution Flow 指示行的 "a flowchart in the notation of the DFD" 是一般用語，可順手改成 "a DFD"。

### 更新後的範圍

更新後的範圍（2026-10-09 重新搜尋；上面列的行號有幾處已因 Task 3、4 與第 3、4 章對齊而移動）：

- ✅ Step 1 - **標準**：RSDC-Standard.md 與 tw 第 40 行 Required content 第 1 項。
  改名時要改寫 "a DFD of the stages"，免得寫成「DFD：一張 DFD」。
- ✅ Step 2 - **RSDC-Skill-System-tmp** 與 tw：第 93 行 `### Flowchart`；第 303 行 Execution Flow 指示行的 "a flowchart in the notation of the DFD" → "a DFD"。
- ✅ Step 3 - **RSDC-App-tmp** 與 tw：第 67 行 `**Flowchart.**`／`**Flowchart。**`。
- ✅ Step 4 - **RSDC Checker**：第 495～514 行（找圖的方式、註解與訊息）；第 889、892 行 `check_skill` 訊息裡的 "the skill's flowchart" 可一起改成 DFD。
  第 246、291 行是跳過 mermaid 關鍵字，不改。
- ✅ Step 5 - **已寫好的文件**（下次對齊時改）：StopPriceChecker-RSDC 與 tw 第 161 行、MermaidView-RSDC 與 tw 第 125 行的 `#### **Flowchart**`。
  MermaidView-RSDC 第 312 行的 "The Graph of a Flowchart" 與其他提到 flowchart 之處，說的是它處理的 mermaid 圖，不改。
  其他寫好的 RSDC（Home、SkillCompiler、EvernoteCli、InvestForge 的十幾份）都沒有這個部分名稱。
- ⊘ Step 6 - **可順手改**：check-skill 的 `checking-criteria.md` 第 108 行 "drawn as a mermaid flowchart" 指的是 mermaid 的圖種，不算錯，可改成 "drawn in mermaid as a DFD"。
  （不算錯，留給 check-skill 自己的修改）
- **不屬於本項**：check-stop-price 的 `SKILL.md` 與 tw 的 `## Flowchart`，是 skill 自己舊格式、分成幾部分的 Dataflow；SKILL template 現在只要一張圖，gen-rsdc-skill 的 Step 9 重新產生它時就會消失。

### 建議的做法

建議的做法：名稱用 **DFD**（DFD.md 的標題，也是全 repo 的用語）；標準併入 261010，在 changelog 加一條；Checker 改成依圖而不是依名稱找；EN 與 tw 一起改。

### 留下的

留下的：

- **已寫好的文件**：StopPriceChecker-RSDC 與 tw 第 161 行、MermaidView-RSDC 與 tw 第 125 行的 `#### **Flowchart**`，下次對齊時改成 DFD；在那之前，Checker 會把 StopPriceChecker-RSDC 報成 Dataflow 的部分不符，但圖本身照樣被檢查。
- **沒做的順手改**：check-skill 的 `checking-criteria.md` 第 108 行 "drawn as a mermaid flowchart"——屬於另一個 skill，說的也是 mermaid 的圖種，不算錯；留給 check-skill 自己的修改。

## 5. 驗證

驗證：

- 標準 148 行、Skill-System template 366 行、App template 329 行，EN／tw 每行類型一致、標題相同；chinese 的 parity 結果與 HEAD 相同。
- 用 template 填的樣本：single PASS（29 項）、pair PASS（13 項），唯一的警告與之前相同。
- 反向測試：只有文件改掉部分名稱 → 部分順序 FAIL，圖的檢查照跑；拿掉圖 → FAIL；template 與文件都改成別的名稱、Checker 不動 → 圖的檢查仍全部執行，原本的靜默跳過不會再發生。

## 6. 知識

—

## 7. 日誌

### 2026-10-09

#### 當天摘要

- 提出
  - 提出：檢視兩份範本的 Dataflow 時，發現 Flowchart 這個名稱說錯了圖的種類。
- 評估與決定
  - 評估後決定把名稱改為 DFD，RSDC Checker 改成依圖、而不是依名稱找圖。
- 實作
  - 實作完成：標準、兩份範本與 RSDC Checker 都已改。

#### 當天成果

- 狀態：完成——Flowchart 改稱 DFD，標準、兩份 template 與 RSDC Checker 都已改。

### 2026-10-16

#### 當天摘要

- 重排格式
  - 依 `tasks/CLAUDE.md` 的格式重排成六章，內容沒有改。

#### 當天成果

- 狀態：完成——2026-10-09 照評估實作：Dataflow 的第一部分改稱 DFD（標準併入 261010），RSDC Checker 改成依圖、而不是依名稱找。

### 2026-10-18

#### 當天摘要

- 改連結
  - 2026-10-16 那一行連到的 `tasks/CLAUDE.md` 已刪除，連結改成 inline code，字句沒有改（[[Task 62.1]]）。

#### 當天成果

- 狀態：完成——2026-10-09 照評估實作：Dataflow 的第一部分改稱 DFD（標準併入 261010），RSDC Checker 改成依圖、而不是依名稱找。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：完成——2026-10-09 照評估實作：Dataflow 的第一部分改稱 DFD（標準併入 261010），RSDC Checker 改成依圖、而不是依名稱找。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——2026-10-09 照評估實作：Dataflow 的第一部分改稱 DFD（標準併入 261010），RSDC Checker 改成依圖、而不是依名稱找。

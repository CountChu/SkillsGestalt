# Task 132.11 - c4 畫單一檔的 component，並可指定 C4 Dir

**Status**：
- 完成——c4 的 prompt 可以指定 C4 Dir、單一 module 的 container 也畫一個 component、template 補上頁面內的 flow；`/check-skill c4` 的 3 個 finding 與 2 個 checker 缺陷都已處理。

**Goal**：
- c4-modeling-rules.md 與 twin：只有一個 module 的 container，那個 module 也是一個 component。
- c4 的 prompt 可以再給一個 C4 Dir，SKILL.md、README 與 twin 跟著改。
- RSDC-App-tmp.md 與 twin 的 Execution Flow 寫明：留在頁面內的 flow，Dynamic view 那一格寫 `—`。
- 已畫好的 model 不受影響，或記下重跑 c4 後的變化；照 c4 的 README 跑檢查，需要時在 CHANGES.md 加 entry。

**Raised**：
- 2026-11-18，做 [[Task 132.5]] 的盤點時，Home、ReviewPage 與 MermaidView 對照 c4 的規則與 `check_rsdc.py --c4`，找到兩類只改 RSDC 修不了的不一致；使用者決定另開 sub task，132.5 等它。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.5]] - 舊格式的 RSDC 改成新格式 | 等這個 task，Home 與 ReviewPage 才能轉成新格式。 |
| [[Task 141]] - 決定 mermaid-view mod 的去留與 source 的位置 | 的 MermaidView 也會用到單一檔 container 的規則。 |

## 1. 背景

- [[Task 132.5]] 把舊格式的 RSDC 轉成新格式，每份要先跑 c4，再以 `check_rsdc.py --c4` 比對 RSDC 與 C4 model。
- A 類：[c4-modeling-rules.md](../skill-groups/common/skills/c4/references/c4-modeling-rules.md) 說「A container that holds only one module has no components」。
  - Home 的伺服器只有 `server.js`，model 會有 container「Node server」而沒有 component；Home-RSDC 的 3.3 卻有 Hub server。
  - check_rsdc.py 要求 Core Component Responsibilities 的每個 component 在 model 裡有同一組檔，而且至少有一個，3.2 Components 也至少要有一個子節嵌入 Component view；所以 Home 怎麼改都會 FAIL。
  - ReviewPage 的 Review Server（`scripts/review_server.js`）與 MermaidView 的 Quick Action 也是一個 module 的 container。
  - dynamic view 的 key 是 `Dynamic-<component>-<action>`，沒有 component 時沒有 id 可用。
- E 類：c4 只吃一個目錄，目錄有 SKILL.md 就當成 skill，C4 Dir 是 `references/c4/`；否則是 app，C4 Dir 是 `docs/c4/`。
  - Home 的程式在 `imp-home/server/`，Home-RSDC 在 `imp-home/references/`；ReviewPage 的程式在 asd-ste 的 `scripts/`，RSDC 在 `asd-ste/references/`。
  - 對 skill 目錄跑時，c4 畫出 skill 執行的所有程式（例如 `setup_target.py`、`check_ste.py`），每次重跑都要手動移除；路徑從 skill 目錄起算（`server/server.js`），和 Home-RSDC 寫給 target 的 `server.js` 不同；而 skill 只把 command 算成 action，頁面上的 flow 沒有 dynamic view。
  - 對 app 目錄跑時，C4 Dir 是 `server/docs/c4/`，不在 RSDC 旁邊，和 template 的「the C4 model beside this document」不一致。
- RSDC-App-tmp.md 的 Execution Flow 要每個使用者能啟動的 flow 一列，但留在頁面內、不呼叫伺服器的 flow 照 modeling rules 沒有 dynamic view，template 沒說那一格寫什麼。

## 2. 結論

- c4 的 prompt 在 app 的下一行可以給 C4 Dir，modeling rules 讓只有一個 module 的 container 也有一個 component，RSDC-App-tmp.md 補上頁面內的 flow 寫 `—`，見「收集的資料」的「改 c4 與 template」一節。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 決定

- 盤點後問了使用者，使用者選：
  - A 類：改 c4 的 modeling rules，只有一個 module 的 container 也把那個 module 畫成一個 component（使用者先問能不能不要 container；C4 的 component 一定在 container 裡，Containers、dynamic 與 Deployment 圖都靠 container，所以 container 不能省）。
  - E 類：改 c4，prompt 可以再給一個 C4 Dir，c4 對 app 的目錄跑，寫到 RSDC 旁邊，例如對 `imp-home/server` 跑、寫到 `imp-home/references/c4/`。
  - 範圍也含 RSDC-App-tmp.md 補一句：留在頁面內的 flow，Dynamic view 那一格寫 `—`。

#### 改 c4 與 template

- 動手前又問了兩輪 6 個問題，使用者都照建議選：
  - prompt 的第三行可以是一個目錄，作為 C4 Dir；順序是 app、C4 Dir、`run step N`，後兩行都可以沒有。
  - `source` 仍從 app 的根目錄起算，app 或 skill 仍看 app 目錄有沒有 SKILL.md；C4 Dir 不存在時就建立。
  - 規則寫成「A container that holds only one module has that module as its one component.」。
  - template 的 Execution Flow 加一行指示：「A flow that stays on its page and calls no route has no dynamic view: write `—` in its cell.」；skill 的 template 是每個 command 一列，command 都會呼叫程式，不改。
  - 驗證在 scratchpad 的 InvFinSight 複本與 Home 複本上做，InvestForge 不動；`/check-skill c4` 交給 subagent。
  - 一個 commit，CHANGES.md 加一則。
- c4 的 SKILL.md：C4 Dir 的定義加上 prompt 指名的目錄與它的用途；新的 Prompt 4 示範對 `imp-home/server` 跑、寫到 `imp-home/references/c4`，原本的 Prompt 4 改成 Prompt 5；Step 0 解析 C4 Dir，沒有指名時照舊，並寫明 `source` 仍從 app 起算。
  兩支 script 都以參數接收 C4 Dir，不必改。
- c4 的 README：C4 Dir 那一句與 outputs already written 的樹加上 prompt 指名的 C4 Dir；modeling rules 第 53 行改成新規則。
- twin：c4 的 SKILL、README、modeling rules 與 RSDC-App-tmp 四對檔，parity 都是 0 failure，WARN 和 HEAD 一樣，verify 通過；md-style 不變；`--standard` 仍是 PASS；check-rsdc 的 README 與 README-tw 重記 RSDC-App-tmp.md；description 是 1020 字。
- 驗證：
  - InvFinSight：c4 run 261117.7 的 model 中，程式 container 是 public（6 個 component）、node（2 個）與 scripts（4 個），其餘是 store，沒有只含一個 module 的程式 container，新規則不改變它；沒有重跑 c4。
  - Home：在 scratchpad 複製 imp-home，照新規則為 `server/` 寫 model（Node server 只有 `server.js`，所以有 component Server），寫到 `references/c4/`；`server/` 沒有 SKILL.md，所以是 app；validate OK，export 出 SystemContext、Containers、Components-node 與一個 dynamic view；Server 的 source 是 `server.js`，和 Home-RSDC 寫給 target 的路徑一致。
  - 這個 model 是照規則手寫的，不是 c4 的完整執行。
- c4 的 README 記錄的 chinese/SKILL.md 是 CHANGED，在這次之前就是，和這次的改動無關。

#### /check-skill c4

- `/check-skill c4`（run 261118.6，由 subagent 跑 Step 0 到 5）：1 個 issue、2 個 recommendation、2 個 checker 缺陷；使用者都照建議處理：
  - 4.1（issue，這次造成）：Step 0 重述了「`source` 從 app 的根目錄起算」；這句併進 modeling rules 第 38 行（「also when the C4 Dir is in a different directory」），Step 0 刪掉它。
  - 3.1（recommendation，這次造成）：description 加上「or a dir the prompt names」，刪掉「for a skill that embeds them in an RSDC」，長度 1006 字。
  - 1.1（recommendation，之前就有）：c4 README 記錄的 chinese/SKILL.md 是 CHANGED；讀了 dc7328f 的改動，只是改成 SKILL-tmp.md 的共用句子，翻譯的做法沒變，c4 的 twin 仍然符合，README 與 README-tw 重記它。
  - checker 缺陷：checking-criteria.md 第 206 行的 4.4 例子說的是舊規則，改成新規則下的例子，twin 跟著改。
  - checker 缺陷：Step 0 原本先建立 C4 Dir、才檢查 app 是不是目錄，app 給錯時會留下空目錄；改成檢查 app 之後才建立 C4 Dir。
- twin 由 chinese run 261118.26 到 261118.30 改（c4 的 SKILL、README、modeling rules，RSDC-App-tmp 與 checking-criteria），parity 都是 0 failure，WARN 和 HEAD 一樣，verify 通過；md-style 不變；c4 README 的 header quote 全部 UNCHANGED。
- checking-criteria.md 只改了一個例子，沒有重跑 `/check-skill check-skill`；dashboard 上 c4 這一列要再跑一次 `/check-skill c4` 才會更新。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - c4-modeling-rules.md：只有一個 module 的 container，那個 module 也是一個 component；改它的 twin。
- ✅ Step 2 - c4 的 prompt 可以再給一個 C4 Dir：SKILL.md 的 Step 0 解析它、Prompt Examples 加一例，C4 Dir 的定義與 Viewer Opener 跟著改；README 與 twin 跟著改。
- ✅ Step 3 - RSDC-App-tmp.md 與它的 twin 的 Execution Flow 補一句：留在頁面內的 flow，Dynamic view 那一格寫 `—`；重記宣告這份 template 的 README。
- ✅ Step 4 - 確認已畫好的 model（InvFinSight 等）不受影響，或記下重跑 c4 後的變化。
- ✅ Step 5 - 照 c4 的 README 跑檢查；看 Forge 要不要做什麼，要的話在 CHANGES.md 加 entry（`/c4` 對 InvFinSight 的檢查改在 scratchpad 的複本上做）。

## 5. 驗證

- 在 scratchpad 的 Home 複本上，以新的 prompt 對 `server/` 跑 c4、寫到 `references/c4/`：model 有 Hub server 這個 component，路徑是 `server.js`，C4 Dir 在 Home-RSDC 旁邊。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-18

#### 當天摘要

- 提出
  - 建立 sub task：[[Task 132.5]] 的盤點找到 A 類與 E 類的不一致，使用者決定改 c4 的規則與 prompt，並補 template 的一句。
- 改 c4 與 template
  - 開始：c4 的 prompt 可以指定 C4 Dir、單一 module 的 container 也畫一個 component、template 補上頁面內的 flow；在 Home 複本上驗證；CHANGES.md 加一則；狀態改成進行中。
- 結案
  - 完成：`/check-skill c4` 的 2 個 finding 與 1 個舊的 CHANGED 修好，2 個 checker 缺陷也修好；狀態改成完成。

#### 當天成果

- 狀態：完成——c4 的 prompt 可以指定 C4 Dir、單一 module 的 container 也畫一個 component、template 補上頁面內的 flow；`/check-skill c4` 的 3 個 finding 與 2 個 checker 缺陷都已處理。

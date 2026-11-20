# Task 141 - 決定 mermaid-view mod 的去留與 source 的位置

**Status**：
- 尚未開始——mermaid-view 的 source 分散在三處，mod 的 source 已不在這台電腦，c4 讀不到；要先決定 mod 的去留與 source 放在哪裡，MermaidView-RSDC 才能轉成新格式。

**Goal**：
- 決定 mermaid-view mod 的去留：找到 mod 的 source，或從系統移除 mod。
- 決定 mermaid-view 的 source 放在哪裡，讓 c4 讀得到，並和 `~/Library` 裡的檔保持一致。
- MermaidView-RSDC 照 [[Task 132.5]] 的做法轉成新格式。

**Raised**：
- 2026-11-18，做 [[Task 132.5]] 的盤點時找到；使用者決定把 MermaidView 移出 132.5，另開 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.5]] - 舊格式的 RSDC 改成新格式 | 把 MermaidView 移到這裡；MermaidView-RSDC 照它的做法轉成新格式。 |
| [[Task 132.11]] - c4 畫單一檔的 component，並可指定 C4 Dir | 改 c4 的單一檔 component 規則，Quick Action 也用到。 |

## 1. 背景

- [MermaidView-RSDC.md](../mods/mermaid-view/MermaidView-RSDC.md) 還是舊格式；[[Task 132.5]] 要先對它的 source 跑 c4，再轉成新格式。
- 盤點時找到的 source：
  - Quick Action：Python 嵌在 `~/Library/Services/顯示 Mermaid 圖.workflow/Contents/document.wflow` 的 COMMAND_STRING 裡，是 XML escape 過的 heredoc。
  - Drawing Files：`~/Library/Application Support/mermaid-view/` 下的 `mermaid-view.js`、`mermaid-view.css` 與 `mermaid.min.js`。
  - mod：RSDC 的 3.3 寫在 `~/.claude/dev-mods/438db5fa-…/mermaid-view/`，但 `~/.claude/dev-mods` 是空的，`register.tsx` 與 `tests/regen_fixtures.py` 都找不到。
- c4 只吃一個目錄，source 是從那個目錄起算的路徑，所以現在讀不到這三處。
- 盤點也看到：mod 一旦拿掉，Dataflow 的「Find the documents」沒有 component 執行；Execution Flow 有一張手畫的 Highlight 圖；頁面內的 action 都不呼叫伺服器，model 會沒有 dynamic view；2.1 的 **Component** 是流程圖的節點，和 C4 的 component 撞名。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ mod 的 source：在其他機器、git 歷史或備份裡找。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 找不到 mod 的 source 時，是否把 mod 從系統移除，連帶「Find the documents」與 `/mermaid` 入口一起改。
- ⬜ source 放在哪裡：例如把 Quick Action 的 Python、Drawing Files 與 mod 複製成一個目錄給 c4 讀，以及它和 `~/Library` 裡的檔怎麼保持一致。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 找 mod 的 source：在其他機器、git 歷史或備份裡；找不到時，決定 mod 從系統移除，連帶「Find the documents」與 `/mermaid` 入口一起改。
- ⬜ Step 2 - 決定 source 放在哪裡：例如把 Quick Action 的 Python、Drawing Files 與 mod 複製成一個目錄給 c4 讀，以及它和 `~/Library` 裡的檔怎麼保持一致。
- ⬜ Step 3 - 照 [[Task 132.5]] 的做法把 MermaidView-RSDC 轉成新格式。

## 5. 驗證

- c4 讀得到 mermaid-view 的 source，`check_rsdc.py --c4` 對 MermaidView-RSDC 的比對差異是 0。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-18

#### 提出

- [[Task 132.5]] 的盤點找到 mermaid-view 的 source 分散、mod 的 source 不見；使用者決定另開 task。

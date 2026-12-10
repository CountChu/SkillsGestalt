# Task 215 - AppDock 首頁有兩種模式：dock 表格與展開所有 dock 的 app

**Status**：
- 完成——AppDock 的首頁有兩種 mode，預設的 Docks 是 dock 表格，`./?mode=apps` 的 All apps 列出每個 dock 的 app；程式、RSDC pair、Wireframe pair 與 C4 model 都用 mode，因為 RSDC 用 view 指 C4 的圖。

**Goal**：
- AppDock 控制埠的 overview 頁有兩種模式：第 1 種是現在的 dock 表格，第 2 種展開所有 dock 的 app。
  - 兩種模式都寫進 AppDock 的 RSDC pair 與 Wireframe pair。

**Raised**：
- 2026-12-03，使用者要首頁除了 dock 表格，也能一次看到所有 dock 的 app

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 177]] - AppDock：把 imp-home 的 seed 做成所有 Forge 共用的 home app | 它建立了 AppDock。 |
| [[Task 213]] - 修正 imp-app 在 check-skill run 261203.1 與 Task 162.1 實跑的 finding | 本 task 用它修好的 imp-app 跑 update。 |

## 1. 背景

- AppDock 的 overview 頁在控制埠 8780，只有一張表，每個 dock 一列：Dock、Title、Port、Status、Forges 與 Apps 的數目。
  - 要看一個 dock 的 app，得先點它的 port，到那個 dock 頁。
- 使用者要的原文：「AppDock的首頁要有兩種模式，目前是第1種。第2種模式是展開所有dock的app」。
- AppDock 由 imp-app 管理，lifecycle record 的 phase 是 `doc`，所以改程式用 imp-app 的 **update**，文件留給之後的 **doc**。

### 白話說明

AppDock 的首頁現在只列出有哪些 dock，看不到每個 dock 裡有哪些 app。
這個 task 讓首頁多一種模式，把每個 dock 的 app 按鈕都直接列出來，用頁面上的連結切換。
一句話：讓 AppDock 首頁可以切換成直接列出所有 app 的模式。

## 2. 結論

- AppDock 的首頁有兩種 mode：預設的 Docks 是 dock 表格，`./?mode=apps` 的 All apps 每個 dock 一區，列出它的 app 按鈕。
  - 起初叫 view，但 RSDC 也用 view 指 C4 的圖，所以改名為 mode；舊網址 `?view=apps` 現在顯示 dock 表格。
- RSDC pair、Wireframe pair 與 C4 model 都寫到兩種 mode，`check_rsdc.py --c4` 與 `--tw --keep` 都是 PASS，gate 說文件沒有落後於程式。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ overview 頁的程式、樣式、unit test，以及 RSDC 與 Wireframe 裡寫到 overview 頁的章節。

### 收集的資料

- overview 頁由 `app.js` 的 `renderOverview` 產生，路由是 `/`；dock 頁由 `renderDockPage` 產生，app 按鈕的樣式在 `public/app.css`。
- 改動會落在 RSDC 的 2.1 Overview page、2.8、2.9 的 `/`、3.6、4.1、4.5，以及 Wireframe 的 1 與 3；C4 model 的結構不變。

### 要問使用者的問題

- ✅ 怎麼切換、預設哪一種、第 2 種怎麼排、沒打開與沒有 app 的 dock 怎麼顯示。
- ✅ 用什麼流程改、按鈕連到哪裡、怎麼驗證、要不要 commit 與開 task。

### 使用者的回答

使用者每一題都選了建議的選項，只有開 task 是在 commit 被 hook 擋下後改選的。

- 頁面上的連結切換，模式在網址裡：`./?view=apps`；預設是第 1 種，dock 表格。
- 第 2 種模式每個 dock 一區，區內是和 dock 頁一樣的 app 按鈕；沒打開的 dock 與沒有 app 的 dock 照樣列出，標出狀態。
- mount 的按鈕連到它的 dock port，只是連結的 app 連到它的 href。
- 用 imp-app 的 update，使用者試用後再 doc；加 unit test 並跑全部測試。
- 先選不開 task；commit 時 hook 要求 `task N:` 的前綴，於是改選開本 task。
- doc 之後，RSDC 的 3.2 與 3.4 也用 view 指 C4 的圖，於是使用者決定把首頁的 view 改名為 mode：
  - 網址改成 `./?mode=apps`，舊的 `?view=apps` 當成不認得的值，顯示 dock 表格。
  - 程式裡全部改：`VIEWS`、`viewSwitch`、CSS 的 `.views`、註解與兩個 test 的名字；registry 的 `docks.view()` 是另一個意思，保留。
  - 值 `docks`、`apps` 與標籤 `Docks`、`All apps` 不變。
  - 用 imp-app 的 update 再 doc；mode 加進 RSDC 的 Technical words。
  - History.md 的舊條目、日誌與舊 commit 保留，新紀錄寫明改名與原因。
  - update 後重啟 8780 的 AppDock，接著直接 doc；每個 step 後 commit，doc 後標成完成。

## 4. 要做的

- ✅ Step 1 - 以 imp-app 的 update 改 `app.js`、`public/app.css` 與 `tests/app.test.js`，在拋棄式副本上證明，然後 commit。
- ✅ Step 2 - 使用者用 start 試用之後，以 imp-app 的 doc 把兩種模式寫進 RSDC pair 與 Wireframe pair，然後 commit。
- ✅ Step 3 - 以 imp-app 的 update 把程式裡的 view 改名為 mode，網址變成 `./?mode=apps`，重啟 8780 的 AppDock，然後 commit。
- ✅ Step 4 - 以 imp-app 的 doc 把 mode 寫進 RSDC pair、Wireframe pair 與 C4 model，然後 commit，並把本 task 標成完成。

## 5. 驗證

- test runner 全部通過，含兩個新的 node case。
- 在瀏覽器裡兩種模式都看得到，連結能切換。
- doc 之後 `check_rsdc.py --c4` 沒有 `[FAIL]`。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-03

#### 當天摘要

- 提出
  - 使用者要 AppDock 首頁除了 dock 表格，也能展開所有 dock 的 app；每一題都選建議的選項，commit 被 hook 擋下後開本 task。
- Step 1：imp-app update 2
  - `app.js` 加了 `renderAllApps`、`viewSwitch`、`appAddress`，路由 `/` 讀 `view`；`public/app.css` 加了 `.views`、`section.dock` 與 `a.off`。
  - 兩個新的 node case；test runner 在拋棄式副本上 29 of 29 pass，正式的 AppDock 與 `registry.local.json` 沒有動到。
- Step 2：imp-app doc
  - 使用者在 8780 試用後說「滿意」；subagent 寫了 RSDC 的 2.1、2.8、2.9、3.4、3.6、4.1、4.5 與 Wireframe 的 1、3、4、5、6。
  - 掃描在拋棄式副本上跑；`check_rsdc.py --c4` 51 passed；twin 由 chinese run 261203.12 與 261203.13 改，parity 0 failure。
  - subagent 發現 RSDC 的 3.2 與 3.4 也用 view 指 C4 的圖，同一個字有兩個意思。
- Step 3：imp-app update 3，view 改名為 mode
  - 使用者決定改名，8 題都選建議的選項，只有 update 後直接 doc、不等試用。
  - `MODES`、`modeSwitch`、`.modes`，網址是 `./?mode=apps`，`?view=apps` 顯示表格；29 of 29 pass；8780 重啟成新程式。
- Step 4：imp-app doc 3
  - 指首頁的 view 都改成 Mode 與 mode，指 C4 圖的 view 保留；2.1 寫明 view 指 C4 的圖，2.8 寫明舊網址的代價。
  - `mode` 是 STE 核可的字，Technical words 不必加；twin 依 chinese skill 的規則把 glossary 的 Mode 留英文。
  - `check_rsdc.py --c4` 51 passed，`--tw --keep` PASS；chinese run 261203.14 與 261203.15，c4 run 261203.4 的結構不變；gate PASS。

#### 當天成果

- 狀態：完成——AppDock 的首頁有兩種 mode，預設的 Docks 是 dock 表格，`./?mode=apps` 的 All apps 列出每個 dock 的 app；程式、RSDC pair、Wireframe pair 與 C4 model 都用 mode，因為 RSDC 用 view 指 C4 的圖。
- commit：`3b761236` 是 Step 1，`4fe9c30a` 是 Step 2，`41370885` 是 Step 3，結案是當天最後一個 task 215 的 commit；commit 只在本機。
- 8780 的 AppDock 在跑新程式，兩個 dock 都開著；Structurizr local 在 http://127.0.0.1:8080/。

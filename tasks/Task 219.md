# Task 219 - imp-dodo-ctl：前置 task 與執行紀錄，前置沒完成就擋下 Run

**Status**：
- 完成——DodoCtl 有執行紀錄 `.doit-db/records.json` 與 app config 的 `requires`、`peerApps`；前置 task 正在跑、上次失敗、或今天沒有 pass 時，點 Run 會被擋下，顯示原因與 Run anyway

**Goal**：
- 點 Run 時，前置 task 沒跑完或是舊的，就顯示錯誤，不跑
  - 前置 task 可以在另一個 dodo 檔，也可以在另一個控制頁
  - 仍可以確認後強制執行

**Raised**：
- 2026-12-04，Task 56 @ InvestForge：InvTradeCtl 與 InvForgeCtl 的 `d_6` 有先後，使用者要控制頁替他檢查

**Depends on**：
- [[Task 218]]

**Related**：

| Task | Reason |
| --- | --- |
| Task 57 @ InvestForge - InvCtl 改名 InvForgeCtl，改用 common 的 imp-dodo-ctl | InvForgeCtl 設定 `d_6` 的前置 |
| Task 5 @ InvestTrade - InvTradeCtl 與 AppDock 的 dock inv-trade | InvTradeCtl 設定 `d_5`、`d_6` 的前置 |
| Task 27 @ InvestFeed - InvFeedCtl：dock inv-feed 上的 dodo 控制頁 | InvFeedCtl 設定 `d_3_3` 的前置 |

## 1. 背景

- DodoCtl 不保存執行紀錄：狀態只在頁面的記憶裡，重新整理就沒了。
- 每天的 task 有先後：InvTradeCtl 的 `d_4`、`d_5`、`d_6`，InvForgeCtl 的 `d_6` 讀 InvTradeCtl 的 `d_6` 寫的 trade-hist-timeline，InvFeedCtl 的 `d_3_3` 讀 InvTradeCtl 的 `d_3_3` 送來的輸入。
- 分開在三個控制頁點時，順序只能靠人記。

### 白話說明

每天的工作有先後，前一個沒做完就做下一個，會用到舊的資料。
這個 task 讓控制頁記下每個工作上次什麼時候做完、成功或失敗，按下一個工作之前先檢查前一個今天做完了沒有。
已經完成：前一個沒做完時，控制頁顯示 Blocked 與原因，仍可以按 Run anyway 硬做。

一句話：控制頁會替你檢查前一個工作今天做完了沒有。

## 2. 結論

- 執行紀錄是 app dir 的 `.doit-db/records.json`：每個 task 一筆，key 是 dodo 檔的絕對路徑與 task 名稱，記 `status`、`start`、`end`、`lastPass`（RSDC 2.12）。
  - 只有從頁面點的整個 task 會寫：它的進度回報的 task（相依也算），以及 action 經巢狀 `doit` 呼叫的設定中檔案的 task，跟著那個 action。
  - 單跑一個 action、在終端機跑的 `doit` 都不寫。
  - app 準備時，自己的紀錄中仍是 `running` 的，改成 `fail` 並標 `interrupted`。
- app config 加兩個可省略的 key：`doDoFiles` 項目的 `requires`（task → 前置清單，前置是同檔的 task 名稱或 `{ file, task }`），與 `peerApps`（其他 DodoCtl 的目錄，它們的紀錄也算）。
- 前置沒有紀錄、正在跑、上次失敗、被中斷、或上次 pass 在今天 00:00 之前，`POST /api/run` 回 `409`，不 spawn；`force=1` 照跑。
- 頁面：被擋下的 run target 顯示 `Blocked`，日誌列出原因，task 節點出現 Run anyway。
- 前置的檔案只是紀錄的 key，從不讀取或執行（guard 12）。
- 三個 Forge 的設定：InvTradeCtl `d_5` 要 `d_4`、`d_6` 要 `d_5`；InvForgeCtl 的 dodo.py `d_6` 要 InvestTrade 的 `d_6`；InvFeedCtl `d_3_3` 要 InvestTrade 的 `d_3_3`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ DodoCtl 有沒有保存執行紀錄

### 收集的資料

- 沒有：`.doit-db` 每個 task 一個 doit 資料庫，task 沒有 `file_dep`，所以裡面沒有可用的狀態；頁面的狀態只在記憶裡。

### 要問使用者的問題

- ✅ 前置寫在哪裡、怎樣算舊、跨控制頁、擋下時怎麼做、哪些執行算數、設定哪些、記在哪、怎麼驗證

### 使用者的回答

- 2026-12-04：寫在 dodoCtl 設定；今天沒有 Pass 就擋；支援跨控制頁，讀對方紀錄檔；顯示錯誤並附「仍要執行」；整個 task 含巢狀算數；設定剛談到的幾條；SkillsGestalt 開新 task，三個 Forge 的 task 各加 Step；測試與試跑實例驗證，每個 repo commit，不 push。

## 4. 要做的

- ✅ Step 1 - `app.js` 的執行紀錄與前置檢查，頁面的 Blocked 與 Run anyway
- ✅ Step 2 - RSDC、Wireframe 與中文版
- ✅ Step 3 - 以試跑實例驗證
- ✅ Step 4 - 三個 Forge 設定前置，組裝並重啟 AppDock

## 5. 驗證

- 試跑：scratchpad 的兩個 probe app（3297、3296）互為 peer，`app.js` 與 `index.html` 和 skill 的相同。
  - 前置沒有紀錄、失敗、正在跑、被中斷、昨天 pass：`409`，原因各自正確；`force=1` 照跑；前置 pass 後就跑。
  - ProbeA 的 `nest` 經 `doit -f b.py inner` 寫下 `b.py::inner` 與它的相依 `inner_dep`；ProbeB 的 `after` 要 `inner`，讀 ProbeA 的紀錄後就跑；巢狀呼叫失敗時，`broken` 記成 `fail`。
  - 單跑一個 action，紀錄的 md5 不變。
  - 頁面：`after_slow` 顯示 `Blocked`、原因與 Run anyway；按 Run anyway 後 `Pass`，Run anyway 再次隱藏。
- `lint_skill.py`：16 條 rule 都 PASS；RSDC 與 Wireframe 的中文版 `check_parity.py`：0 failure（chinese run 261204.30、261204.31）。
- 三個 Forge 組裝後，`app.js`、`server.js`、`index.html` 與 skill 的逐位元組相同；重啟 AppDock 後，三個控制頁的 `/api/dodo-files` 帶 `requires`，`peerApps` 與前置的檔案都存在。
- 沒有對三個 Forge 的 task 送出 run：前置剛好滿足時，它會做真正的工作。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 三個 Forge 的前置設定只屬於各自的 Forge。

## 7. 日誌

### 2026-12-04

#### 當天摘要

- 開 task
  - 使用者要控制頁在點 Run 時檢查前一個 task；問了 8 個問題後開本 task。
- 實作
  - `app.js` 加執行紀錄、前置檢查與 `409`；頁面加 Blocked 與 Run anyway；RSDC 加 2.12 與 guard 12，Wireframe 加狀態 Q、R。
- 驗證
  - 兩個 probe app 跑過每種原因、跨 app、巢狀與頁面；三個 Forge 設定前置並重啟 AppDock。

#### 當天成果

- 狀態：完成——DodoCtl 有執行紀錄 `.doit-db/records.json` 與 app config 的 `requires`、`peerApps`；前置 task 正在跑、上次失敗、或今天沒有 pass 時，點 Run 會被擋下，顯示原因與 Run anyway
- `skill-groups/common/skills/imp-dodo-ctl` 的 `app.js`、`index.html`、RSDC、Wireframe 與中文版，CHANGES.md。

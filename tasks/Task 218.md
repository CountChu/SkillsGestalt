# Task 218 - imp-dodo-ctl：通用的 dodo 控制頁 skill（從 InvestForge 的 imp-inv-ctl 搬來）

**Status**：
- 完成——imp-dodo-ctl 在 `common` 群組，app 叫 DodoCtl；InvestForge、InvestTrade 與 InvestFeed 各以 `config.shared.yaml` 的 `dodoCtl` 組裝 InvForgeCtl、InvTradeCtl 與 InvFeedCtl，三個都掛在 AppDock 上

**Goal**：
- 一份 dodo 控制頁的程式，由每個 Forge 以自己的名稱組裝
  - skill 在 `common` 群組，skill config 在 Forge 的 `config.shared.yaml`
  - 頁面與啟動訊息顯示 Forge 給的名稱，頁面認 `?file=`

**Raised**：
- 2026-12-04，Task 57 @ InvestForge：InvestForge、InvestTrade 與 InvestFeed 各要一個 dodo 控制頁，同一份程式由 common 的 skill 組裝

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| Task 57 @ InvestForge - InvCtl 改名 InvForgeCtl，改用 common 的 imp-dodo-ctl | 提出本 task，並把 InvestForge 的 InvCtl 改成 InvForgeCtl |
| Task 5 @ InvestTrade - InvTradeCtl 與 AppDock 的 dock inv-trade | 用本 skill 組裝 InvTradeCtl |
| Task 27 @ InvestFeed - InvFeedCtl：dock inv-feed 上的 dodo 控制頁 | 用本 skill 組裝 InvFeedCtl |

## 1. 背景

- InvestForge 的 skill imp-inv-ctl 組裝 InvCtl：列出 dodo 檔的 task，按一下就跑，串流輸出到 Pass 或 Fail。
- 它的程式不依賴 InvestForge，但 skill config（`config.yaml`）在 skill 裡，頁面的名稱 InvControl 寫死在程式裡。
- 頁面依設計只顯示第一個 dodo 檔，`?file=` 被忽略，所以 InvestForge 首頁的「InvCtl · task.py」按鈕其實打開 day.py。

### 白話說明

InvestForge 有一個網頁可以按鈕執行每天的工作，InvestTrade 與 InvestFeed 也想要一個。
這個 task 把那個網頁的程式搬到大家共用的地方，每個 Forge 用自己的設定與名稱各裝一份。
已經完成：三個 Forge 各有自己的控制頁，名稱各自不同。

一句話：dodo 控制頁變成共用的 skill，每個 Forge 各裝一份。

## 2. 結論

- 新 skill `skill-groups/common/skills/imp-dodo-ctl`；設計文件改名 `DodoCtl-RSDC.md`，Wireframe、SKILL、README 與中文版跟著改。
- skill config 是 Forge 的 `config.shared.yaml` 的 `dodoCtl`（`appDir`、`config`）；`build_app.py` 從 workspace 的 `config.yaml` 讀它，`title` 是必要的 key。
- app config 加 `title`；`GET /api/app` 給它；`server.js` 的啟動訊息與頁面的標題用它。
- 頁面的檔案：`?file=` 與某個設定中的 `path` 完全相同時是它，否則是第一個；標題只依設定清單設定，所以不會寫出被拒絕的檔案（RSDC 2.9、2.10）。
- CHANGES.md 記下 Forge 要做的事。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ imp-inv-ctl 的程式與文件裡，哪些地方寫死 InvestForge 或 InvCtl

### 收集的資料

- `server.js`、`index.html` 寫死 InvControl；`build_app.py` 讀 skill 裡的 `config.yaml`；文件寫 `apps/InvCtl`、`{skillGroups.dedi}`。
- `app.js` 的 `.venv` 是 app dir 往上兩層，在三個 Forge 都對。

### 要問使用者的問題

- ✅ 問題在 Task 57 @ InvestForge 問

### 使用者的回答

- 2026-12-04：skill 搬到 common，叫 imp-dodo-ctl；頁面認 `?file=`；四個 repo 各開 task、各做完一次 commit。

## 4. 要做的

- ✅ Step 1 - 搬 skill，改 `build_app.py`、`server.js`、`app.js`、`index.html`
- ✅ Step 2 - 改 RSDC、Wireframe、SKILL、README 與中文版
- ✅ Step 3 - 驗證

## 5. 驗證

- `lint_skill.py`：16 條 rule 都 PASS；四組中文版 `check_parity.py`：0 failure（chinese run 261204.5）。
- probe：在 scratchpad 的閒置埠，`title` 是 ProbeCtl 時啟動訊息是 `ProbeCtl running at …`；`ok` 是 Pass，`fails` 是 Fail。
- InvForgeCtl 在 `/inv-forge-ctl/`：`?file=..%2FInv%2Ftask.py` 的標題是 `InvForgeCtl — task.py`，`?file=nope.py` 是 `InvForgeCtl — day.py`。
- InvTradeCtl（3400）與 InvFeedCtl（3200）的 `/api/app` 與 `/api/tasks` 回答各自的名稱與 task。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 三個 Forge 的設定值只屬於各自的 Forge。

## 7. 日誌

### 2026-12-04

#### 當天摘要

- 開 task
  - 照 Task 57 @ InvestForge 開本 task，問題在那裡問過。
- 搬移與一般化
  - skill 搬到 common；skill config 改成 Forge 的 `dodoCtl`；app config 加 `title`，頁面認 `?file=`。
- 驗證
  - lint 與中文版檢查通過；probe 與三個 Forge 的控制頁都回答了。

#### 當天成果

- 狀態：完成——imp-dodo-ctl 在 `common` 群組，app 叫 DodoCtl；InvestForge、InvestTrade 與 InvestFeed 各以 `config.shared.yaml` 的 `dodoCtl` 組裝 InvForgeCtl、InvTradeCtl 與 InvFeedCtl，三個都掛在 AppDock 上
- `skill-groups/common/skills/imp-dodo-ctl` 與 CHANGES.md。

# Task 252 - 用 imp-app 取代 imp-dodo-ctl：DodoCtl 交給 imp-app，舊 skill 封存

**Status**：
- 完成——DodoCtl 在 `apps/DodoCtl` 由 imp-app 維護，只用 Node 與 Python 的標準函式庫；`build_app.py` 照收 Forge 舊的 `dodoCtl` 區塊；imp-dodo-ctl 已封存，CHANGES.md 告訴三個 Forge 怎麼改。

**Goal**：
- DodoCtl 由 imp-app 開發與維護，不再需要 imp-dodo-ctl。
  - 三個 Forge 的 DodoCtl 照常運作，前置檢查等功能都還在。
  - imp-dodo-ctl 搬到 `skill-groups/archived`，CHANGES.md 告訴 Forge 改用 imp-app。

**Raised**：
- 2026-12-13，[[Task 222]] 開始做時，使用者說應該用 imp-app 取代 imp-dodo-ctl；Task 222 因此取消。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 222]] - 修正 imp-dodo-ctl 在 check-skill run 261205.1 與 261205.2 的 RSDC finding | 本 task 取代它；它的 finding 隨 imp-dodo-ctl 封存而不再修。 |
| [[Task 218]] - imp-dodo-ctl：通用的 dodo 控制頁 skill（從 InvestForge 的 imp-inv-ctl 搬來） | 它建立了 imp-dodo-ctl。 |
| [[Task 219]] - imp-dodo-ctl：前置 task 與執行紀錄，前置沒完成就擋下 Run | 它加的功能交接後要保留。 |
| [[Task 225]] - imp-dodo-ctl：前置過時就擋下，沿 requires 往上查 | 它加的功能交接後要保留。 |
| [[Task 253]] - 兩份 RSDC template 跟上 data-types.md 的「前一次執行的紀錄」例外 | Step 3 的 `reverse` 停在 template 檢查，由它修好。 |
| [[Task 239]] - 評估支援 run step N 的長 skill 能否切成小 skill，目標是取消 run step N | 它的評估把 imp-dodo-ctl 算進範圍，因本 task 封存它而不評估。 |
| [[Task 243]] - 取消 run step N：11 個 skill、SKILL-tmp.md、gen-skill 與 check-skill 的判準 | 它的 11 個 skill 不含 imp-dodo-ctl；含 imp-app，本 task 的 Step 4 要用 imp-app。 |

## 1. 背景

- imp-dodo-ctl 是只為 DodoCtl 一個 app 寫的開發 SOP；imp-app 是做任何本機 web app 的通用 skill，有 vibe、reverse、update、doc、test、start 與 deploy。
- 兩者的做法不同：DodoCtl 用 Express，有安裝的相依套件；imp-app 的 app 只用標準函式庫，以一個 `app.config.json` 設定。
- DodoCtl 在三個 Forge 各組裝一份（InvForgeCtl、InvTradeCtl、InvFeedCtl），名稱與目錄由 `config.shared.yaml` 的 `dodoCtl` 區塊給。
- [[Task 222]] 要修 imp-dodo-ctl 的 **RSDC** 定義；使用者在開始做時決定改由本 task 用 imp-app 取代它。

### 白話說明

現在 DodoCtl 有一個專屬的 skill，其他 app 都用 imp-app 做；維護兩套做法比較累，也會有像 Task 222 那樣兩邊說法不一致的問題。
改成 DodoCtl 也交給 imp-app，專屬的 skill 就可以收起來。
一句話：DodoCtl 改用 imp-app 維護，imp-dodo-ctl 封存。

## 2. 結論

- DodoCtl 交給 imp-app：imp-app 接手（adopted）原有的程式，以 `reverse` 寫出文件，再以 `update` 換掉 Express，不必重做；新舊對照見表 1。
- 三個 Forge 的 `dodoCtl` 區塊不必改；它們照 CHANGES.md 改用新的 `build_app.py` 組裝、刪 `node_modules/`、重啟 AppDock。
- 中途另開 [[Task 253]]：兩份 RSDC template 沒跟上 `data-types.md`，擋住了 `reverse`。
- 留下的問題：
  - 設計文件 4.6 還有 8 個保留的 defect，例如邏輯在 server、guard 只在 server、listen 沒指定 host；以後用 imp-app 的 `update` 修。
  - UI 狀態 Loading 與 Database in use 沒有走到；4.5 的 Build app 一列仍是 not verified。
  - 前置一跑完立刻跑下一個，有時被報成 still running：done 先送出、紀錄稍後才寫。

**表 1：DodoCtl 的新與舊**

| 項目 | 舊 | 新 |
| --- | --- | --- |
| 原始碼 | imp-dodo-ctl 的 `server/` | `apps/DodoCtl` |
| 維護的 skill | imp-dodo-ctl | imp-app |
| 相依套件 | Express，要 `npm install` | 只用 Node 與 Python 的標準函式庫 |
| port 的 key | `serverPort` | `port`；`build_app.py` 照收 `serverPort` |
| Python | 寫死 app 目錄往上兩層的 `.venv` | `app.config.json` 的 `python`；`build_app.py` 沒給時填 `.venv` 的 Python |
| 組裝 | imp-dodo-ctl 的 `build_app.py` | `apps/DodoCtl/build/build_app.py` |
| 測試 | 沒有 unit test | 27 個 `node:test`，與 imp-app 的 UI test |
| 文件 | imp-dodo-ctl 的 `references/` | `apps/DodoCtl/docs/`，照 imp-app 的 template，有 `History.md` 與 C4 model |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ imp-app 能不能接手一個用 Express、有相依套件的 app；不能時差在哪裡。
- ✅ DodoCtl 的元件、設計文件、wireframe 與 `build_app.py` 的組裝，各對到 imp-app 的哪個做法。
- ✅ 三個 Forge 怎麼組裝與部署 DodoCtl，換成 imp-app 之後要改什麼。
- ⬜ 哪些 task、chore、CHANGES.md 與設定提到 imp-dodo-ctl 或 `dodoCtl`。

### 收集的資料

- [[261213#261213.2 - imp-app 能不能接手 DodoCtl|spike 261213.2]]：
  - Express 是唯一的障礙：DodoCtl 只用到 5 個路由、`express.json()` 與 `express.static()`；換成 44 行的標準函式庫 shim 之後，所有路由、SSE 串流、前置檢查與頁面都照舊。
  - DodoCtl 已有 imp-app 的大部分形狀：`server.js` 的 listen 有守住、`app.js` 匯出 `createApp`、只讀 `app.config.json`、頁面的位址是相對的；缺 `/healthz`、`start.cmd`、`README.txt` 與 unit tests，venv 的位置寫死。
  - imp-app 的 `gate.py` 把它當成 adopted：可以先 `reverse`，`update` 要在 `reverse` 之後。
- `apps/AppDock` 是 imp-app 做的 app，在本 repo，只用標準函式庫，它以 `createApp` 掛 DodoCtl。
- 三個 Forge 各以 `config.shared.yaml` 的 `dodoCtl` 區塊與 `build_app.py`，把 DodoCtl 組裝到自己的 `apps/<名稱>Ctl`；InvestForge 的 `peerApps` 指到 InvestTrade 的那一份。

### 要問使用者的問題

- ✅ spike 之後：imp-app 接手現有的 DodoCtl，還是用 imp-app 重做。
- ✅ `dodoCtl` 設定區塊與三個 Forge 的組裝怎麼改。
- ✅ Step 4 之前，要不要先另開 task 修 imp-app 的 `make_copy.py`：它在複本寫 `port`，DodoCtl 讀的是 `serverPort`；它也不複製 `node_modules`。

### 使用者的回答

- 開 task 時：開新 task、Task 222 取消；先做 spike 再決定怎麼交接；舊 skill 搬到 archived。
- spike 之後問了兩輪 8 題，都選建議：
  - app dir 是本 repo 的 `apps/DodoCtl`；三個 Forge 照舊自己組裝，`build_app.py` 搬進 `apps/DodoCtl/scripts`。
  - Step 2 開始時再問 1 題：imp-app 把 `scripts/` 當成只用標準函式庫的 Python kernel，而 `build_app.py` 用 PyYAML，所以改放 `apps/DodoCtl/build/`。
  - 先搬，以 imp-app 的 `reverse` 寫文件，再以 `update` 直接改 `app.js` 用 `http`，不留 shim。
  - 現有的 `DodoCtl-RSDC.md`、`Wireframe.md` 與中文版搬進 `docs/` 當 `reverse` 的參考，由 `reverse` 重寫，保留程式看不出的決定。
  - 缺的 `/healthz`、`start.cmd`、`README.txt`、unit tests 與 venv 的位置，跟換掉 Express 同一次 `update`。
  - 三個 Forge 那邊只寫 CHANGES.md，由它們的 follow-gestalt 做；每個 step 一個 commit。
- Step 4 之前問了 4 題，都選建議：
  - 不另開 task 修 `make_copy.py`：`update` 把 `serverPort` 改名為 imp-app 的 `port`，換掉 Express 後也沒有 `node_modules`，兩個毛病都不再發生。
  - venv 改用 `app.config.json` 的 `python`，null 時沿 PATH 找。
  - `update`、`test` 與 `doc` 交給 subagent 依序跑；`package*.json` 與 `node_modules/` 都刪掉。

## 4. 要做的

- ✅ Step 1 - 做 spike：試 imp-app 接手現有的 DodoCtl 與用 vibe 重做兩條路，決定怎麼交接；見 spike 261213.2，接手可行，不必重做。
- ✅ Step 2 - 把 imp-dodo-ctl 的 `server/` 搬到 `apps/DodoCtl`，`references/` 的 4 份文件搬到它的 `docs/`，`build_app.py` 搬到它的 `build/`；加一份本 repo 試跑用的 `app.config.json`。
- ✅ Step 3 - 以 imp-app 對 `apps/DodoCtl` 跑 `reverse`，參考搬來的舊文件；run 261213.1，所有檢查 PASS，4.6 記了 12 個 defect。
- ✅ Step 4 - 以 imp-app 跑 `update`：`app.js` 改用 `http`，拿掉 `package.json`；加 `/healthz`、`start.cmd`、`README.txt` 與 unit tests；venv 的位置改成 `app.config.json` 的值；然後跑 `test` 與 `doc`。
- ✅ Step 5 - `build_app.py` 改成不需要 `npm install`、從 `apps/DodoCtl` 組裝；imp-dodo-ctl 搬到 `skill-groups/archived`；CHANGES.md 寫一則給三個 Forge。

## 5. 驗證

- 以 imp-app 組裝 DodoCtl，頁面列出 dodo 的 task，Run 與前置檢查照舊。
  - 結果：Step 4 的 `test` 27 個 unit test 通過，瀏覽器走到 Blocked、Run anyway、Pass 等狀態；Step 5 以舊式的 `dodoCtl` 區塊組裝到暫時的 workspace，`/healthz` 找到 `.venv` 的 doit，`hello` 跑出 Pass。
- common skill group 不再有 imp-dodo-ctl，`locate.py imp-dodo-ctl` 找到 archived 的那一份。
  - 結果：imp-dodo-ctl 在 `skill-groups/archived/skills/`；`locate.py` 回 rule 7，找不到它，因為 archived 不在 `skillGroups`，這正是封存的意思。

## 6. 知識

### 適合寫成新 topic

#### 把一個專屬 skill 的 app 交給 imp-app

- 做法：
  - 先做 spike，看 app 與 imp-app 的 fixed shape 差多少；差的若只是相依套件或檔名，就接手，不重做。
  - 把程式搬到一個 app dir；imp-app 的 `gate.py` 把它當成 adopted，依序跑 `reverse`、`update`、`test` 與 `doc`。
  - 舊文件放進 `docs/` 當 `reverse` 的參考，保留程式看不出的決定，例如為什麼、代價與 guard。
  - 組裝到各 workspace 的程式放在 app dir 的 `build/`，不放 `scripts/`：imp-app 把 `scripts/` 當成只用標準函式庫的 Python kernel，deploy 也會帶走它。
  - 設定的 key 改名時，組裝程式照收舊名，各 workspace 就不必一起改。
- 注意：
  - `reverse` 會先跑 template 檢查；共用的參考檔改過而 template 沒跟上，就在寫任何文件前停下。
  - `reverse` 要讀正在跑的頁面，所以換掉相依套件之前要先裝好它。
- 來源：
  - [[Task 252]]、[[Task 253]] 與 spike 261213.2。

### 適合併進現有 topic

—

### 不算知識

- DodoCtl 自己的設計與 defect，見 `apps/DodoCtl/docs/DodoCtl-RSDC.md`。

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task 與 spike
  - [[Task 222]] 開始做時，使用者說應該用 imp-app 取代 imp-dodo-ctl；開本 task，Task 222 取消。
  - spike 261213.2：Express 換成標準函式庫也照舊；`gate.py` 允許 adopted 的 app dir 先 `reverse`。
- 搬移與 reverse
  - 程式、文件與 `build_app.py` 搬到 `apps/DodoCtl`；`build_app.py` 放 `build/`，不放 `scripts/`。
  - `reverse` 先停在 template 檢查，由 [[Task 253]] 修好，再由 subagent 跑完。
- update、test 與 doc
  - subagent 換掉 Express，加 `/healthz`、`start.cmd`、`README.txt` 與 27 個 unit test；`serverPort` 改名 `port`，加 `python`。
  - 自己驗證 unit test、RSDC、parity，與掛在路徑前綴下的 `createApp`。
- build_app.py 與封存
  - `build_app.py` 照收舊的 `dodoCtl` 區塊；以舊式的區塊組裝試跑出 Pass。
  - imp-dodo-ctl 搬到 archived；recheck-skills 與 checking-criteria 跟著改；CHANGES.md 寫一則。
- 結案
  - 問了兩輪 5 題，都選建議；停掉 Structurizr local。

#### 當天成果

- 狀態：完成——DodoCtl 在 `apps/DodoCtl` 由 imp-app 維護，只用 Node 與 Python 的標準函式庫；`build_app.py` 照收 Forge 舊的 `dodoCtl` 區塊；imp-dodo-ctl 已封存，CHANGES.md 告訴三個 Forge 怎麼改。
- commit：6efbc08c、8c3a2e91、9fe73e01、ba3c3d93、dac40a7f、f105f4ec，與結案的 commit。

### 2026-12-19

#### 當天摘要

- 改號
  - [[pull-gestalt]] 拿進 `countdell` 的快照 `3d13a25`，它也開了 [[Task 233]]（task 的「不算知識」也每件事一個 `####` section），號碼和本 task 撞號。
  - 本 task 從 Task 233 改成 Task 252：檔名、標題、摘要表、CHANGES.md 與其他檔的連結都改了；commit 訊息的 `task 233:` 不改。
  - 改號前 `m1` 的歷史在 `archive/m1-261219-pull`，上面的 commit hash 在那裡找得到。

#### 當天成果

- 狀態：完成，只改了號碼。

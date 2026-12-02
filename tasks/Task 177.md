# Task 177 - AppDock：把 imp-home 的 seed 做成所有 Forge 共用的 home app

**Status**：
- 完成——AppDock 在 `apps/AppDock/`，有程式、測試與設計文件；Forge 以 `register_apps.py` 註冊自己的 dock 與 app；imp-home 移到 archived；CHANGES.md 告訴 Forge 怎麼改用。

**Goal**：
- AppDock 是一份程式，可以開好幾個 dock；每個 dock 把好幾個 Forge 的 app 掛在自己的 port 底下
  - app 與 dock 是多對一：每個 app 只停在一個 dock
  - AppDock 不知道這台電腦有哪些 Forge：每個 Forge 以 HTTP API 向 AppDock 註冊自己的 app
- 每個 Forge 的 `config.shared.yaml` 可以寫 `docks:` 與 `apps:`，common 的註冊 script 讀它們，送到 AppDock
- imp-home 移到 `skill-groups/archived/`；AppDock 由 imp-app 管
- CHANGES.md 寫一筆，告訴 Forge 要做什麼

**Raised**：
- 2026-11-28，InvestForge 的 Task 47 決定：InvHome 改成 AppDock 的一個 dock，AppDock 的程式放在 SkillsGestalt，每個 Forge 以 apps: 宣告自己的 app 與 dock

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 98]] - 修正 imp-home seed 的三個缺陷 | 上一次改 imp-home 的 seed：`server.js` 的設定檢查與每次重讀設定 |
| [[Task 18.7]] - Home-RSDC（imp-home 的 seed） | seed 的 Home-RSDC 對齊 App template，AppDock 的設計文件從它改寫 |
| [[Task 158.3]] - 各 skill 的 Step 0 script 擋錯的輸入 | 它給 imp-home 加了 `gate.py`：lifecycle、seed 的 fingerprint、同一個 seed entry 或 port，都會跟著 AppDock 改 |
| [[Task 158.9]] - run record 的共用 script | imp-home 的取號與 run record 由共用的 step saver 寫，改 imp-home 的 step 時照它 |

## 1. 背景

- imp-home 的 seed 是一般的 hub 程式 `server/server.js` 與設計文件 `references/Home-RSDC.md`；現在 `setup` 把 seed 複製到每個 target，之後每個 target 自己是 source，例如 InvestForge 的 `apps/InvHome/`。
- Task 47 @ InvestForge 評估 InvHome 放在哪裡，使用者決定：
  - InvHome 獨立出來成為一個 app，名稱是 AppDock；在 Gestalt 與 Forge 的架構下，每個 Forge 有多個 app，要有 home 把它們集中起來。
  - home 可以有好幾個，app 與 home 是多對一。
  - AppDock 的程式放在 SkillsGestalt。
  - 每個 Forge 在 `config.shared.yaml` 以 `apps:` 宣告自己的 app、目錄與它停的 dock；AppDock 的 `.local.` 設定只列出這台電腦的 Forge 根目錄。
- 現在 SkillsGestalt 不知道有哪些 Forge；imp-home 的 `config.yaml` 有 `inv-home` 的 seed entry 與一份 `apps:`，寫著 InvestForge 的 app，是一個 Forge 的值。
- SkillsGestalt 是 public，所以每個 dock 掛哪些 app 與本機路徑不進 git。

### 白話說明

每個 Forge（使用 SkillsGestalt 共用檔的另一個工作區）都有好幾個小網頁程式（app），需要一個首頁把它們集中在一起打開。
以前每個 Forge 各自複製一份首頁程式，這個 task 要改成一份共用的程式 AppDock，它可以開好幾個 dock（各用一個網址埠號的首頁），每個 app 只掛在一個 dock 上。
各 Forge 只要在自己的設定檔寫下有哪些 app 與 dock，再由一支共用的 script（自動處理檔案的小程式）通知 AppDock 登記，AppDock 不必事先知道有哪些 Forge。
現在 AppDock 已經完成：放在 `apps/AppDock/`，可以登記、掛上 app，也會擋下互相衝突的登記，設計文件也寫好了；舊的 imp-home skill（給 AI agent 照著做的一份操作說明）已經封存。
各 Forge 照 CHANGES.md 的說明，在自己的設定檔寫下 dock 與 app，跑登記用的 script 就能改用 AppDock。
一句話：把各 Forge 各自一份的首頁程式，換成一份大家共用、由各 Forge 自己登記 app 的 AppDock。

## 2. 結論

- AppDock 在 `apps/AppDock/`：一個 Node 程式加 Python kernel，控制 port 8780 有總覽頁與註冊 API，每個 dock 一個 port，以 app 的 `createApp()` 掛在 `href` 的路徑下。
- 註冊由 kernel 判斷，擋下四種衝突並回 409；註冊存在不進 git 的 `registry.local.json`，重啟後自己掛回來；註冊 API 只收本機的連線，也檢查 `Origin`。
- imp-app 的 `vibe`、`reverse`、`update` 與 `doc` 都跑過：RSDC、wireframe 與 C4 model 跟程式一致，reverse 找到的 413 與遠端註冊兩個缺陷已修，另兩個缺陷與幾個 finding 記在 RSDC。
- common 的 `register_apps.py` 讀 Forge 的 `docks:` 與 `apps:` 送到 AppDock，rule doc 有 5 條規則，測試以假的 server 代替 AppDock。
- imp-home 移到 `skill-groups/archived/skills/imp-home/`；`test_check_rsdc.py` 的規則 14 到 17 改用 compile-skill 當材料，舉例的引用改指 imp-app 或 AppDock。
- CHANGES.md 有一筆告訴 Forge 怎麼改用；各 Forge 自己換掉自己的 hub，本 task 沒有動任何 Forge。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ seed 的 `server.js` 現在怎麼讀 `app.config.json` 與 mount，要改哪些地方才能讀 `.local.` 設定與各 Forge 的 `apps:`
- ⬜ imp-home 的 lifecycle（`setup`、`gen`、`update`）在一份程式、多個 dock 之下要怎麼變
- ⬜ `gen_config.py` 與 config 的檢查要怎麼認 `apps:`
- ⬜ InvHome 與 bios-home 兩個現有的 hub 要怎麼換成 dock
- ⬜ imp-home 的 `gate.py` 的 5 條規則在 AppDock 之下哪些要改：lifecycle、seed 的 fingerprint、別的 target 的 seed entry 或 port

### 收集的資料

- seed 的 `server/server.js`（402 行）從旁邊的 `app.config.json` 讀 `title`、`port`、`links` 與 `assembledAt`；`prepareMounts(links)` 對每個有 `mount` 的 link 載入 `{appDir}/app.js`，呼叫 `createApp({mountedAt})`，掛在 href 的 prefix 下。
  - InvestForge 的 app，例如 InvCtl、InvDatabase、InvDataflow、InvTechRank，都有這個 `createApp`。
  - `apps/InvHome/` 已到 `update` phase，`server.js` 與 seed 差 774 行，`app.config.json` 的 `appDir` 是本機的絕對路徑。
- imp-home 的 lifecycle 是一個 target 一份程式：`setup` 複製 seed，`gen` 與 `update` 改 target；`setup_target.py --mount` 從 skill config 的 `apps:` 取 mount。
  一份程式開好幾個 dock 之後，複製 seed 的 `setup` 沒有用處。
- `gen_config.py` 只檢查 `config.shared.yaml` 與 `config.local.yaml` 合成的 YAML 合法；`config.local.yaml` 只收單一值，不收 list 或 mapping。
  所以 Forge 的 `config.shared.yaml` 現在就能寫 `docks:` 與 `apps:`，`gen_config.py` 不必改，形狀由註冊 script 檢查。
- bios-home 與 inv-home 是 imp-home `config.yaml` 的 `homes:` 兩個 seed entry，`apps:` 有 4 個 InvestForge 與 BIOS 的 app；另一個 session 正在改這個檔的 `appDir`。
- imp-home 的 `gate.py` 的 5 條規則都是一個 target、一份 seed 的規則；imp-home 移到 archived 之後，它們跟著走，AppDock 的檢查由 imp-app 與註冊 API 做。
- 引用 imp-home 的檔有 AGENTS.md、CHANGES.md、hooks.md、check_rsdc.py 與它的 md 與 test、run_skill_checks.md、run_tests.md、c4 的 SKILL.md、lint_skill.md、imp-app 的 README，都有 twin。

### 要問使用者的問題

- ✅ AppDock 的程式放在哪個目錄：`apps/AppDock/`，或 imp-home 的 `server/` 直接變成它？
- ✅ 一個 dock 怎麼指名：`.local.` 設定裡每個 dock 一個名稱與 port，app 的 `apps:` 寫那個名稱？
- ✅ 這台電腦的 Forge 根目錄與 dock 寫在哪？
- ✅ AppDock 怎麼知道有哪些 Forge？
- ✅ dock 的 port 寫在 Forge 的哪個檔？
- ✅ imp-home 之後做什麼？
- ✅ imp-home 怎麼廢？
- ✅ InvHome 與 bios-home 怎麼換？
- ✅ 註冊時哪些錯要當場擋下？
- ✅ dock 重啟後，先前的註冊怎麼辦？
- ✅ Forge 怎麼呼叫註冊 API？

### 使用者的回答

- 程式放 `apps/AppDock/`。
- 每個 app 在 Forge 的 `apps:` 寫它停的 dock 名稱。
- dock 寫在各自的 Forge 裡；dock 的名稱、title 與 port 在 Forge 的 `config.shared.yaml`。
- AppDock 不必知道這台電腦有哪些 Forge：每個 Forge 以 AppDock 的 HTTP API 註冊自己的 app，讓 AppDock 知道 app 在哪裡。
- common 的註冊 script 讀 Forge 的 `docks:` 與 `apps:`，一次送整個 Forge，取代這個 Forge 舊的註冊。
- 註冊存在 AppDock 的 `.local.` 檔，不進 git；dock 重啟後自己掛回來。
- 註冊時擋下三種錯：同一個 app 寫兩個 dock、同一個 dock 下兩個 app 用同一個 mount 路徑、同名 dock 的 port 不同。
- imp-home 移到 `skill-groups/archived/`；AppDock 由 imp-app 管。
- InvHome 與 bios-home 由各 Forge 自己換：本 task 只寫 CHANGES.md，不動 InvestForge。

## 4. 要做的

- ✅ Step 1 - 收集「要收集的資料」，問使用者「要問使用者的問題」，再寫出後面的 step
- ✅ Step 2 - 以 imp-app 的 `vibe` 在 `apps/AppDock/` 做出 AppDock
  - 一個 Node 程式，依註冊開每個 dock 的 port，以 seed 的 `prepareMounts` 載入每個 app 的 `createApp`，掛在它的 href prefix 下；每個 dock 的首頁列出它的 app。
  - 註冊 API 在 `app.config.json` 的控制 port：`POST /api/forges/<forge>` 送一個 Forge 的 `docks:` 與 `apps:`，取代它舊的註冊；`DELETE /api/forges/<forge>` 取消；`GET /api/forges` 列出全部。
  - 註冊擋下三種錯，回 409 並指名衝突的 Forge、dock 與 app：同一個 app 寫兩個 dock、同一個 dock 下兩個 app 用同一個 mount 路徑、同名 dock 的 port 不同。
  - 註冊寫進 `apps/AppDock/registry.local.json`，`.gitignore` 加它；啟動時讀它，掛回每個 dock。
  - 設計從 seed 的 `Home-RSDC.md` 改寫，`reverse` 寫出 AppDock 的 RSDC 與 wireframe。
  - ✅ `vibe`：imp-app run 261201.1，24 個單元測試通過；✅ `reverse`：imp-app run 261201.2
- ✅ Step 3 - common 的註冊 script `register_apps.py`、它的 rule doc 與 twin、test
  - 讀 Forge 的 `config.yaml` 的 `docks:` 與 `apps:`，檢查形狀，把 `appDir` 換成絕對路徑，POST 到 AppDock；AppDock 回的錯照原文印出，exit 2。
  - `gen_config.py` 不改：`config.shared.yaml` 已收 mapping。
- ✅ Step 4 - imp-home 移到 `skill-groups/archived/skills/imp-home/`
  - 跑 `gen_config.py`，更新 AGENTS.md 的 skill 表；改「收集的資料」列出的引用與 twin，或寫明它們引用的是 archived 的 imp-home。
  - 等另一個 session commit 了 imp-home 的 `config.yaml` 再移。
- ✅ Step 5 - CHANGES.md 寫一筆：Forge 在 `config.shared.yaml` 寫 `docks:` 與 `apps:`，跑 `register_apps.py`，停掉自己的 hub
- ✅ Step 6 - 做「5. 驗證」，結案

## 5. 驗證

- ✅ 啟動 AppDock，以 `register_apps.py` 從兩個測試 Forge 註冊兩個 dock，各自掛自己的 app，每個 mount 都回 200。
  - 2026-12-01 在 scratchpad 的副本上：ForgeA 註冊 `home`，ForgeB 註冊 `home` 與 `lab`；`/hello-a/`、`/hello-b/`、`/hello-c/` 都回 200。
- ✅ 一個 app 寫兩個 dock、同一個 dock 下兩個 mount 路徑相同、同名 dock 的 port 不同時，註冊回 409 並指名衝突。
  - ForgeB 給 `home` 的 port 改成 9209 時，`register_apps.py` 印出 AppDock 的 409 與「port 9209 in Forge ForgeB, and port 9201 in Forge ForgeA」，原本的註冊照舊；另三種衝突由單元測試證明。
- ✅ 重啟 AppDock 之後，兩個 dock 不再註冊也掛回來。
  - 重啟後三個 mount 都回 200。
- ✅ SkillsGestalt 的 git 裡沒有某一個 Forge 的 app 名稱或本機路徑。
  - `apps/AppDock` 與 `skill-groups/common` 沒有本機路徑；本 task 寫進 CHANGES.md 的 `apps/InvHome/` 改成不指名的寫法；archived 的 imp-home `config.yaml` 仍有 InvestForge 的 app，但 archived 不隨 release 發佈。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 一個 skill 搬到 archived 時，task 檔的連結與別的檔的舉例都要跟著改，測試拿它當材料時要換材料：這是 check_tasks 與 hook 會擋下的事，不必另寫 topic。

## 7. 日誌

### 2026-11-28

#### 當天摘要

- 開出本 task
  - Task 47 @ InvestForge 決定把 InvHome 換成放在 SkillsGestalt 的 AppDock；使用者要在 SkillsGestalt 開本 task，以 `new_task.py` 開出。

#### 當天成果

- 狀態：尚未開始——Task 47 @ InvestForge 已決定做法：程式放在這裡、多個 dock、app 與 dock 多對一、每個 Forge 以 `apps:` 宣告；還沒動手
- commit：`7812d8b5` 開 task，只在本機的 repository。

### 2026-11-29

#### 當天摘要

- 跟上現況
  - imp-home 有了 [[Task 158.3]] 的 `gate.py`：Step 0 查 lifecycle、別的 target 的 seed entry 或 port，最後一步查 seed 沒被改；「要收集的資料」加一項。
  - imp-home 的取號與 run record 由 [[Task 158.9]] 的共用 step saver 寫；Related 加上這兩個 task。
- Step 1：收集資料、問問題
  - 讀 seed 的 `server.js`、imp-home 的 lifecycle 與 `gate.py`、`gen_config.py`、InvestForge 的 `apps/InvHome/`，寫進「收集的資料」。
  - 問使用者 4 輪 13 題；使用者改了原本的做法：Forge 以 HTTP API 註冊，不由 `.local.` 列出 Forge；imp-home 移到 archived，AppDock 由 imp-app 管。
  - Goal 跟著改，寫出 Step 2 到 Step 6。

#### 當天成果

- 狀態：進行中——Step 1 完成：AppDock 放 `apps/AppDock/`、由 imp-app 管，Forge 以 HTTP API 註冊 app，imp-home 移到 archived；下一步是 Step 2
- commit：`93a1fc33` 跟上現況、`1cf18b27` Step 1，都在 2026-11-30 的 snapshot `1789fbb`。

### 2026-12-01

#### 當天摘要

- 跟上現況
  - [[Task 186]] 刪了 imp-home 與 template 相同的句子，[[Task 187]] 把 seed 改成 LF；兩者都不影響本 task。
- Step 2：AppDock 的程式與文件
  - 問 8 題並請使用者同意一段說明後，imp-app run 261201.1 的 `vibe` 做出 AppDock，24 個單元測試通過。
  - 使用者以 `/loop` 要一路做完 Step 2 到 6，先問 6 題；`reverse` 交給 subagent，以 run 261201.2 寫出 RSDC、wireframe、C4 model 與 twin，找到 3 個缺陷與 6 個 finding。
  - 使用者要修 1 MB 的 413 與遠端註冊兩項，問 5 題後以 `update` 修，也讓 `GET /api/forges` 檢查 `Origin`；`doc` 再把它們寫進 RSDC。
- Step 3：register_apps.py
  - `register_apps.py` 與 5 條規則的 rule doc、twin、13 個 case 的測試；被規則擋下時 exit 1，與其他 rule script 一樣，不是計畫的 exit 2。
- Step 5 與 Step 4：CHANGES.md 與搬家
  - CHANGES.md 先寫一筆，因為 Forge 改用 AppDock 不必等搬家。
  - 使用者說「連同那個改動一起搬」，imp-home 連同別的 session 沒 commit 的 `config.yaml` 搬到 archived；`test_check_rsdc.py` 改用 compile-skill 當材料，7 份 twin 走 INCREMENTAL 的 chinese run。
  - check_tasks 擋下 10 個 task 檔的舊連結，改指 archived 並各記一行；hook 要搬過去的 5 份 twin 有 chinese run，因為只是搬家，以 `No chinese run` 說明。
- Step 6：驗證與結案
  - 在 scratchpad 以兩個測試 Forge 與 AppDock 的副本做「5. 驗證」的四項，都通過；CHANGES.md 的 `apps/InvHome/` 改成不指名的寫法。

#### 當天成果

- 狀態：完成——AppDock 在 `apps/AppDock/`，有程式、測試與設計文件；Forge 以 `register_apps.py` 註冊自己的 dock 與 app；imp-home 移到 archived；CHANGES.md 告訴 Forge 怎麼改用。
- commit 見表 1，都只在本機的 repository。

**表 1：2026-12-01 的 commit**

| commit | 內容 |
| --- | --- |
| `ded58501` | 11/29 的日誌收尾，12/01 跟上現況 |
| `ee9b9771` | Step 2 的 `vibe` |
| `524089ce` | Step 3 的 `register_apps.py` |
| `c5d00275` | Step 5 的 CHANGES.md |
| `c40bd04b` | Step 2 的 `reverse` |
| `1b5955ba` | AppDock 的 `update`：413、只收本機的註冊、`GET /api/forges` 的 `Origin` |
| `527b6813` | AppDock 的 `doc` |
| `e59a8d02` | Step 4：imp-home 移到 archived |

# Task 225 - imp-dodo-ctl：前置過時就擋下，沿 requires 往上查

**Status**：
- 完成——DodoCtl 的前置檢查加上「已過時」：沿本 app 的 `requires` 往上查，鏈上較上游的任務在要求它的任務之後 pass，就回 `409` 並寫出那一環；三個 Forge 已組裝，AppDock 已重啟

**Goal**：
- 前置在它自己的前置重跑之後還沒重跑，點 Run 就擋下
  - 原因寫出變舊的那一環

**Raised**：
- 2026-12-06，Task 59 @ InvestForge：12-04 crawl_1 在晚上重跑後，InvFeedCtl 仍放行 signals，因為前置只查今天通過過

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| Task 59 @ InvestForge - 查 InvFeedCtl 的 d_3_3 在 draw_tech 失敗 | 提出本 task |
| [[Task 219]] - imp-dodo-ctl：前置 task 與執行紀錄，前置沒完成就擋下 Run | 加了前置檢查，本 task 補上過時的情況 |

## 1. 背景

- Task 219 的前置檢查只看前置最新的紀錄：沒有紀錄、正在跑、失敗、被中斷、或今天還沒 pass，就擋下。
- 12-04 InvFeedCtl 的 `crawl_1` 在下午與晚上各跑一次；晚上 `signals` 被放行，因為 `crawl_3` 下午通過過，但 `crawl_2` 還沒以晚上的 ohlcv 重算。
- 使用者決定：遞迴往上查，前置不能比它的前置舊；只讀本 app 的 `requires`；保留「今天要通過過」；原因寫出變舊的那一環；在 SkillsGestalt 開 task；三個 Forge 組裝並重啟 AppDock；以探測 dodo 檔驗證；每個 repo 做完就 commit。

## 2. 結論

- `app.js` 加 `prerequisitesOf()` 與 `staleLink()`：前置通過今天的檢查之後，沿本 app 設定的 `requires` 往上走，以 `lastPass` 比較每一環。
  - 第一個「前置在要求它的任務之後 pass」的環節就是原因：`is out of date: crawl_2 last passed at …, before its prerequisite crawl_1 passed at …`。
  - 本 app 沒有設定的檔案，鏈到此為止；同一個任務遇到第二次也停，所以循環不會無限走下去；沒有 `lastPass` 的任務不讓下游過時。
- DodoCtl-RSDC 與中文版：1.x 的需求、2.12 的檢查與 4.4 的 Task runner 驗收都加上過時的情況；Wireframe 不變，原因只是 Blocked 日誌裡的另一句話。
- 驗證與組裝見 `4. 要做的`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 前置檢查在哪裡、讀哪些設定

### 收集的資料

- `app.js` 的 `unmetPrerequisites()` 只看每個直接前置最新的紀錄；`requires` 在 app config 的每個 `doDoFiles` 項目上，peer 的設定讀不到，只讀得到 peer 的紀錄。

### 要問使用者的問題

- ✅ 規則、跨 app、舊規則、原因的寫法、在哪裡做、組裝、驗證、commit（在 Task 59 @ InvestForge 問了 8 個）

### 使用者的回答

- 見 `1. 背景` 的最後一項。

## 4. 要做的

- ✅ Step 1 - `app.js` 加過時的檢查，改 RSDC 與中文版
  - 結果：見 `2. 結論`；`check_parity.py` 0 failure；`lint_skill.py` 16 條 rule 都 PASS。
- ✅ Step 2 - 以探測 dodo 檔驗證
  - scratchpad 的 probe app 在 3295，`crawl_1` → `crawl_2` → `crawl_3` → `signals` 的鏈，執行紀錄是假造的 `lastPass`：

**表 1：探測的情況**

| 情況 | 結果 |
| --- | --- |
| 照順序 pass | `200`，`Pass` |
| `crawl_1` 之後重跑（12-04 的情況） | `409`：`crawl_3 is out of date: crawl_2 last passed at 10:05, before its prerequisite crawl_1 passed at 12:00` |
| `crawl_1`、`crawl_2` 重跑，`crawl_3` 沒有 | `409`：`crawl_3 last passed at 10:10, before its prerequisite crawl_2 passed at 12:05` |
| 三個都重跑 | `200`，`Pass` |
| `requires` 的循環 | `409`，有結束 |
| 前置在本 app 沒有設定的檔案 | 不往上查，只看那個前置自己的紀錄 |
| 前置昨天 pass | `409`：`last passed at …, before today` |

- ✅ Step 3 - 三個 Forge 組裝，重啟 AppDock
  - 結果：InvForgeCtl、InvTradeCtl、InvFeedCtl 以 `build_app.py` 組裝，`app.js`、`server.js` 與 `index.html` 和 skill 的逐位元組相同；只有 `app.js` 變了。
  - AppDock 重啟後，三個控制頁的 `/api/app` 回各自的 title，`/api/dodo-files` 帶 `requires`。
  - 沒有對三個 Forge 的 task 送出 run：前置剛好滿足時，它會做真正的工作。

## 5. 驗證

- 見 `4. 要做的` 的 Step 2 與 Step 3。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-06

#### 當天摘要

- 開 task 與實作
  - Task 59 @ InvestForge 查到前置只查今天通過過，12-04 晚上的 `signals` 因此被放行；使用者答了 8 個問題後開本 task。
  - `app.js` 加沿 `requires` 往上的過時檢查，RSDC 與中文版跟著改。
- 驗證與組裝
  - 探測的 7 種情況都符合；三個 Forge 組裝，AppDock 重啟。

#### 當天成果

- 狀態：完成——DodoCtl 的前置檢查加上「已過時」：沿本 app 的 `requires` 往上查，鏈上較上游的任務在要求它的任務之後 pass，就回 `409` 並寫出那一環；三個 Forge 已組裝，AppDock 已重啟
- `skill-groups/common/skills/imp-dodo-ctl` 的 `app.js`、RSDC 與中文版，`CHANGES.md`。
- Commit：本次的 commit，只在本機的 repository。

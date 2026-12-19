# Task 254 - 建立排程工作：使用者閒置、額度夠時自動跑 recheck-skills

**Status**：
- 完成——排程 `recheck-skills-idle` 每天 02:01 在使用者閒置、額度夠時跑 [[recheck-skills]]；兩種情況都驗過，手動的 `recheck-skills-now` 驗完後刪掉。

**Goal**：
- 用桌面 app 的排程工作，每天凌晨醒來一次；使用者閒置、額度也夠時，照 [[recheck-skills]] 查一批 3 個 skill。
  - 只更新儀表板、指紋與執行紀錄，不 commit，等使用者回來審過再 commit。
  - 上一次的結果還沒 commit 時，什麼都不做。

**Raised**：
- 2026-12-13，[[Task 54]] 建立 [[recheck-skills]] 時，使用者決定排程另開 task，等手動跑過幾次再做。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 它建立 [[recheck-skills]]，也記下閒置與額度的條件；本 task 只建排程。 |

## 1. 背景

- [[recheck-skills]] 一批查 3 個 skill，每個 skill 的 check-skill 大約 5 到 10 分鐘，用量也大，所以想在使用者不在時跑。
- [[Task 54]] 時使用者已決定：
  - 閒置：所有 session 都沒在跑，而且最後活動超過 30 分鐘。
  - 額度：5 小時用量 < 50%，而且每週用量 < 70%；不符合就直接結束。
  - 結果：不 commit，等使用者回來審過再 commit。
- Claude 桌面 app 有排程工作，可以定時開一個新 session；app 要開著才會跑。
  - `get_usage` 給用量，`list_sessions` 的狀態與 `lastActivityAt` 給閒置的依據；見 [[Task 54]] 的知識。

### 白話說明

本 task 要讓電腦在使用者不在時，自動做 [[recheck-skills]] 這件例行工作（用 check-skill 重查過時的 skill）。
做法是設一個排程（定時自己啟動的工作），醒來後先看使用者有沒有在用、用量還夠不夠，都可以才查一小批。
查完只留下結果，不存成正式版本，等使用者回來看過再決定。
目前尚未開始，要先手動跑幾次 recheck-skills，確認一批的時間與用量。
一句話：設一個排程，在使用者閒置、額度夠時自動查一小批過時的 skill。

## 2. 結論

- 排程用桌面 app 的排程工作 `recheck-skills-idle`：每天 02:01 醒來，Auto 模式，prompt 存在 `~/.claude/scheduled-tasks/recheck-skills-idle/SKILL.md`。
  - 它先做三個檢查：其他 session 都閒置超過 30 分鐘、額度夠、上一次的結果已 commit；有一個不符合就結束，什麼都不改。
  - 都符合時照 [[recheck-skills]] 查一批 3 個，不 commit，執行紀錄標明「未 commit」。
- 兩種情況都驗過：條件不符合的試跑停在閒置檢查；手動的 `recheck-skills-now`（不做閒置檢查）查完一批 3 個，沒有 commit。
- 漏洞：不做閒置檢查的手動排程，同時按兩次 Run now 會跑兩次，互相蓋掉 `dashboard/skills.md`；「上一次未 commit」只在開始時看一次，擋不住。
  - `recheck-skills-idle` 不會這樣，因為閒置檢查看得到另一個在跑的 session；以後再建手動版，要先檢查有沒有另一個 recheck-skills 在跑。
- 使用者決定刪掉 `recheck-skills-now` 與它的兩個 session；Mac 晚上要保持清醒，app 要開著，排程才會真的跑。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⊘ 手動跑 [[recheck-skills]] 滿 3 次，記下每一批的時間與用量：使用者改成現在開始，不等。
- ⬜ 排程工作的設定方式，以及 session 怎麼讀 `get_usage` 與 `list_sessions`。

### 收集的資料

- `create_scheduled_task`：排程存在 `~/.claude/scheduled-tasks/<taskId>/SKILL.md`，cron 用本地時間；app 開著、電腦醒著才會跑，錯過的那次延到 app 下次開啟。
  - 每次執行都是全新的 session，所以 prompt 要寫齊所有的規則。
  - 建立它的 session 是 Auto 模式時，排程也存成 Auto 模式。
  - `run_scheduled_task` 立刻執行一次，`list_task_runs` 列出執行過的 session 與跳過的紀錄。
- `get_usage`：本帳號的方案只給每週的用量（所有模型、Fable），沒有 5 小時的項目。
  - 它也給 Usage credits 的用量；只有方案的額度用完才會花它。
- `list_sessions`：每一列有 `state`、`isRunning` 與 `lastActivityAt`（UTC），不列出呼叫它的 session 自己；所有資料夾的 session 都在內。
- 第 1 次手動執行：build-bundle、asd-ste 與 reformat-md，每個 skill 的 check-skill 跑 5 到 10 分鐘，subagent 各用 16 萬到 27 萬 token。

### 要問使用者的問題

- ✅ 何時開始做；後來改成現在開始。
- ✅ 排程用哪一種機制。
- ✅ 排程多久醒一次。
- ✅ 一批查幾個。
- ✅ 上一次的結果還沒 commit 時怎麼辦。
- ✅ 沒 commit 的結果怎麼讓使用者知道。
- ✅ 何時算完成。
- ✅ 排程幾點醒。
- ✅ 排程的權限模式。
- ✅ 排程用哪個模型。
- ✅ 原本「手動跑滿 3 次」這一項怎麼處理。
- ✅ 閒置與額度的門檻。
- ✅ 這次做到哪。
- ✅ 要不要手動執行一次排程來試。
- ✅ 怎麼 commit。
- ✅ 怎麼做到隨時手動啟動。
- ✅ 手動啟動時保留哪些檢查。
- ✅ 手動啟動時一批查幾個。
- ✅ 手動啟動的結果要不要 commit。
- ✅ 手動那一次算不算 Step 4 的驗證。
- ✅ 手動的排程工作驗完之後留不留。
- ✅ chore 要不要寫進手動啟動。
- ✅ 建好之後誰啟動。
- ✅ 刪什麼、執行中的那一次怎麼辦、結果以哪一次為準、要不要結案。

### 使用者的回答

問了 8 題，都選了建議的答案：

- 何時開始做：[[recheck-skills]] 手動跑滿 3 次再開始；之後使用者改成現在開始，原本那一項改成取消。
- 機制：桌面 app 的排程工作；它在本機開新 session，讀得到工作目錄、`get_usage` 與 `list_sessions`，app 要開著才會跑。
- 頻率：每天凌晨一次。
- 一批：和手動一樣 3 個 skill。
- 上一次的結果還沒 commit：跳過，什麼都不做，結果不會堆起來。
- 通知：只寫進 chore 的執行紀錄，標明「未 commit」。
- 完成：條件不符合與條件符合兩種情況，各有一次實際的紀錄就結案。
- 本次更新：一個 commit。

後來使用者改成現在開始，又問了 8 題，都選了建議的答案：

- 時間：凌晨 2 點，晚上讓 Mac 保持清醒。
- 權限：Auto 模式，因為沒人能按「允許」。
- 模型：不指定，用 app 的預設；check-skill 的 subagent 仍照它的寫法用 `claude-opus-5-5`。
- 門檻：沿用 [[recheck-skills]] 寫的，最後活動超過 30 分鐘、5 小時用量 < 50%、每週用量 < 70%。
- 範圍：這次做 Step 1 到 3，建好排程；Step 4 等實際執行。
- 試跑：建好後立刻手動執行一次；使用者正在用電腦，所以它應判定不閒置而結束。
- commit：每個 step 一個。

之後使用者要 Step 4 能隨時手動啟動，及早驗證排程可不可行，又問了 8 題，都選了建議的答案：

- 做法：另建一個手動的排程工作 `recheck-skills-now`，沒有排定時間；凌晨那個不變。
- 檢查：只拿掉閒置檢查，額度與「上一次未 commit」照做。
- 一批：和排程一樣 3 個。
- commit：不 commit，和排程一樣。
- 驗證：手動那一次條件符合就算驗過，可以結案。
- 保留：驗完之後留著 `recheck-skills-now`。
- chore：寫進 [[recheck-skills]] 的「閒置時自動跑」。
- 啟動：建好之後由 agent 立刻啟動一次；每個 step 一個 commit。

驗證時手動排程同時跑了兩次；之後使用者要刪掉 `recheck-skills（手動）`，又問了 8 題：

- 刪什麼：排程工作 `recheck-skills-now` 與它的兩個 session 都刪。
- 執行中的那一次：讓它跑完再刪。
- Step 4：這次手動執行就算驗過。
- 結果：check-md-deps 以儀表板上的 run 261213.96 為準，兩筆執行紀錄合併後 commit。
- chore：刪掉說明 `recheck-skills-now` 的那一行。
- 同時跑兩次的漏洞：只寫進本 task 的結論。
- 結案：結果 commit 之後結案。
- commit：兩個，一個是結果，一個是 chore 的修改與結案。

## 4. 要做的

- ✅ Step 1 - 確認排程工作的設定方式，以及排程的 session 怎麼讀 `get_usage` 與 `list_sessions`。
- ✅ Step 2 - 在 [[recheck-skills]] 的「閒置時自動跑」補上：每天凌晨、一批 3 個、上一次未 commit 就跳過、執行紀錄標明「未 commit」；`get_usage` 沒有 5 小時的項目時只看每週的用量。
- ✅ Step 3 - 建立排程工作：`recheck-skills-idle`，每天 02:01，Auto 模式，存在 `~/.claude/scheduled-tasks/recheck-skills-idle/SKILL.md`。
- ✅ Step 4 - 等兩種情況各有一次實際的紀錄，驗證後結案。
  - ✅ 條件不符合：試跑在閒置檢查就停了，沒有改任何檔。
  - ✅ 條件符合：用手動的排程工作 `recheck-skills-now` 隨時啟動，不等凌晨；查完一批，執行紀錄標明「未 commit」，沒有 commit。
    - `recheck-skills-now` 沒有排定時間，按 Run now 才跑；它不做閒置檢查，額度與「上一次未 commit」的檢查照做，一批 3 個。
    - 它和 `recheck-skills-idle` 的 prompt 只差閒置檢查，所以它的一次就算驗過；原本驗完之後留著它，後來使用者決定刪掉。
    - 驗證時同時跑了兩次，查完 check-md-deps、check-rsdc 與 explain-findings，沒有 commit；結果由本 task 的 session 合併成一筆後 commit。

## 5. 驗證

- 條件不符合（不閒置、額度不夠，或上一次未 commit）的一次：什麼都沒改。
- 條件符合的一次：儀表板、指紋與執行紀錄更新了，執行紀錄標明「未 commit」，沒有 commit。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task
  - [[Task 54]] 建立 [[recheck-skills]] 時，使用者決定排程另開本 task。
- 更新
  - 問了 8 題：原本手動跑滿 3 次才開始；桌面 app 的排程，每天凌晨，一批 3 個；上一次未 commit 就跳過。
  - 「要做的」改成 4 個 step，驗證改成兩種情況各一次。
- 開始做
  - 使用者改成現在開始，又問了 8 題：凌晨 2 點、Auto 模式、app 預設的模型、門檻不變。
  - Step 1：本帳號的 `get_usage` 沒有 5 小時的項目，只有每週的用量。
  - Step 2：[[recheck-skills]] 的「閒置時自動跑」補上排程的規則，以及在 [[Task 252]] 封存 imp-dodo-ctl 之前跳過它。
  - Step 3：建立 `recheck-skills-idle`；試跑停在閒置檢查，驗過「條件不符合」。
- 改 Step 4
  - 使用者要能隨時手動啟動，又問了 8 題；建立不做閒置檢查的 `recheck-skills-now`。
  - 它同時跑了兩次：一次查完 check-md-deps（run 261213.95）、check-rsdc（261213.97）與 explain-findings（261213.98），另一次查了 check-md-deps（261213.96）就停下；驗過「條件符合」。
  - 期間 [[Task 54]] 的 session 讓 [[recheck-skills]] 執行後建 task，也改了 `recheck-skills-idle` 的 prompt。
- 結案
  - 使用者決定刪掉 `recheck-skills-now` 與它的兩個 session，check-md-deps 以 .96 為準；又問了 8 題。
  - 兩筆執行紀錄合併成一筆後 commit；chore 刪掉說明手動排程的那一行；同時跑兩次的漏洞寫進結論。

#### 當天成果

- 狀態：完成——排程 `recheck-skills-idle` 每天 02:01 在使用者閒置、額度夠時跑 [[recheck-skills]]；兩種情況都驗過，手動的 `recheck-skills-now` 驗完後刪掉。
- commit：`bfb11fad`（更新）、`b39f2dff`（Step 1）、`1e92756b`（Step 2）、`b29763cd`（Step 3）、`d065f525`（改 Step 4）、`7758b125`（第二次執行的結果）。

### 2026-12-19

#### 當天摘要

- 改號
  - [[pull-gestalt]] 拿進 `countdell` 的快照 `3d13a25`，它也開了 [[Task 235]]（把 chore write-task-knowledge 從一個 Forge 搬來，給每個 Forge 用），號碼和本 task 撞號。
  - 本 task 從 Task 235 改成 Task 254：檔名、標題、摘要表、CHANGES.md 與其他檔的連結都改了；commit 訊息的 `task 235:` 不改。
  - 改號前 `m1` 的歷史在 `archive/m1-261219-pull`，上面的 commit hash 在那裡找得到。

#### 當天成果

- 狀態：完成，只改了號碼。

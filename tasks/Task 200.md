# Task 200 - 修正 gen-rsdc-app 在 check-skill run 261201.1 的既有 finding

**Status**：
- 完成——表 1 的 5 項都照使用者的選擇改了，check-skill run 261202.1 沒有再找到它們；新找到的 18 個 entry 由 [[Task 206]] 處理。

**Goal**：
- 表 1 的每一個 finding 都決定改不改，要改的就改。
  - 改 skill 時照它 README 的 When the Skill Is Changed，最後再跑一次 `/check-skill gen-rsdc-app`。

**Raised**：
- 2026-12-01，[[Task 175]] Step 8 的 check-skill run 261201.1 找到，使用者決定每個 skill 另開一個 task。

**Depends on**：
- [[Task 175]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 175]] - 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處 | 它 Step 8 的 check-skill run 261201.1 找到表 1；跟它的修正有關的 finding 由它的 Step 9 修，不在表 1。 |
| [[Task 199]] - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | 共用 script 的問題在那裡。 |
| [[Task 206]] - 修正 gen-rsdc-app 在 check-skill run 261202.1 的 finding | 本 task Step 2 的 run 261202.1 找到另外 18 個 entry，由它處理。 |

## 1. 背景

- 表 1 是 check-skill run 261201.1 的 finding 中，跟 [[Task 175]] 的修正無關、原本就有的部分。
- run record 與 review page 在 `database/` 與 `checkpoints/`，git 不收，只在這台電腦。
- [[Task 175]] 先改同一份 SKILL.md，所以等它結案再做，行號到時要重新確認。

**表 1：既有的 finding**

| # | 位置 | 種類 | Finding |
| --- | --- | --- | --- |
| 1 | `README.md` L4–6、L10–11 | recommendation | header quote 有 5 個 CHANGED：`md-style.md`、`skill-writing.md`、`run-data-rules.md`、`c4/SKILL.md`、`depends_on.py` |
| 2 | `SKILL.md` L84–86 | recommendation | CONFIGURATION 的 structurizr 與 app source 是定義，requirements record 在 L38 已定義過 |
| 3 | `SKILL.md` L30 | recommendation | MD report 放在 DEDICATED TERMINOLOGY，定義和 SKILL template 不同 |
| 4 | `SKILL.md` L341 | recommendation | 交給 `/chinese` 的路徑用反斜線，同一步 L358 已用 `/` |
| 5 | `SKILL.md` L300 | 試跑 | 說 this skill never starts the app，沒說能不能跑 `tests/` 來證明 verification obligation，輸出檔名也沒定 |

### 白話說明

[[Task 175]] 用 check-skill（檢查 skill 的 skill）檢查了 gen-rsdc-app，找到一些跟那個 task 無關、原本就有的問題。
這個 task 逐項決定要不要改、怎麼改，改完再檢查一次。
一句話：修好 gen-rsdc-app 原本就有的 5 個 finding。

## 2. 結論

- 第 1 項：5 個依賴的改動都不影響 gen-rsdc-app，README pair 只重新 record，12 個依賴都是 UNCHANGED。
- 第 2 項：CONFIGURATION 刪了 structurizr、app source 與重複的 requirements record。
- 第 3 項：MD report 搬回 TERMINOLOGY，用 template 的原文。
- 第 4 項：交給 `/chinese` 的路徑改用 `/`。
- 第 5 項：Step 3 寫明這個 skill 也不執行 `tests\`，沒有測試輸出；測試涵蓋的主張標 *not verified*。
- check-skill run 261202.1 另找到 18 個 entry，使用者決定由 [[Task 206]] 處理。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每一項在現在的檔裡是否仍成立，以及可以怎麼改。

### 收集的資料

- 5 項都仍成立；[[Task 175]] 結案之後，SKILL.md 的行號移了，表 1 保留 run 261201.1 時的行號。
- 第 1 項：`depends_on.py check` 仍給同樣的 5 個 CHANGED。
  - 從 archive tag 找出 record 時的版本，讀了差異：md-style 加了 `--skip`；skill-writing 加了 Python 寫檔用 LF 的規則，gen-rsdc-app 沒有 script；run-data-rules 加了 lint 規則的說明；c4/SKILL.md 刪了 template 的句子，Prompt 4 改成 AppDock（[[Task 177]]），export 的方式沒變；depends_on.py 寫檔加 `newline`。
  - 這些改動都不影響 gen-rsdc-app，只要重新 record。
- 第 2 項：**structurizr** 與 **app source** 在各 step 裡都沒用到，`structurizr` 只出現在指令範例；**requirements record** 在 DEDICATED TERMINOLOGY 已有定義。
- 第 3 項：這個 skill 不產生 MD report；check-skill 也不產生，它在 TERMINOLOGY 用 template 的原文；imp-app 沒有這個詞。
- 第 4 項：同一步的指令範例都用 `/`。
- 第 5 項：Step 3 寫 verification obligation 時說 this skill never starts the app；template 的 4.5 表裡，沒證明的列寫 *not verified* 和目前讀過了什麼。

### 要問使用者的問題

- ✅ 表 1 每一項改不改、怎麼改。
- ✅ 改完要做 README 的 When the Skill Is Changed 裡哪些檢查。
- ✅ README-tw.md 的 header quote 怎麼處理。
- ✅ 要怎麼分 step 與 commit。

### 使用者的回答

- 2026-12-02，使用者都選了建議的選項：
  - 第 1 項：內容不改，只對 README.md 與 README-tw.md 的 5 個 link 重新 record。
  - 第 2 項：CONFIGURATION 的三行都刪。
  - 第 3 項：MD report 搬回 TERMINOLOGY，用 template 的原文。
  - 第 4 項：只把交給 `/chinese` 的那一行改成 `/`。
  - 第 5 項：寫清楚這個 skill 也不執行 `tests\`，所以沒有測試輸出；測試涵蓋的主張標 *not verified*，在目前讀過了什麼裡寫出那個測試。
  - 檢查：跑 `run_skill_checks.py` 與 `/check-skill gen-rsdc-app`，不試跑 skill。
  - README-tw.md 直接 record，commit 訊息加 `No chinese run`；SKILL-tw.md 走 chinese run。
  - 分兩個 step，各一個 commit。

## 4. 要做的

- ✅ Step 1 - 改 SKILL.md 與 twin 的第 2 到 5 項，重新 record README pair 的第 1 項，跑 `run_skill_checks.py gen-rsdc-app`。
  - SKILL-tw.md 由 chinese run 261202.9 改，INCREMENTAL，parity 與 verify 0 failure。
  - `run_skill_checks.py`：0 failure，3 個 WARN：parity 的 the app 與 lint 的 2 個本來就有；template pair 沒改，commit 訊息寫 `No change`。
- ✅ Step 2 - 跑 `/check-skill gen-rsdc-app`，確認表 1 改過的 finding 不再出現，寫結論、驗證與知識，結案。
  - run 261202.1 跑六個 check，Step 3 的判斷交給 subagent；表 1 的 5 項都沒有再出現。
  - 它找到 9 個 issue、9 個 recommendation 與 1 個 checker defect，使用者決定另開 [[Task 206]]；Skills Dashboard 已更新。

## 5. 驗證

- ✅ 表 1 每一項都有決定，要改的都已改。
  - 5 項都由使用者選了改法，在 `6ba6a69f` 改好。
- ✅ `/check-skill gen-rsdc-app` 沒有表 1 改過的 finding；`check_tasks.py` 通過。
  - run 261202.1 的 18 個 entry 都不是表 1 的那 5 項：header quote 沒有 CHANGED，CONFIGURATION、MD report、`/chinese` 的路徑與 `tests\` 都沒有 entry。
  - `check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

- check-skill 每次 run 的判斷不同
  - 同一個 skill，run 261201.1 的 Terminology 是 0 個 issue、0 個 recommendation，run 261202.1 是 5 個 issue、1 個 recommendation；多出來的多半是原本就有的句子，不是兩次 run 之間的改動引起的。
  - 所以一次 run 沒找到某類問題，不代表沒有；修完一批 finding 再跑一次，常會找到上一次漏掉的。
  - 來源：[[Task 200]] Step 2，check-skill run 261201.1 與 261202.1。

### 適合併進現有 topic

—

### 不算知識

- 找依賴記錄時的版本：`depends_on.py hash` 算 archive tag 裡各版的指紋，比對 header quote 記的值，就能找出要讀的差異。

## 7. 日誌

### 2026-12-01

#### 當天摘要

- 開 task
  - [[Task 175]] Step 8 的試跑與 check-skill 找到表 1 的問題，使用者決定另開本 task。

#### 當天成果

- 狀態：尚未開始——表 1 列了 5 個 finding，還沒有收集資料。
- 表 1 列出 5 個既有的 finding。

### 2026-12-02

#### 當天摘要

- Step 1：收集資料、問問題並改表 1 的 5 項
  - 從 archive tag 找出 header quote 記錄時的版本，讀了 5 個依賴的差異，都不影響 skill，只重新 record。
  - 問使用者 8 題，都選建議的選項；SKILL pair 由 chinese run 261202.9 改，`run_skill_checks.py` 0 failure。
- Step 2：check-skill 與結案
  - check-skill run 261202.1 跑六個 check，表 1 的 5 項都沒有再出現。
  - 它另找到 18 個 entry 與 1 個 checker defect；問使用者 5 題後另開 [[Task 206]]，本 task 結案。

#### 當天成果

- 狀態：完成——表 1 的 5 項都照使用者的選擇改了，check-skill run 261202.1 沒有再找到它們；新找到的 18 個 entry 由 [[Task 206]] 處理。
- commit：`6ba6a69f` Step 1；Step 2 與結案在本日最後一個 commit。

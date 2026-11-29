# Task 169 - 檢討 run record 的欄位，每一步的時間拿掉或由 script 記

**Status**：
- 完成——run record 的欄位是 `skill`、`run`、`prompts`、`result`、`stopped_at` 與 `end`，不記每個 step 的時間；規則、template、script 與 19 個 skill 已照它改，CHANGES.md 告訴 Forge。

**Goal**：
- [run-data-rules.md](../skill-groups/common/rules/run-data-rules.md) 的 run record 只留有人或 script 讀的欄位。
- 每一步的 `time.begin` 與 `time.end` 決定拿掉，或改由 script 從時鐘記下，不再由 agent 自己寫或估。
- common 裡寫 run record 的 skill 跟著改；改了規則，[CHANGES.md](../skill-groups/common/CHANGES.md) 記一則給 Forge。

**Raised**：
- 2026-11-26，[[Task 167]] 收集資料時，chinese 的 run record 時間難以逐步量（Z3）；使用者問有 subagent 時 run record 還有沒有意義、會不會多花 token，決定另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 167]] - 釐清 imp-app run 261126.1 記下的 18 個不清楚之處 | 它的 Z3（chinese 的 run record 時間）移到本 task。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | MD report 的 `Run record` 欄位指向 run record；兩邊都改 run-data-rules.md 時錯開。 |
| [[Task 158.2]] - scan_skill.py 加檢查，去掉重述與重複的規則 | 它拿掉 8 個 skill 的 MUST FOLLOW 裡重述 run-data-rules.md 的條文，`lint_skill.py` 的 rule 14 擋重述；本 task 改欄位時，rule 14 的字詞清單跟著改。 |
| [[Task 163]] - 把 gen-imp-app 移到 archived | gen-imp-app 不再是 common 的 skill，範圍從 20 個 skill 變成 19 個。 |

## 1. 背景

- run-data-rules.md 的規則：
  - Step 0 從 `database\skill-runs\{skill}\` 找出當天最大的 `{N}` 加 1，並立刻寫 run record，所以兩個 run 不會拿到同一個號碼。
  - 每一步在 run record 加一項，有 `title`、`model` 與 `time`；118–134 行要求每一步開始與結束時讀系統時鐘，不能用估的時間。
  - 各 skill 的 MUST FOLLOW 不再重述這些規則，只留 Obey run-data-rules.md 那一行；`lint_skill.py` 的 rule 14 在重述時報 FAIL。
  - 每一步也重寫 `stopped_at`，所以中斷的 run 看得出停在哪一步。
- 有人或 script 讀的：
  - Run Number：Working Dir、handoff file 與 MD report 靠它對上。
  - `stopped_at` 與 `result`：`run step N` 從那裡接著跑。
  - `prompt` 與 `model`：事後查那一次的指令與 AI model；用 subagent 時，主 session 只看得到摘要，這是少數留下的痕跡。
  - imp-app 的 `resolve_session.py` 讀這個目錄，asd-ste 的 `save_step.py` 寫它。
- 沒有人讀的：每一步的 `begin`、`end` 與 `taken`，沒有任何 script 或 skill 讀。
- 問題：
  - subagent 常一次做完幾步，中間沒讀時鐘，只好估：chinese run 261126.3 的兩個中間時間是估的；261126.6 的 Step 0 與 Step 1 都是 `0m 0s`，幾步共用一個時間點。
  - 每一步寫 run record 是一次 tool call，我估約幾百 token；一次 chinese 約 1–3 千 token，沒有實測。
- 範圍：run-data-rules.md 與 common 裡 19 個寫 run record 的 skill；不改 external 與 InvestForge。

## 2. 結論

- 每個 step 的時間拿掉：沒有人讀，637 個 run record 裡 63% 的步是 `0m 0s`，又每一步約花一千 token。
- run record 留下有人讀的欄位：`prompts` 記每個 command 的 prompt、AI model 與開始的時間，`stopped_at` 每個 step 結束時重寫，最後一個 step 寫 `result: completed` 與 `end`。
- 規則、SKILL-tmp.md、`save_step.py`、`resolve_session.py`、`lint_skill.py` 的 rule 14 與 19 個 skill 都照它改；[[Task 158.9]] 之後照新的欄位抽成共用 script。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 19 個 skill 的 SKILL.md 怎麼寫 run record，哪些有自己的 script（例如 asd-ste 的 `save_step.py`）。
- ✅ 讀 `database\skill-runs\` 的 script 讀哪些欄位。
- ✅ 現有 run record 裡估的或共用的時間有多少：同一個時間點、`0m 0s` 的步。
- ✅ 一次 run 寫 run record 實際花多少 token。
- ✅ check-skill 或其他 checker 有沒有檢查 run record 的時間，包括 `lint_skill.py`：它的 rule 14 認哪些字，以及能不能加一條規則檢查時間。

### 收集的資料

- 19 個 skill 怎麼寫 run record：
  - 每個 SKILL.md 都寫 run record，只在 MUST FOLLOW 留 Obey run-data-rules.md 那一行，每一步寫「Add this step to the run record」；只有 asd-ste 與 gen-skill 的 SKILL.md 還提到時間。
  - 有自己的 script 的只有兩個：asd-ste 的 `save_step.py`，`--begin` 由 agent 從時鐘讀來，end 由 script 讀時鐘，taken 由 script 算；imp-app 的 `resolve_session.py` 只在新的 run 寫第一版 run record，`steps` 是空的。
  - 其他 17 個 skill 由 agent 自己讀時鐘、自己改 YAML。
- 讀 `database\skill-runs\` 的 script：
  - 只有 `save_step.py` 與 `resolve_session.py`，兩個都只從檔名找當天最大的 `{N}`，不讀檔的內容。
  - 沒有任何 script 讀 `steps`、`time`、`model`、`result` 或 `stopped_at`；SKILL-tmp.md 說 `run step N` 用上一個 run 的「run record」，但實際從 step file 讀前面的輸出。
  - report-md-rules.md 只用 run record 的路徑，寫在 MD report 的 header。
- 現有 run record 的時間（9 個 skill、637 個 run、3464 步）：

**表 1：run record 的時間**

| skill | run | 步 | `0m 0s` 的步 | begin 等於上一步的 end |
| --- | --- | --- | --- | --- |
| chinese | 465 | 2301 | 1654 | 1600 |
| check-skill | 123 | 801 | 411 | 520 |
| c4 | 23 | 160 | 59 | 102 |
| asd-ste | 7 | 87 | 30 | 31 |
| check-rsdc | 6 | 34 | 20 | 20 |
| gen-rsdc-app | 7 | 32 | 1 | 21 |
| imp-app | 4 | 32 | 1 | 14 |
| gen-rsdc-skill | 1 | 10 | 1 | 7 |
| gen-skill | 1 | 7 | 3 | 5 |
| 合計 | 637 | 3464 | 2180 | 2320 |

  - 63% 的步是 `0m 0s`：幾步共用一個時間點，時間沒有量到每一步。
  - 另有 74 步的 begin 與 end 都是整分（`:00`），2 步的 end 早於 begin，1 個檔不是正確的 YAML。
  - 每個 run 都有 `prompt`；607 個是 `completed`。
- 寫 run record 的 token：
  - 對話紀錄裡，寫 run record 時間的 tool call 有 587 個，平均每個輸入約 2300 字元、結果約 650 字元，約 1 千 token；有的 call 也做別的事，所以這是上限。
  - 一次 chinese 是 5 步，若每步一個 call，約 5 千 token。
- checker：
  - check-skill 的判準、`run_skill_checks.py` 與 `lint_skill.py` 都不檢查 run record 的內容或時間。
  - `lint_skill.py` 的 rule 14 認 `` `result: stopped` ``、`` `stopped_at` ``、`` `result: completed` ``、`system clock` 與 `系統時鐘`：MUST FOLLOW 有 Obey run-data-rules.md 的行又寫這些字，就是 FAIL。
- [[Task 158.9]] 要把 `save_step.py` 抽成 common 的共用 script，run 的編號、step file、run record 與時間都由它寫；它的表 1 也列了 run-data-rules.md 的時間規則。

### 要問使用者的問題

- ✅ 每一步的時間拿掉，或改由 script 記。
- ✅ 只留 run 的開始與結束時間，還是一個都不留。
- ✅ 每一步還要不要在 run record 加一項，或只重寫 `stopped_at`。
- ✅ 舊的 run record 要不要轉。
- ✅ `stopped_at` 什麼時候寫。
- ✅ 一個 run 有多個 command 時，`prompt` 怎麼記。
- ✅ 本 task 與 [[Task 158.9]] 怎麼分。
- ✅ 各 skill 的「Add this step to the run record」怎麼辦。

### 使用者的回答

- 每一步的時間拿掉：沒有人讀，大多是估的或共用的，又每一步花約一千 token。
- 留 run 的開始與結束時間：Step 0 讀一次時鐘，最後一步再讀一次。
- 拿掉 `steps` 清單：每一步只重寫 `stopped_at`，最後一步寫 `result: completed`。
- `stopped_at` 照舊在每一步結束時更新，中斷的 run 仍看得出停在哪一步。
- `prompt` 改成清單 `prompts`：每個 command 的 Step 0 加一項，有它的 prompt、AI model 與開始的時間；只有一個 command 的 run 也寫成一項。
- 舊的 run record 不轉；run-data-rules.md 寫明舊格式的檔照舊留著。
- 本 task 定欄位與規則，並改現有的 `save_step.py` 與 `resolve_session.py`；[[Task 158.9]] 之後照新的欄位抽成共用 script。
- 各 skill 的「Add this step to the run record」全改成「Update the run record」，中文版的對應句一起改。

## 4. 要做的

- ✅ Step 1 - 收集資料，問使用者 8 個問題，寫出要做的。
- ✅ Step 2 - run-data-rules.md 與中文版：run record 的欄位改成 `skill`、`run`、`prompts`（每項有 `prompt`、`model` 與 `begin`）、`result`、`stopped_at` 與 `end`；拿掉 `steps` 與每一步時間的規則；寫明每一步怎麼 update、`run step N` 怎麼加一項 `prompts`，以及舊格式的檔照舊留著。
  SKILL-tmp.md 與中文版的 glossary 與 step 跟著改。
- ✅ Step 3 - script：asd-ste 的 `save_step.py` 與它的 test、imp-app 的 `resolve_session.py` 照新的欄位寫；`lint_skill.py` 的 rule 14 的字詞清單、rule doc 與 test 跟著改。
- ✅ Step 4 - 19 個 skill 的 SKILL.md 與 12 份中文版：一次性的 script 把「Add this step to the run record」改成「Update the run record」，並改其他寫到 `steps`、每一步時間或單一 `prompt` 的句子；各 skill 照 README 的 When the Skill Is Changed 跑檢查。
- ✅ Step 5 - CHANGES.md 加一筆給 Forge；驗證並結案。

## 5. 驗證

- run-data-rules.md 的 run record 欄位都有人或 script 讀，沒有要 agent 自己寫的每個 step 的時間。
- 改過的 skill 的 SKILL pair 與 README pair 的 `check_parity.py` 都是 0 failure，`--verify` 通過。
- 一次 chinese 的 run（run 261128.38）與它的 `run step 3`：run record 沒有估的時間；imp-app 的 run 照使用者的選擇不跑，以 `resolve_session.py` 寫的 `prompts: []` 代替。
- CHANGES.md 有一則。
- `check_tasks.py` 通過。

**表 2：驗證結果**

| 檢查 | 結果 |
| --- | --- |
| `check_ste.py --ste`：run-data-rules.md、SKILL-tmp.md 與 README | run-data-rules.md 與 SKILL-tmp.md 是 PASS；README 沒有新的 FAIL |
| `check_parity.py`：2 組規則與 template、12 組 SKILL、12 組 README | 0 failure |
| `save_step.py`：scratchpad 的 workspace | 新的 run、存 step、`run step N`、`--last`、`--stopped` 都照新的欄位寫；缺參數時以 2 結束 |
| `lint_skill.py --all` 與 `test_lint_skill.py` | 沒有 FAIL；36 個 case 都通過 |
| `run_skill_checks.py`：19 個 skill | 沒有 FAIL |
| chinese 的 run 261128.38 與它的 `run step 3` | `prompts` 有兩項，時間都是當下讀的，最後是 `result: completed` 與 `end` |

- chinese 的 run 找出 run-data-rules.md 三處不清楚的地方，都已改寫：`run step N` 接續一次執行時加一項，取得新 Run Number 時寫新的 run record；接續已完成的執行時先改回 `result: stopped` 並移除 `end`；`begin` 是 command 加上項目的時間。
  - chinese 的 SKILL.md 說它的 `run step N` 取得新的 Run Number，這次的 subagent 卻接續了 261128.38；改寫後規則寫明這種 skill 寫新的 run record。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-26

#### 當天摘要

- 開 task
  - 從 [[Task 167]] 的 Z3 開出：run record 只有每一步的時間沒人讀，subagent 又常只能估。
  - 問了 6 個問題：標題、範圍、⬜、放表 2.3、Related 列 [[Task 167]] 與 [[Task 162]]、[[Task 167]] 的標題改成 18 個。

#### 當天成果

- 狀態：尚未開始——範圍已定，還沒收集資料，也還沒問使用者。
- commit：`38196ca8` 與 [[Task 167]] 的收集資料一起開 task。

### 2026-11-27

#### 當天摘要

- 收到 [[Task 173]] 分派的一點
  - [[Task 167]] 的驗證 run（imp-app run 261126.2）又有估的或事後補的時間：chinese run 261126.7 的 Step 1 到 Step 4、c4 run 261126.3 的 Step 2 begin，以及幾個 chinese 的 Step 3 與 Step 4 的 begin 與 end 是同一刻；違反 [run-data-rules.md](../skill-groups/common/rules/run-data-rules.md) 的「Do not use estimates」。
- 收到 [[Task 174]] 分派的一點
  - imp-app run 261127.1 的 run record 只留最後一個 command（doc）的 `prompt`，MD report 的 header 只留第一個（vibe）；一個 run 有多個 command 時，`prompt` 這個字串放不下。
  - 做法 A：Step 0 在 `steps` 的那一項各帶自己的 `prompt`；做法 B：`prompt` 留最後一個，由 [[Task 162]] 的 History.md 逐字記每個 command 的 prompt。

#### 當天成果

- 狀態：尚未開始——範圍已定，還沒收集資料，也還沒問使用者。
- 多了兩點要處理：估的時間又出現，以及多個 command 的 `prompt`。
- commit：`e75a0ad7` 與 `e71014e3`，由 [[Task 167]] 與 [[Task 174]] 寫進本檔，只在本機的 repository。

### 2026-11-28

#### 當天摘要

- 跟上現況
  - [[Task 163]] 之後範圍是 19 個 skill；時間的規則移到 run-data-rules.md 的 118–134 行；Related 加上 [[Task 158.2]] 與 [[Task 163]]。
- Step 1 完成：資料與問題
  - 只有 `save_step.py` 與 `resolve_session.py` 碰 `database\skill-runs\`，都只從檔名找號碼；637 個 run record 的 3464 步裡 2180 步是 `0m 0s`；使用者回答 8 個問題，要做的有 5 個 step。
- Step 2 完成：run-data-rules.md 與 SKILL-tmp.md
  - run record 的欄位改成 `skill`、`run`、`prompts`、`result`、`stopped_at` 與 `end`，拿掉每個 step 的時間；SKILL-tmp.md 的定義與 3 句跟著改。
- Step 3 完成：script
  - `save_step.py`、`draft.py` 的 recheck 與 `resolve_session.py` 照新的欄位寫；`lint_skill.py` 的 rule 14 也擋 `prompts` 與每個 step 的時間。
- Step 4 完成：19 個 skill
  - 一次性的 script 改 19 份 SKILL.md、12 份中文版與 README；31 份 README 重記改過的檔；`run_skill_checks.py` 沒有 FAIL。
- Step 5 完成：CHANGES.md、驗證與結案
  - CHANGES.md 加一筆；一次 chinese 的 run 驗證新的 run record，並找出 run-data-rules.md 三處不清楚的地方，改寫後 31 份 README 再重記；使用者選擇不跑 imp-app。

#### 當天成果

- 狀態：完成——run record 的欄位是 `skill`、`run`、`prompts`、`result`、`stopped_at` 與 `end`，不記每個 step 的時間；規則、template、script 與 19 個 skill 已照它改，CHANGES.md 告訴 Forge。
- 驗證的結果見「5. 驗證」的表 2。
- commit：`773c2cf7`、`0b8022a3`、`403d328f`、`2492f91f`、`e01aaba9` 與結案的 commit，只在本機的 repository。
- 留下的：[[Task 158.9]] 照新的欄位把 `save_step.py` 抽成共用 script；舊的 637 個 run record 照原樣留著。

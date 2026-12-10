# Task 221 - 修正 SKILL-tmp.md 與 README-tmp.md 的 2 個缺口：run record 的圖例與接續 run 的 run step N

**Status**：
- 完成——缺口 1：README-tmp.md 與照抄的 4 個 common skill 的圖例只說 skill 也寫 run record；缺口 2：SKILL-tmp.md 預設沒有 `run step N`，gen-skill 只在使用者要時照 run-step-n.md 加上它與 Step 0 的接續做法，criterion 4 判沒寫接續做法的 skill。

**Goal**：
- README-tmp.md 的圖例不再說每個 step 都把時間加進 run record。
  - SKILL-tmp.md 說清楚 `run step N` 怎麼接續上一次的 run，以及接續時第一次存檔要帶 `--prompt` 與 `--model`。

**Raised**：
- 2026-12-04，Task 220 的 check-skill run 261204.6 找到的 2 個 template 缺口

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 220]] - 建立 explain-findings skill：把找到的問題白話解釋，附上有格式的原文，產生 HTML | 它的 check-skill run 261204.6 找到這 2 個缺口，explain-findings 照 template 抄了兩處。 |
| [[Task 216]] - 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白 | 也是 check-skill 抓不到的缺口，criterion 1.4 與 6.2 可能要一起改。 |
| [[Task 217]] - CONFIGURATION 的名字改用檔名：評估後修改 | 它最後改了 SKILL-tmp.md；template 的新句子照它的規則把存檔工具寫成 **save_step.py**。 |

## 1. 背景

- `README-tmp.md:86` 的圖例說每個 step 都把它的時間與 AI model 加進 run record。
  - `save_step.md:79` 說 run record 不記每個 step 的時間。
  - explain-findings 的 `README.md:91` 照抄了這一句；criterion 6.2 只看圖例有幾行，抓不到內容不對。
- `SKILL-tmp.md:42-44` 說其他的 `run step N` 接續上一次的 run，但 template 的 Step 0 一律用 `--new-run`。
  - 也沒有 step 說接續時第一次存檔要帶 `--prompt` 與 `--model`；沒帶的話，`save_step.md` 的 rule 11 會 FAIL，rule 12 會 WARN。
  - explain-findings 的 `SKILL.md:41-43` 照 template 寫；criterion 1.4 只看有沒有這條規則，看不出這個缺口。

### 白話說明

所有 skill 都從兩份 template 長出來， template 有兩處跟 save_step.py 的實際做法不合。
一處是圖例說錯了 run record 記什麼，一處是沒說清楚怎麼接著上一次的 run 做。
一句話：讓兩份 template 跟 save_step.py 的做法一致，並查出照抄的 skill。

## 2. 結論

- 缺口 1：Dataflow 的圖例只說 skill 也寫 run record，圖中不畫它；run record 記什麼由 save_step.md 說明，圖例不重述。
  - archived 的 6 個 README 與 5 個 SKILL.md 的 **Run record** 定義也寫每個 step 的時間，archived 的 skill 不再執行，不改。
  - criterion 6.2 不改：新句子不寫 run record 的內容，就沒有會說錯的地方。
- 缺口 2：新 skill 預設沒有 `run step N`，每次 run 做完所有的 step；只有使用者在 gen-skill 的 Step 1 說要時才加。
  - 加的時候，Step 0 寫清楚接續：不拿新的 Run Number，用這個 skill 最後一個 run，Step N 第一次存檔帶 `--run`、`--prompt` 與 `--model`；做法在 gen-skill 的 references/run-step-n.md。
  - 已經有 `run step N` 的 12 個 skill 這次不動，各自跑 check-skill 時由 criterion 4 報出來，再決定補上接續做法或拿掉。
  - 用量：343 份 run record 只有 1 份是 `run step N`，而且是測試；check-skill 的「apply」與 imp-app 的接續指令走同一條 save_step.py 的路，不受影響。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些 skill 照抄了這兩處，以及 criterion 1.4 與 6.2 要不要也抓得到。

### 收集的資料

- 缺口 1：save_step.md 說 run record 每個指令記一筆 `prompt`、`model` 與 `begin`，整次 run 記 `result`、`stopped_at` 與 `end`，不記每個 step 的時間。
  - SKILL-tmp.md 的 **Run record** 定義「the prompt, the AI model, the time and the result of one run」是對的；錯的只有 README-tmp.md:86 與中文版的圖例。
  - 照抄的 common skill：build-bundle README:69、explain-findings README:91、ask-note README:90（寫法是「Each step adds its time and its AI model to it.」）、reduce-md README:113 與中文版。
  - archived：add-tags、del-tags、add-tags-note、write-note-tags、set-tag-status 與 gen-imp-app 的 README 圖例；其中 5 個 SKILL.md 把 **Run record** 定義成每個 step 的時間與 model。
- 缺口 2：common 的 22 個 skill 有 10 個寫明沒有 `run step N`，12 個支援：c4、asd-ste、chinese、imp-app、imp-dodo-ctl、reduce-md、compile-skill、check-wiki-doc、explain-findings、clean-checkpoints、gen-rsdc-skill、reformat-md。
  - 343 份新格式的 run record 只有 4 份有多筆 `prompts`：1 份是 chinese 的 `run step N` 測試，3 份是 check-skill 的「apply」與 imp-app 的接續指令。
  - asd-ste 真的用它：ste-custom.md 與 3 個 script 的訊息叫人「run step 3」重新檢查草稿。
  - save_step.md 的 rule 4、11 與 12：接續的指令第一次存檔要帶 `--prompt` 與 `--model`；沒帶時，Step 0 的存檔 FAIL，其他 step 的存檔 WARN，run record 也不記這個指令。

### 要問使用者的問題

- ✅ 兩處 template 的新寫法；照抄的 skill 一起改，還是等各自的 check-skill。

### 使用者的回答

- 缺口 1：
  - 新句子只說不畫：「The skill also writes the run record, and the diagram does not show this record.」；ask-note 已經有這個意思，刪掉多的那句。
  - common 照抄的 4 個 skill 一起改；archived 的不改；中文版用 chinese skill 改。
  - criterion 6.2 先不改；一個 commit；CHANGES.md 加 entry。
- 缺口 2：使用者先問「捨棄 `run step N` 的功能如何」，看過評估後選了折衷做法。
  - SKILL-tmp.md 預設沒有 `run step N`，保留時要加的句子放在 gen-skill 的新 reference run-step-n.md，附中文版。
  - gen-skill 在新 skill 有 step file 時問要不要，預設不要；保留時 Step 0 寫清楚接續的做法。
  - 現有的 12 個 skill 這次不動；criterion 4 加一句，9 不改；save_step.md 不改。
  - 中文版用 chinese skill；每項一個 commit；CHANGES.md 加 entry。

## 4. 要做的

- ✅ Step 1 - 收集資料並問問題後再定。
- ✅ Step 2 - 缺口 1：README-tmp.md 與 build-bundle、explain-findings、ask-note、reduce-md 的 README 的圖例改成只說 skill 也寫 run record，中文版用 chinese skill 改，CHANGES.md 加 entry。
- ✅ Step 3 - 缺口 2：SKILL-tmp.md 預設沒有 `run step N`；gen-skill 的 Step 1 問、Step 3 照新的 run-step-n.md 加；中文版用 chinese skill 改，CHANGES.md 加 entry。
- ✅ Step 4 - criterion 4 加一句：保留 `run step N` 的 skill 沒寫接續做法是 issue；中文版用 chinese skill 改。

## 5. 驗證

- 改過的 template 與 skill，`run_skill_checks.py` 沒有 FAIL。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-04

#### 當天摘要

- 開 task
  - 由 [[Task 220]] 的 check-skill run 261204.6 開本 task，記下 2 個 template 缺口。
- Step 2 - 缺口 1
  - 查了 save_step.md 與照抄的 skill，問了兩輪 8 題；README-tmp.md 與 4 個 common skill 的圖例改成只說 skill 也寫 run record，1152589e。
  - 中文版由 chinese run 261204.40 與 261204.41 改，parity 0 failure；CHANGES.md 加 entry。
  - 使用者說「重記那 17 個」：其餘 17 個 skill 的 README 與 11 個中文版重記 README-tmp.md，77fa874f。
- 評估捨棄 `run step N`
  - 使用者問捨棄的影響：343 份 run record 只有 1 份用過，但 asd-ste 靠它重新檢查草稿，長的 skill 失去從中間接續的能力；使用者選了折衷做法。
- Step 3 與 Step 4 - 缺口 2
  - 問了兩輪 8 題；SKILL-tmp.md 預設沒有 `run step N`，gen-skill 的 Step 1 問、Step 3 照新的 run-step-n.md 加，50dec398。
  - criterion 4 判沒寫接續做法的 skill，b9e3e1ed。
  - 中文版由 chinese run 261204.42 到 261204.46 改，parity 都是 0 failure；SKILL-tmp.md 的 STE 檢查是 PASS，「whole」不是 STE 的字，改成「each run does all the steps」。
  - 使用者說「重記那 10 個」：本來就沒有 `run step N` 的 9 個 skill 的 README 與 4 個中文版重記 SKILL-tmp.md，gen-skill 已在 50dec398 重記；有 `run step N` 的 12 個 skill 不重記，留給它們的 check-skill。

#### 當天成果

- 狀態：完成——缺口 1：README-tmp.md 與照抄的 4 個 common skill 的圖例只說 skill 也寫 run record；缺口 2：SKILL-tmp.md 預設沒有 `run step N`，gen-skill 只在使用者要時照 run-step-n.md 加上它與 Step 0 的接續做法，criterion 4 判沒寫接續做法的 skill。
- commit：`1152589e`、`77fa874f`、`50dec398`、`b9e3e1ed`，結案是當天最後一個 task 221 的 commit；commit 只在本機。

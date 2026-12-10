# Task 213 - 修正 imp-app 在 check-skill run 261203.1 與 Task 162.1 實跑的 finding

**Status**：
- 完成——check-skill run 261203.1 的 23 個 finding、run 261203.2 的 3 個 entry 與實跑表 2 的第 1、3、7、8 列都修好；run 261203.3 的 check 1 是 0 個 issue、0 個 recommendation，imp-app 在 Skills Dashboard 全部是 `✅ 0 · 0`；4 個新的 checker 缺陷交給 [[Task 214]]。

**Goal**：
- imp-app 的 SKILL pair 與 README pair 改掉 check-skill run 261203.1 的 7 個 issue 與 16 個 recommendation，以及 [[Task 162.1]] 表 2 裡 check-skill 沒找到的第 1、3、7、8 列。
  - 再跑 `/check-skill imp-app`，每個結果沒有問題，或對每個結果做出決定。

**Raised**：
- 2026-12-03，Task 162.1 的實跑與 check-skill run 261203.1 找到 imp-app 的問題，使用者選擇另開 task 修

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 162.1]] - imp-app 拿掉 MD report 之後，實跑 vibe 到 doc 並跑 check-skill | 它的實跑與 check-skill run 261203.1 找到這些問題，表 2 有實跑的 8 個問題。 |
| [[Task 214]] - 修正 check-skill 的 checker 缺陷、save_step.py 的 run 檢查，與 imp-app、c4 實跑找到的問題 | 同一次 run 找到的 checker 缺陷，由它修。 |

## 1. 背景

- check-skill run 261203.1 對 imp-app 跑了六個 check：結果是 7 個 issue、16 個 recommendation，Skills Dashboard 的 imp-app 列是 `❌ 7 · 16`。
  - check 1：3 個 issue、11 個 recommendation；check 3：1 個 recommendation；check 4：3 個 issue、2 個 recommendation；check 6：1 個 issue、2 個 recommendation；check 2 與 check 5 沒有。
  - `lint_skill.py` 的 16 條 rule 都 PASS。
- 7 個 issue：
  - 1.1：description 有 1097 字元，超過 skill loader 的 1024 上限。
  - 1.2：Step 2 只寫「Save `step_2.yaml`」，沒用 step saver 與 `--last`，寫 prompt log 也在存檔之後；即 [[Task 162.1]] 表 2 第 2 列。
  - 1.3：SKILL.md:361 對 adopted 的 app dir 跑 `lifecycle.py --command adopted` 沒給必要的 `--run`，而 Run Number 到 :376 才取得。
  - 4.1：**prompt log** 的 glossary 條目重述 MUST FOLLOW :173。
  - 4.2：**wireframe pair** 的 glossary 條目重述 `Wireframe-tmp.md`；run 261130.1 已報過。
  - 4.5：imp-app 重述 chinese 只翻改了的部分，但它拒絕 chinese 的 commit，twin 沒有 baseline，每次都是 FULL；即表 2 第 6 列，要決定怎麼改。
  - 6.1：README 的 Dataflow 裡 Step 4 與 Step 6 到 prompt log 是單向箭頭，但它們也讀它。
- 16 個 recommendation 在 review page 與 run 261203.1 的 `entries.json`：其中 1.14（doc 的 snapshot 與 `server.log` 放在哪裡，兩處說法不同）要決定，即表 2 第 4 列；1.13 是表 2 第 5 列的一部分。
- check-skill 沒找到的實跑問題：表 2 第 1 列（History.md 第一筆之前寫什麼）、第 3 列（throwaway copy 裡相對路徑失效）、第 7 列（由 subagent 跑時沒有對象顯示四個連結）、第 8 列（Wireframe 一行兩句，hook 擋下 commit）。

### 白話說明

上一個 task 實際跑了一次 imp-app，又用 check-skill 檢查它，找到二十多個要改的地方。
大部分是說明寫得不一致或缺一句，少數會讓某個情況跑不下去，例如 description 太長會讓 skill 載不進來。
這個 task 把它們一次改完，再檢查一次。
一句話：照實跑與 check-skill 的結果修好 imp-app 的說明。

## 2. 結論

- check-skill run 261203.2 以 subagent 重跑六個 check：run 261203.1 的 23 個 entry 都不見了，imp-app 在 Skills Dashboard 從 `❌ 7 · 16` 變成 `❌ 1 · 2`，lint 沒有 `[FAIL]` 與 `[WARN]`。
  - check 2 到 check 6 都是 `✅ 0 · 0`；1.10 的三個 test script 仍被 scanner 找到，照本 task 的決定不報。
- 新的 3 個 entry 都在 check 1：
  - 1.1（issue）：Step 0 的 code hasher `--record` 排在 adopted 那一點之前，adopted 的 app 第一次 **update** 時還沒有 `.imp-app.json`，`code_hashes.py` 以 exit 2 停下；這是 Step 2 修 1.3、把 adopted 移到 session resolver 之後帶出來的。
  - 1.2（recommendation）：Step 2 沒有叫人存 `reverse-{K}-parity-wireframe.txt`，資料檔清單、`step_2.yaml` 與 README 都有它；run 261203.1 漏報。
  - 1.3（recommendation）：Step 4 與 Step 6 先以 `--last` 存 step file，之後才追加 prompt log。
- 5 個 checker 缺陷：3 個已在 [[Task 214]]，新的 2 個（criterion 1.16 沒有例外給 README 列出的 test script、criterion 1.15 看不到資料檔清單裡沒有 step 寫的檔）加進 [[Task 214]]；README.md:418 要在系統的暫存目錄跑 skill，與 AGENTS.md 的 Test Apps 不符，由 Step 4 改。
- check-skill run 261203.3 以 subagent 只重跑 check 1：0 個 issue、0 個 recommendation，run 261203.2 的 3 個 entry 都不見了，imp-app 在 Skills Dashboard 從 `❌ 1 · 2` 變成每格 `✅ 0 · 0`。
  - lint 只剩 rule 13 對 `reverse-{K}-parity-wireframe.txt` 的 `[WARN]`，使用者已接受；1.10 的三個 test script 照本 task 的決定不報。
  - 又找到 2 個新的 checker 缺陷：`lint_skill.py` rule 13 不把 `{K}` 與 `K` 當成同一個，`run_by_steps` 不認得 **lifecycle writer** 這類 glossary term；照使用者先前的選擇加進 [[Task 214]]。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 16 個 recommendation 的全文、行號與 check-skill 建議的改法：從 `checkpoints/check-skill/261203.1/entries.json` 讀出，確認行號還對。

### 收集的資料

- imp-app 最後一次改是 2026-12-03 09:50，在 run 261203.1 之前，entries 的行號仍對得上；SKILL-tw.md 的行號是英文 SKILL.md 加 2，README-tw.md 與 README.md 同行號。
- 要改的整理成一份 HTML 給使用者看：三個要決定的事、SKILL.md 的 15 個 finding、README.md 的 6 個 finding、表 2 的 4 列。

### 要問使用者的問題

- ✅ 1.14：doc 的 snapshot 與 `server.log` 放在哪裡；check-skill 建議以 Step 7 為準，改 MUST FOLLOW :201。
- ✅ 4.5：chinese 的 twin 沒有 baseline；check-skill 建議拿掉重述，並說明 FULL 時回答「是」，另一個做法是讓使用者在 doc 中 commit。
- ✅ 表 2 第 1 列：History.md 第一筆之前寫什麼。
- ✅ 每個 finding 照 check-skill 的建議改，還是逐項問。
- ✅ 表 2 第 3、7、8 列各怎麼改。
- ✅ step 怎麼分、每個 step 是否 commit。
- ✅ 改完是否重跑 check-skill。
- ✅ CHANGES.md 或 `No Forge change`。

### 使用者的回答

使用者每一題都選了建議的選項。

- 1.14：放進 `doc-{K}/` 資料夾，以 Step 7 為準；改 MUST FOLLOW :201，並補一句 `server.log` 也存進同一個資料夾。
- 4.5：照實寫成整份重翻；拿掉「只翻改了的部分」，寫明 chinese 問要不要整份重翻時回答「是」；不改 commit 的做法。
- 表 2 第 1 列：第一筆之前寫 `# {app name} History`。
- 其餘 20 個 finding 照 check-skill 的建議改；1.10 不改 SKILL.md，只在 README 的檔案清單列出三個 test script。
- 表 2 第 3 列：throwaway copy 的 config 裡相對於 app dir 的路徑，改成指向原 app dir 的絕對路徑；第 7 列：由 subagent 跑時，四個連結寫進它的報告；第 8 列：Wireframe pair 畫面上的文字放進反引號。
- 分兩步，每步 commit：先改 SKILL pair 與 README pair，再用 subagent 重跑 `/check-skill imp-app` 的六個 check。
- commit message 寫 `No Forge change`。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」，再把要做的分成 step。
- ✅ Step 2 - 改 imp-app 的 SKILL.md 與 README.md，用 chinese skill 改兩個 twin，跑 `run_skill_checks.py imp-app` 與 `depends_on.py record`，然後 commit。
- ✅ Step 3 - 用 subagent 重跑 `/check-skill imp-app` 的六個 check，更新 Skills Dashboard；新的結果寫進「2. 結論」，再問使用者要不要修，然後 commit。
- ✅ Step 4 - 修 run 261203.2 的 1.1、1.2、1.3 與 README:418，用 chinese skill 改兩個 twin，跑 `run_skill_checks.py imp-app`，然後 commit。
- ✅ Step 5 - 用 subagent 只重跑 `/check-skill imp-app` 的 check 1，更新 Skills Dashboard 與「2. 結論」，然後 commit。

## 5. 驗證

- `run_skill_checks.py imp-app` 沒有 `[FAIL]`，parity 0 failure。
- 再跑 `/check-skill imp-app`，沒有 run 261203.1 的 finding，或對每個結果做出決定。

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
  - [[Task 162.1]] 跑完 check-skill run 261203.1；使用者選擇把 23 個 finding 與實跑的 4 個問題放在本 task，1.14 與 4.5 留到本 task 再問。
- Step 1：收集資料與問問題
  - 要改的整理成 HTML，第一節用白話解釋三個要決定的事；兩輪 8 個問題都選了建議的選項。
- Step 2：改 imp-app
  - SKILL pair 改了 17 個 finding 與表 2 的第 1、3、7、8 列，description 從 1097 字元變成 1020 字元；1.14 與 4.5 都照 (a)。
  - README pair 改了 6 個 finding，重記 3 個 CHANGED 的依賴；twin 由 chinese run 261203.8 與 261203.9 改，parity 0 failure。
- Step 3：check-skill run 261203.2
  - subagent 重跑六個 check：23 個舊 entry 都不見了，Dashboard 從 `❌ 7 · 16` 變成 `❌ 1 · 2`。
  - 新的 1.1 是 Step 2 修 1.3 帶出來的；又問了 8 題，3 個新 entry 在本 task 修，2 個新的 checker 缺陷加進 [[Task 214]]。
- Step 4：修 3 個新 entry
  - Step 0 的 code hasher 移到 adopted 之後，Step 2 存 `reverse-{K}-parity-wireframe.txt`，Step 4 與 Step 6 先寫 prompt log 再存檔；README:418 改成在 `experiment/<name of the app>` 試跑。
  - twin 由 chinese run 261203.10 與 261203.11 改，parity 0 failure；lint rule 13 的 `{K}` 與 `K` WARN 不改。
- Step 5：check-skill run 261203.3
  - subagent 只重跑 check 1：0 個 issue、0 個 recommendation，Dashboard 的 imp-app 每格 `✅ 0 · 0`。
  - 2 個新的 checker 缺陷加進 [[Task 214]]。

#### 當天成果

- 狀態：完成——check-skill run 261203.1 的 23 個 finding、run 261203.2 的 3 個 entry 與實跑表 2 的第 1、3、7、8 列都修好；run 261203.3 的 check 1 是 0 個 issue、0 個 recommendation，imp-app 在 Skills Dashboard 全部是 `✅ 0 · 0`；4 個新的 checker 缺陷交給 [[Task 214]]。
- commit：`cb97dc7f` 是 Step 2，`82dd84f0` 是 Step 3，`c6651e59` 是 Step 4，結案是當天最後一個 task 213 的 commit；commit 只在本機。

# Task 100.3 - template 與 gen-skill、check-skill 照 run-data-rules 改

**Status**：
- 完成——SKILL-tmp、README-tmp、gen-skill 與 check-skill 照 run-data-rules 改好；check-skill 多了 5.7 與 5.8。

**Goal**：
- SKILL-tmp.md、README-tmp.md 與中文版照 run-data-rules.md 改：Checkpoint Dir、step 檔、process record 與 handoff 的新做法，連到新的 rule doc。
- gen-skill 與 check-skill 照新的 template 寫、照它檢查，SKILL.md、README.md、checking-criteria.md 與中文版跟著改。
- template 與兩個 skill 的 STE 檢查與 parity check 通過。

**Raised**：
- 2026-11-06，[[Task 100]] 決定新的 checkpoint、process.yaml 與 handoff 做法，template 與照 template 寫、照 template 檢查的 skill 要跟著改。

**Depends on**：
- [[Task 100.2]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 100]] - 決定 skill 執行中的資料該寫進 checkpoints 還是 temp | 本 task 的上層。 |
| [[Task 100.2]] - 寫 run-data-rules.md，取代 scratch-rules 與 report-yaml-rules | 寫 run-data-rules.md，本 task 照它改。 |
| [[Task 100.4]] - 各個 skill 照 run-data-rules 改 | 照本 task 的 template 改各個 skill。 |
| [[Task 97]] - 讓 SkillsGestalt 同時適用於 VS Code Copilot 與 Claude Code | 也會改 SKILL-tmp.md 與 skill 的 SKILL.md；兩個同時做的話，會改到同一個檔。 |

## 1. 背景

- [SKILL-tmp.md](../skill-groups/common/templates/SKILL-tmp.md) 的 Glossary 定義 Checkpoint Dir 與 YAML checkpoint，CONFIGURATION 給 `checkpoints\{SKILL_NAME}\{CHECKPOINT_DIR_NAME}\`，MUST FOLLOW 要每一步從 YAML checkpoint 讀前一步的輸出，並連到兩個舊的 rule doc。
- [README-tmp.md](../skill-groups/common/templates/README-tmp.md) 也連到舊的 rule doc。
- gen-skill 照 template 寫 skill；check-skill 照 template 與 [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 檢查 skill。

## 2. 結論

- [SKILL-tmp.md](../skill-groups/common/templates/SKILL-tmp.md) 與中文版：
  - TERMINOLOGY 加上 Run Number、Step file 與 Process record，拿掉 YAML checkpoint；Checkpoint Dir 是 `checkpoints\{SKILL_NAME}\{yymmdd}.{N}\`。
  - MUST FOLLOW 的兩條舊規則換成一條 run-data-rules.md，停止前顯示 MD report 與 process record 的路徑。
  - Step 0 取得 Run Number、寫出 process record，每一步保存 `step_N.yaml` 再把自己加進 process record；`step_2.json` 併進 `step_2.yaml`。
- [README-tmp.md](../skill-groups/common/templates/README-tmp.md) 與中文版：兩條舊規則換成 run-data-rules.md，Dataflow 只畫 step 檔，process record 寫一句說明。
- gen-skill：Step 1 問 `both`、`md`、`steps` 或 `none`，不再問 Checkpoint Dir 的命名；check-skill：checking-criteria 改用新詞，加上 5.7（系統的暫存目錄）與 5.8（路徑跟著目前目錄）。
- check-skill 與 gen-skill 的 README 與中文版重記指紋；asd-ste 與 compile-skill 的 README 仍顯示兩個 template CHANGED，留給 [[Task 100.4]]。
- 驗證：兩個 template 的 STE 檢查 PASS，template、gen-skill 與 check-skill 的 parity check 都是 0 failure，`scan_skill.py` 掃 gen-skill 正常；以 check-skill 檢查已改好的 skill，留給 [[Task 100.5]]。
- gen-skill 與 check-skill 自己寫 process record，屬於 [[Task 100.4]]。
- 來源：Status、「收集的資料」的「改好之後」與「已決定」、「驗證」與日誌；commit 是以 `task 100.3:` 開頭的 1 個，rebase 前後各一份：`ae3708f`（只在本地的 tag `archive/m1-261110-pull`）與 `b0cc428`（只在本地的 tag `archive/m1-261110-1`）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 改好之後

- **SKILL-tmp.md 與中文版**：
  - TERMINOLOGY：加上 Run Number、Step file 與 Process record，拿掉 YAML checkpoint。
  - CONFIGURATION：Checkpoint Dir 是 `checkpoints\{SKILL_NAME}\{yymmdd}.{N}\`，加上 Process record 的路徑。
  - MUST FOLLOW：`run step N` 從 step 檔讀前一步的輸出；兩條舊規則換成一條 run-data-rules.md；「每份 JSON 只有一個寫入者」改成「Checkpoint Dir 中的每一份檔案」，拿掉 YAML checkpoint 的例外；停止前顯示 MD report 與 process record 的路徑。
  - Step 0 取得 Run Number、寫出 process record；每一步保存 `step_N.yaml`，再把自己加進 process record；Step 2 的 `step_2.json` 併進 `step_2.yaml`；最後一步寫 `result: completed`。
- **README-tmp.md 與中文版**：header quote 與兩處依賴樹，兩條舊規則換成 run-data-rules.md；Dataflow 的 `YAML checkpoint: step_N` 改成 `Step file: step_N.yaml`，拿掉 `step_2.json`，圖下說明 process record 不畫。
- **gen-skill**：Glossary 換成 Checkpoint Dir、Step file 與 Process record；Step 1 問 `both`、`md`、`steps` 或 `none`，不再問 Checkpoint Dir 的命名；Step 3 保留 run-data-rules 與顯示路徑那兩行；header quote 一律保留 run-data-rules.md；README 跟著改。
- **check-skill**：Glossary 與 description 同上；checking-criteria 的 1.2、1.4、3.2、4.1、6.4 改用新詞，加上 5.7 與 5.8；README 的 header quote 改記 run-data-rules.md。
- **重記指紋**：check-skill 與 gen-skill 的 README 與中文版，重記 SKILL-tmp.md、README-tmp.md 與 run-data-rules.md。
  asd-ste 與 compile-skill 的 README 仍顯示這兩個 template CHANGED，留給 [[Task 100.4]] 改完再記。
- **還沒做的**：gen-skill 與 check-skill 自己寫 process record，屬於 [[Task 100.4]]。

#### 已決定

使用者回答了 8 個問題：

1. 定義 term「Run Number」，路徑寫 `{yymmdd}.{N}`。
2. Step 2 的 `step_2.json` 併進 `step_2.yaml`。
3. 停止前顯示 MD report 與 process record 的路徑。
4. README-tmp 的 Dataflow 只畫 step 檔，process record 寫一句說明。
5. 每一步結束時把自己加進 process record。
6. 每個 skill 都寫 process record。
7. check-skill 的 README 改記 run-data-rules。
8. checking-criteria 改用新詞，並加上 5.7（系統的暫存目錄）與 5.8（路徑跟著目前目錄）。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 改 SKILL-tmp.md 與中文版：
  - Glossary：Checkpoint Dir 是 `checkpoints\{SKILL_NAME}\{yymmdd}.{N}\`，每一步寫 step_N.yaml；加上 process.yaml（`database\skill-runs\`）與 handoff 的定義。
  - CONFIGURATION：Checkpoint Dir、process.yaml 與 handoff 的路徑。
  - MUST FOLLOW：每一步從前一步的 step_N.yaml 讀資料；連到 run-data-rules.md。
- ✅ Step 2 - 改 README-tmp.md 與中文版裡連到舊 rule doc 的地方。
- ✅ Step 3 - 改 [gen-skill](../skill-groups/common/skills/gen-skill/SKILL.md) 與 [check-skill](../skill-groups/common/skills/check-skill/SKILL.md) 的 SKILL.md、README.md 與 checking-criteria.md 裡引用舊 rule doc 或舊做法的地方，中文版也是。
- ✅ Step 4 - 照每個 skill 的 README 的「When the Skill Is Changed」做，重記引用 template 的檔的指紋。
- ✅ Step 5 - 在 CHANGES.md 加一筆。

## 5. 驗證

- template 與兩個 skill 的 STE 檢查與 parity check 通過。
- 用 check-skill 檢查一個已經照新做法改好的 skill，Template alignment 不報新的 issue；還沒有這樣的 skill，留給 [[Task 100.5]]。
- 2026-11-06：SKILL-tmp 與 README-tmp 的 STE 檢查 PASS；template、gen-skill 與 check-skill 的 parity check 都是 0 failure；`scan_skill.py` 掃 gen-skill 正常。

## 6. 知識

—

## 7. 日誌

### 2026-11-06

#### 當天摘要

- 提出
  - 提出。
- 照 run-data-rules 改
  - 做完：範本、gen-skill 與 check-skill 照 run-data-rules 改，check-skill 加上 5.7 與 5.8。

#### 當天成果

- 狀態：完成——SKILL-tmp、README-tmp、gen-skill 與 check-skill 照 run-data-rules 改好；check-skill 多了 5.7 與 5.8。

### 2026-11-27

#### 當天摘要

- 改用語
  - 照 keep-English list，5 處譯成中文的 rule doc 改成英文，意思沒有改（[[Task 158.11]]）。

#### 當天成果

- 狀態：完成——SKILL-tmp、README-tmp、gen-skill 與 check-skill 照 run-data-rules 改好；check-skill 多了 5.7 與 5.8。

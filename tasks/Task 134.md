# Task 134 - 修正 forge-setup.md 的 4 個問題

**Status**：
- 完成——4 個問題都照使用者的決定修好了，兩份 STE 檔與兩份中文版的檢查都通過。

**Goal**：
- 修好 [[Task 115]] 的沙盒測試看到的 forge-setup.md 的 4 個問題（表 2），照使用者的決定改 forge-setup.md、config-forge-tmp.yaml 與 glossary.md。
  - 兩份 STE 檔以 `check_ste.py --ste` 檢查，中文版以 chinese skill 更新。
  - CHANGES.md 加一筆。

**Raised**：
- 2026-11-15，[[Task 115]] 的沙盒測試照 forge-setup.md 建最小的 Forge 時看到；使用者決定在同一個 session 處理。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 115]] - 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | 它的沙盒測試看到這些問題，記在它第 7 章的「不算知識」。 |

## 1. 背景

[[Task 115]] 2026-11-15 的沙盒測試，由 subagent 照 [forge-setup.md](../skill-groups/common/references/forge-setup.md) 的 step 1 到 5，在 scratchpad 建一個最小的 Forge，再在裡面跑 gen-skill 與 check-skill。
建的過程看到 forge-setup.md 的 4 個問題，見表 2；它們和 gen-skill 無關，所以另開本 task。

## 2. 結論

- 表 2 的 4 個問題都照表 3 修好了，每一項改了哪裡見表 1；詳情見第 3 章的「修改」。
- forge-setup.md 與 glossary.md 的 `check_ste.py --ste` 都是 PASS；兩份中文版以 chinese 的 run 261115.32 與 261115.33 更新，`check_parity.py` 都是 0 failure。
- CHANGES.md 加了一筆，告訴已經建好的 Forge 補 `.gitignore`，`wikiRootDir` 可以刪。
- 沒有留下的問題。

**表 1：修改**

| # | 問題 | 修法 | 改的檔 |
| --- | --- | --- | --- |
| 1 | Step 2 的檢查過不了 | 檢查改看 `config.shared.yaml` 中 `workBranches` 的那一項 | forge-setup.md 與中文版 |
| 2 | `.gitignore` 少了 run 寫出的目錄 | Step 2 加上 `checkpoints/`、`temp/`、`database/` 與 `handoff/` | forge-setup.md 與中文版 |
| 3 | 沒有 script 讀 `wikiRootDir` | `config.local.yaml` 只給三個值；template 刪掉那一行；glossary 只刪「由 `wikiRootDir` 給路徑」那一句 | forge-setup.md、config-forge-tmp.yaml、glossary.md 與兩份中文版 |
| 4 | 不相鄰時連結很長 | Step 1 加一句：不相鄰時連結很長，但仍然正確 | forge-setup.md 與中文版 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 2：沙盒測試看到的 forge-setup.md 問題**

| # | 問題 | 事實 |
| --- | --- | --- |
| 1 | Step 2 的檢查要 `config.shared.yaml` 不含 `{WORK_BRANCH}`，照字面永遠過不了 | [config-forge-tmp.yaml](../skill-groups/common/templates/config-forge-tmp.yaml) 第 2 行的註解自己就寫著 `{WORK_BRANCH}`；`gen_config.py` 讓註解原樣留著，所以它不會出錯 |
| 2 | `.gitignore` 只加 `/config.yaml`、`/config.local.yaml` 與 `.venv/` | [run-data-rules.md](../skill-groups/common/rules/run-data-rules.md) 說 `checkpoints/` 與 `temp/` 在 `.gitignore`；SkillsGestalt 與 InvestForge 也列了 `database` 與 `handoff`；沙盒跑過一次之後，`git status` 列出未追蹤的 `checkpoints/` 與 `database/` |
| 3 | `config.local.yaml` 要給 `wikiRootDir` | 沒有任何 script 讀它：check-wiki-doc 已改讀 `wikiDir`，InvestForge 的設定也沒有它；只有 [glossary.md](../skill-groups/common/references/glossary.md) 的 knowledge-base root 說它由 `wikiRootDir` 給路徑 |
| 4 | Forge 不在 SkillsGestalt 旁邊時，`gen_config.py` 寫進 AGENTS.md 的連結是一長串 `../` | 連結仍然找得到檔；step 1 已說兩個 root 相鄰時連結短 |

- 這三份檔都沒有別的檔在 header quote 宣告，改了不必重記；forge-setup.md 與 glossary.md 是 STE 檔，各有中文版。

#### 使用者的決定

- 開始修改之前，分兩輪問了使用者 7 個問題，每一題都選建議的做法，見表 3。

**表 3：使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 表 2 第 1 項 | 改檢查的寫法：`workBranches` 的那一項是這個 clone 的 work branch，不再是 `{WORK_BRANCH}`；註解裡的不算 |
| 2 | 表 2 第 2 項 | Step 2 加上 `checkpoints/`、`temp/`、`database/` 與 `handoff/` 四行，和 config 那兩行寫在一起 |
| 3 | 表 2 第 3 項 | 拿掉：forge-setup.md 不再要它，config-forge-tmp.yaml 刪掉那一行；glossary.md 的 knowledge-base root 留著 term，只刪設定那一句 |
| 4 | 表 2 第 4 項 | Step 1 加一句：不相鄰時連結仍然正確，只是很長 |
| 5 | CHANGES.md | 告訴 Forge：確認 `.gitignore` 有這四行，沒有就補上；`wikiRootDir` 可以刪，留著也不會出錯 |

#### 修改

- 照表 3 改了 forge-setup.md、config-forge-tmp.yaml 與 glossary.md。
- forge-setup.md 第一次 STE 檢查沒過：Step 2 第一段變成 8 句，超過一段 6 句的上限，而且 comment 不在字典裡；把三個值併成一句、刪掉說明註解的那一句之後，verdict 是 PASS。
  檢查只看 `workBranches` 的那一項，所以不必另外說註解裡的不算。
- glossary.md 的 verdict 是 PASS；setting 這個 technical word 的 WARN 在改之前就有。
- 兩份中文版以 chinese 的 run 261115.32 與 261115.33 更新：forge-setup-tw.md 補 3 處，glossary-tw.md 刪 1 行；`check_parity.py` 與 `--verify` 都通過。
- CHANGES.md 在 2026-11-15 的最上面加了一筆。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 照表 3 改 forge-setup.md、config-forge-tmp.yaml 與 glossary.md；兩份 STE 檔以 `check_ste.py --ste` 檢查，中文版以 chinese skill 更新。
  2026-11-15 做完。
- ✅ Step 2 - 在 CHANGES.md 加一筆。
  2026-11-15 做完。
- ✅ Step 3 - 使用者答應後 commit。

## 5. 驗證

- forge-setup.md 與 glossary.md 的 `check_ste.py --ste` verdict 是 PASS。
- 兩份中文版的 `check_parity.py` 沒有 `[FAIL]`。
- `check_tasks.py` 通過。

## 6. 知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 提出：[[Task 115]] 的沙盒測試看到 forge-setup.md 的 4 個問題；使用者決定在同一個 session 處理，問了 7 個問題，決定見表 3。
- 結案
  - 結案：表 2 的 4 個問題都修好了，STE 與 parity 的檢查都通過，CHANGES.md 加了一筆；見第 2 章。

#### 當天成果

- 狀態：完成——4 個問題都照使用者的決定修好了，兩份 STE 檔與兩份中文版的檢查都通過。

### 2026-11-27

#### 當天摘要

- 改格式
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——4 個問題都照使用者的決定修好了，兩份 STE 檔與兩份中文版的檢查都通過。

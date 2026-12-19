# Task 237 - SKILL template 加通則：run record 寫出之後停下的 step，先以 save_step.py 加 --stopped 存檔

**Status**：
- 完成——SKILL-tmp.md 與 common 的 21 個 skill 都有了停下時以 `--stopped` 存檔的通則；沒做的事列在結論

**Goal**：
- 每個寫 run record 的 skill，在 run record 寫出之後停下時，都先以 **save_step.py** 加 `--stopped` 與原因存檔，讓 run record 記下停下的原因。
  - 規則寫在 SKILL-tmp.md 的 `# MUST FOLLOW`，common 的每個 skill 跟上。

**Raised**：
- 2026-12-13，[[Task 236]] 處理 asd-ste 的 finding 1.1 時，發現多數 skill 中途停下時不存檔，run record 只知道停在哪一步，不知道原因

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 236]] - 處理 recheck-skills 第一次執行的 finding：build-bundle、asd-ste、reformat-md | asd-ste 的 finding 1.1 引出本 task；兩個 task 各自進行，asd-ste 的 1.1 仍在 Task 236 修。 |

## 1. 背景

- check-skill run 261213.93 的 asd-ste finding 1.1：asd-ste 的 `# MUST FOLLOW` 承諾提早停下時以 `--stopped` 存檔，Step 7 被 draft.py 拒絕時卻只說停止。
- 查 common 的其他 skill：只有 asd-ste 與 gen-rsdc-skill 有這種承諾；其他 skill 中途寫「…, and stop」，不存檔。
  - 照 [save_step.md](../skill-groups/common/scripts/save_step.md) 的設計，每次存檔時 `stopped_at` 先指向下一步，所以沒存檔就停下的 run，run record 仍知道停在哪一步，只是沒有原因。
  - 沒有 step file 的 skill（build-bundle、check-rsdc、compile-skill、gen-skill）也能用 `--stopped`：save_step.py 只更新 run record，原因仍記下。
  - imp-app 沒有 run record，不適用。
- save_step.py 不能檢查這條規則：agent 沒呼叫它，它就不會執行；所以規則只能寫給 agent 讀。
- 用 save_step.py 的 common skill 有 21 個，其中 12 個有中文版。

### 白話說明

每個 skill 執行時都會寫一份 run record，記下這次跑到哪裡、結果如何。
大部分 skill 中途停下時沒有寫下原因，事後只看得出停在哪一步，看不出為什麼。
本 task 在寫 skill 的 template 加一條規則：停下之前先存檔並寫下原因，再讓現有的 skill 都照做。
一句話：讓每個 skill 停下時都記下原因。

## 2. 結論

- SKILL-tmp.md 與中文版的 `# MUST FOLLOW` 有了通則：run record 寫出之後停下的 step，先以 save_step.py 加 `--stopped` 與原因存檔；沒有 step file 的 skill 只更新 run record。
- common 裡寫 run record 的 21 個 skill 都跟上了；asd-ste 與 gen-rsdc-skill 原有的停止規則併進通則；CHANGES.md 有一筆給 Forge。
- 沒做、留給之後的事：
  - compile-skill 的 README 對 `[[SkillCompiler-RSDC]]` 仍是 CHANGED，要逐節核對再重記。
  - imp-dodo-ctl 的 header quote 用 `{skillGroups.common}`，`run_skill_checks.py` 的 rule 3 因此 FAIL；它要封存。
  - README-tmp.md 多了 save_step.md 與 obsidian_link.py 兩個相依檔，多數 skill 的 README 沒有列。
  - 各 skill 中途「…, and stop」的句子沒有逐一改寫，靠通則涵蓋；與通則矛盾的地方由 check-skill 的 1.4 指出，例如 asd-ste 的 Step 7。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些 skill 寫 run record、哪些有中文版、哪些已有類似的規則。

### 收集的資料

- 寫在「背景」。

### 要問使用者的問題

- ✅ 通則加在哪裡、現有 skill 怎麼跟上、check-skill 要不要加 criterion、與 Task 236 的關係、何時做。

### 使用者的回答

- 2026-12-13 的 5 題：
  - 只加在 SKILL-tmp.md 的 `# MUST FOLLOW`；save_step.md 與 save_step.py 不動。
  - 本 task 一起改 common 的每個用 save_step.py 的 skill；asd-ste 與 gen-rsdc-skill 已有類似的規則，改成一致；中文版照 chinese 的流程。
  - check-skill 不另加 criterion，靠 template 對齊的 check 1。
  - 與 [[Task 236]] 各自進行。
  - 建立之後馬上做。
- 沒有問每一步是否 commit：照 Task 236 的做法，每一步 commit 一次。

## 4. 要做的

- ✅ Step 1 - SKILL-tmp.md 與 SKILL-tmp-tw.md 的 `# MUST FOLLOW` 加通則；commit。
- ✅ Step 2 - 沒有中文版的 9 個 skill 加通則：ask-note、build-bundle、check-wiki-doc、clean-checkpoints、explain-findings、reformat-md、write-note-new-files、write-note、write-topic；commit。
- ✅ Step 3 - 有中文版的 12 個 skill 加通則，中文版照 chinese 的流程：asd-ste、c4、check-md-deps、check-rsdc、check-skill、chinese、compile-skill、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-dodo-ctl、reduce-md；commit。
- ✅ Step 4 - CHANGES.md 加一筆；寫結論，結案。

## 5. 驗證

- 每個改過的 skill，`run_skill_checks.py` 沒有 `[FAIL]`；中文版的 `check_parity` 與 `diff_md --verify` 沒有失敗。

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
  - [[Task 236]] 查 asd-ste 的 1.1 時，發現其他 skill 中途停下也不存原因；使用者要另開 task 在 template 加通則。
  - 使用者問沒有 step file 的 skill 怎麼辦，以及只加在 save_step.md 會不會改到 save_step.py；問了 5 題，建立之後馬上做。
- Step 1：template
  - SKILL-tmp.md 的 `# MUST FOLLOW` 加了兩行；第一版的 reason 與當動詞的 save 不在 STE 核可字裡，改成 cause 與 runs。
  - 中文版照 chinese run 261213.18 改。
- Step 2：沒有中文版的 9 個 skill
  - subagent 加了通則、重記 README 的相依檔；check-wiki-doc 是中文的 SKILL.md，照 template 中文版的寫法。
  - 第一次 commit 被 hook 擋下：一行「No change:」寫錯了對象。
- Step 3：有中文版的 12 個 skill
  - asd-ste 與 gen-rsdc-skill 原有的停止規則併進通則；中文版照 chinese run 261213.19 到 261213.30 改。
  - compile-skill 的 `[[SkillCompiler-RSDC]]` 沒有重記；imp-dodo-ctl 有一個本來就有的 rule 3 FAIL。
- Step 4：CHANGES.md 與結案
  - CHANGES.md 加一筆給 Forge；沒做的事列在結論。

#### 當天成果

- 狀態：完成——SKILL-tmp.md 與 common 的 21 個 skill 都有了停下時以 `--stopped` 存檔的通則；沒做的事列在結論
- commit：`a3d7f7ee`（Step 1）、`fe9beb7d`（Step 2）、`c974591d`（Step 3）。

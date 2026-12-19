# Task 243 - 取消 run step N：11 個 skill、SKILL-tmp.md、gen-skill 與 check-skill 的判準

**Status**：
- 完成——common 的 skill、SKILL-tmp.md、gen-skill 與 check-skill 都不再提 `run step N`；拆成兩個指令的 skill，第一個指令跑完都是 completed。

**Goal**：
- common 的 skill 都不再支援 `run step N`，SKILL-tmp.md、gen-skill 與 check-skill 也不再提它。
  - 本 task 改 5 個還支援它的 skill：c4、chinese、clean-checkpoints、imp-app、reformat-md。
  - compile-skill 與 gen-rsdc-skill 已由 [[Task 247]] 封存，check-wiki-doc 本來就不支援，本 task 不改它們的支援。
  - SKILL-tmp.md 與各 skill 都拿掉「This skill has no `run step N` selector」那一句；reduce-md 的那一句由 [[Task 241]] 拿掉。
  - asd-ste、reduce-md 與 explain-findings 由 [[Task 240]]、[[Task 241]] 與 [[Task 242]] 改成兩個指令時各自拿掉，本 task 不改。
  - 例外：asd-ste 剩下的 5 個檔由本 task 改，[[Task 240]] 結案時交來。

**Raised**：
- 2026-12-13，[[Task 239]] 評估支援 `run step N` 的 skill 之後，使用者決定開本 task。

**Depends on**：
- [[Task 240]]
- [[Task 241]]
- [[Task 242]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 239]] - 評估支援 run step N 的長 skill 能否切成小 skill，目標是取消 run step N | 本 task 由它的評估與使用者的決定開出。 |
| [[Task 240]] - asd-ste 改成兩個指令：產生草稿與 review page，看過之後再取代原檔 | 它結案時，把 asd-ste 剩下的 `run step N` 交給本 task。 |
| [[Task 247]] - 封存 compile-skill 與 gen-rsdc-skill，取消 Task 72 | 它把 compile-skill 與 gen-rsdc-skill 封存，所以它們不在本 task 的範圍。 |
| [[Task 252]] - 用 imp-app 取代 imp-dodo-ctl：DodoCtl 交給 imp-app，舊 skill 封存 | 它把 imp-dodo-ctl 封存，所以 imp-dodo-ctl 不在本 task 的範圍。 |
| [[Task 236]] - 處理 recheck-skills 第一次執行的 finding：build-bundle、asd-ste、reformat-md | 它的 asd-ste 1.9 與 reformat-md 1.4 交給本 task；取消 `run step N` 之後它們就不成立。 |

## 1. 背景

- 2026-12-13，12 個 skill 支援 `run step N`；imp-dodo-ctl 已由 [[Task 252]] 封存，所以剩 11 個。
- 從 2026-11-14 有執行紀錄以來，`run step N` 實際使用 0 次。
- 只有 asd-ste、reduce-md 與 explain-findings 要等使用者在 review page 回答，由 [[Task 240]]、[[Task 241]] 與 [[Task 242]] 改成兩個指令，也各自拿掉 `run step N`；其他 8 個不切，由本 task 拿掉。
- 還要改的地方：SKILL-tmp.md（預設已是不支援）、gen-skill 的 `run-step-n.md`、check-skill 的 criterion 1.4 與 1.17，以及各 skill 的 README 與中文版。

### 白話說明

`run step N` 讓 skill 從某一步接著做，但沒有人用，又讓每個 skill 都要寫一段接續的規則。
等三個需要等回答的 skill 改成兩個指令之後，就把它從所有 skill 與規則裡拿掉。
一句話：從所有 skill 與規則拿掉 `run step N`。

## 2. 結論

- common 的 skill 都不再支援 `run step N`：要重做某一步，就整次重跑；拆成兩個指令的 skill，第二個指令接續同一次執行。
  - c4、chinese、clean-checkpoints、imp-app、reformat-md 拿掉支援；SKILL-tmp.md 與 13 個 skill 拿掉「沒有 `run step N`」那一句，reduce-md 的由 [[Task 241]] 拿掉。
  - gen-skill 不再問，`run-step-n.md` 刪掉；check-skill 的 criterion 1.4、1.9、1.17 不再提它。
  - save_step、run-data-rules 與 asd-ste 剩下的檔改以 asd-ste 的 `replace` 舉例。
- asd-ste、explain-findings 與 reduce-md 的第一個指令跑完都是 `completed`，第二個指令以 `--prompt` 再打開那次執行。
- 驗證：`git grep -E "run step [0-9N]|run-step-n"` 在 common 只找到 CHANGES.md 的舊紀錄與測試資料（`test_check_rsdc_files` 裡封存前的 compile-skill、`test_save_step.py` 的 prompt 字串），照回答不改。
  - 每一步的 parity、`lint_skill.py` 與改到的 script 的測試都通過；CHANGES.md 加了 2026-12-15 的一項。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 8 個 skill 的 SKILL.md、README 與中文版提到 `run step N` 的每一處；表 1 只有次數。
- ✅ `run-step-n.md`、SKILL-tmp.md、criterion 1.4 與 1.17 各自要刪什麼，以及誰引用它們。

### 收集的資料

- 2026-12-14 以 `grep -i "run step"` 數各 skill 的 `.md`，還沒逐處讀過：

**表 1：各 skill 提到 run step 的次數**

| Skill | 次數 | 由誰拿掉 |
| --- | --- | --- |
| gen-rsdc-skill | 45 | 本 task |
| c4 | 22 | 本 task |
| compile-skill | 22 | 本 task |
| chinese | 18 | 本 task |
| imp-app | 14 | 本 task |
| clean-checkpoints | 9 | 本 task |
| reformat-md | 5 | 本 task |
| check-wiki-doc | 1 | 本 task |
| asd-ste | 2 | 本 task（[[Task 240]] 交來） |
| reduce-md | 2 | [[Task 241]] |
| explain-findings | 0 | [[Task 242]] |

- asd-ste 的 SKILL.md 與 README 已由 [[Task 240]] 拿掉 `run step N`；表 1 的 2 次在 ste-custom.md 與它的中文版。
  - 連同 script，[[Task 240]] 留下 5 個檔、共 7 處：`references/ste-custom.md` 與 `ste-custom-tw.md` 各 2 處，`scripts/draft.py`、`make_review.py` 與 `review_server.js` 各 1 處。
  - 它們還寫著以 `run step 3` 重新檢查草稿、以 `run step 6` 重做 review page；[[Task 240]] 改成 `draft.py recheck` 與 `draft` command。
- 三個改成兩個指令的 skill，第一個指令跑完時，run record 的寫法不一致：
  - asd-ste 的 `draft` 與 explain-findings 的 `page` 不以 `--last` 存檔，run record 是 `result: stopped`，等第二個指令以 `--last` 存檔才變成 `completed`。
  - reduce-md 的 `mark` 在 Step 3 以 `--last` 存檔，跑完就是 `completed`，`cut` 再以 `--last` 存 Step 4。
- 這 11 個 skill 之外，約 37 個檔也提到 `run step` 或 `run-step-n`：
  - 規則與共用 script：`md-style.md`、`run-data-rules.md`、`save_step.py` 與它的 `.md`，以及 `test_check_md_style.py`、`test_check_rsdc.py`、`test_save_step.py`。
  - check-skill：SKILL、README、`checking-criteria.md`、`scan_skill.py` 與 `test_scan_skill.py`。
  - gen-skill：SKILL、README 與 `run-step-n.md`；`SKILL-tmp.md`。
  - 其他 skill：ask-note、build-bundle、check-md-deps、check-rsdc、gen-rsdc-app、write-note、write-note-new-files、write-topic。
  - 中文版各自另算；有些可能只是「執行某一步」的一般用語，要讀過才知道。
- 2026-12-14 以 `run step [0-9N]` 與 `run-step-n` 再找一次，只算真的指這個選擇子的地方：
  - compile-skill 與 gen-rsdc-skill 已由 [[Task 247]] 搬到 `skill-groups/archived`；check-wiki-doc 的 1 處是「沒有 `run step N`」那一句。
  - 所以還支援它的只有 c4、chinese、clean-checkpoints、imp-app、reformat-md。
  - 「This skill has no `run step N` selector」那一句在 SKILL-tmp.md 與 12 個 skill：ask-note、build-bundle、check-md-deps、check-rsdc、check-skill、check-wiki-doc、gen-rsdc-app、gen-skill、reduce-md、write-note、write-note-new-files、write-topic，有中文版的也有。
  - gen-skill 在 Step 1 問要不要 `run step N`，Step 3 照 `run-step-n.md` 加段落；check-skill 的 criterion 1.4、1.9、1.17 與另外 2 處提到它。
  - `save_step.py` 與 `save_step.md` 以 `run step N` 舉例說明 `--prompt` 與 `--run` 一起用；這個功能兩個指令的 skill 也在用，要留著。
  - `run-data-rules.md` 1 處；gen-rsdc-app 在一個 step 叫 `/chinese … run step 3`；`scan_skill.py` 的註解以它當例子。
  - CHANGES.md 的舊紀錄、封存的 skill、測試裡的 prompt 字串與 fixture 也提到它。

### 要問使用者的問題

- ✅ 刪掉 `run-step-n.md` 還是留一份說明為什麼不支援；check-skill 要不要判「還提到 `run step N`」。
- ✅ 11 個 skill 之外約 37 個檔提到 `run step`（見收集的資料）：哪些要改，要不要加進 Goal。
- ✅ 第一個指令跑完時，run record 的 `stopped` 與 `completed` 要不要統一（見收集的資料）；要的話，統一成哪一種、在本 task 做還是另開 task。

### 使用者的回答

- 範圍：只改 c4、chinese、clean-checkpoints、imp-app、reformat-md；封存的 skill 不動。
- 現在開始，不等 [[Task 241]]；本 task 不碰 reduce-md。
- 「This skill has no `run step N` selector」那一句，SKILL-tmp.md 與所有 skill 都拿掉；reduce-md 的由 [[Task 241]] 拿掉。
- 刪掉 `run-step-n.md` 與中文版；gen-skill 不再問，也不寫那一句。
- check-skill 的 1.4、1.9、1.17 與其他提到的地方都拿掉 `run step N`，不加新檢查。
- 改 `save_step.py` 與 `.md`、`run-data-rules.md`、gen-rsdc-app 的 `/chinese … run step 3`、`scan_skill.py` 的註解；CHANGES.md 的舊紀錄、封存的 skill 與測試資料不動。
- 統一成 reduce-md 的做法：第一個指令的最後一步以 `--last` 存檔；本 task 改 asd-ste 與 explain-findings。
- 8 個 step，每個 step 一個 commit；由這個 session 依序做。
- 每個 skill：README 與中文版跟著改，twin 照 chinese skill 跑 `check_parity.py`，跑 `lint_skill.py`，改到 script 就跑它的測試。

## 4. 要做的

- ✅ Step 1 - 收集資料、問完問題，寫出要做的 step。
- ✅ Step 2 - c4、chinese、clean-checkpoints、imp-app、reformat-md 拿掉 `run step N` 的支援與那一句，README 與中文版跟著改。
- ✅ Step 3 - SKILL-tmp.md 與中文版拿掉那一句；gen-skill 不再問，刪掉 `run-step-n.md` 與中文版，README 跟著改。
- ✅ Step 4 - check-skill：criterion 1.4、1.9、1.17 與其他提到的地方拿掉 `run step N`，SKILL.md 與 README 跟著改。
- ✅ Step 5 - 其他 skill 拿掉那一句：ask-note、build-bundle、check-md-deps、check-rsdc、check-wiki-doc、gen-rsdc-app、write-note、write-note-new-files、write-topic。
- ✅ Step 6 - `save_step.py` 與 `.md`、`run-data-rules.md`；asd-ste 剩下的 5 個檔。
- ✅ Step 7 - asd-ste 的 `draft` 與 explain-findings 的 `page`，最後一步以 `--last` 存檔。
- ✅ Step 8 - 驗證、CHANGES.md 加一項、結案。

## 5. 驗證

- ✅ `git grep -E "run step [0-9N]|run-step-n"` 在 common 只找到 CHANGES.md 的舊紀錄與測試資料；reduce-md 的那一句 [[Task 241]] 已經拿掉。
- ✅ asd-ste 的 `draft` 與 explain-findings 的 `page` 最後一步以 `--last` 存檔，run record 是 `completed`；再打開由 `test_save_step.py` 的 `case_step_0_reopen` 涵蓋。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 拿掉 `run step N` 的做法與每個檔改了什麼：都在 commit 與 CHANGES.md 裡。

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task
  - [[Task 239]] 評估支援 `run step N` 的 skill，使用者選了做法，開本 task。
- reduce-md 由 Task 241 拿掉
  - [[Task 241]] 改成兩個指令時，使用者決定順便拿掉 reduce-md 的 `run step N`；本 task 不用再改 reduce-md。

#### 當天成果

- 狀態：尚未開始——由 [[Task 239]] 開出，做法已定；還沒有收集資料。
- commit：411b09a1，[[Task 239]] 結案的 commit。

### 2026-12-14

#### 當天摘要

- 更新
  - 問了兩輪 6 題，都選建議：Goal 縮成 8 個 skill，三個改成兩個指令的 skill 由各自的 task 拿掉。
  - Related 加 [[Task 252]]；收集的資料加表 1 與範圍外約 37 個檔，要問的問題加一題。
- 接下 Task 240 的交接
  - [[Task 240]] 結案時，把 asd-ste 剩下 5 個檔的 `run step N` 交給本 task；問了兩輪 7 題，都選建議。
  - Goal 加一句例外，表 1 的 asd-ste 改成本 task；Related 加 [[Task 240]]。
  - 收集的資料加上三個 skill 的 run record 寫法不一致，要問的問題加一題。
- Step 1：收集資料與問問題
  - 還支援 `run step N` 的只剩 5 個 skill：compile-skill 與 gen-rsdc-skill 已由 [[Task 247]] 封存，check-wiki-doc 本來就不支援。
  - 問了三輪 11 題：那一句「沒有 `run step N`」選了全部拿掉，其餘都選建議。
  - 傳訊息給 SG 1，請 [[Task 241]] 拿掉 reduce-md 的那一句；「要做的」寫出 8 個 step。

#### 當天成果

- 狀態：進行中——資料收齊、問完三輪 11 題，「要做的」寫出 8 個 step；下一步是 Step 2，改五個 skill。
- commit：38be26a0（更新）、d1662325（Step 1）。

### 2026-12-15

#### 當天摘要

- Step 2：五個 skill 不再支援 `run step N`
  - c4、chinese、clean-checkpoints、imp-app、reformat-md 拿掉 terminology、MUST FOLLOW、Prompt Example 與 Step 0 的解析，中文版一起改。
  - commit 先等別的 session 清空 index，再被 hook rule 13 擋下：改過的 twin 要有完成的 chinese run record，補上之後通過。
- Step 3 與 Step 4：模板、gen-skill 與 check-skill
  - SKILL-tmp.md 拿掉那一句，gen-skill 不再問，`run-step-n.md` 刪掉。
  - check-skill 的 criterion 1.4、1.9、1.17 不再提它；`scan_skill.py` 的註解也在這一步改。
- Step 5 與 Step 6：其他檔
  - 9 個 skill 拿掉那一句；gen-rsdc-app 的 `/chinese … run step 3` 在同一個檔，也在 Step 5 改。
  - save_step、run-data-rules 與 asd-ste 剩下的 5 個檔改以 asd-ste 的 `replace` 或 Step 3 說明。
- Step 7 與 Step 8：`--last` 與結案
  - asd-ste 的 Step 6 與 explain-findings 的 Step 3 以 `--last` 存檔，和 reduce-md 一樣。
  - 驗證 `git grep` 只剩舊紀錄與測試資料；CHANGES.md 加一項，結案。

#### 當天成果

- 狀態：完成——common 的 skill、SKILL-tmp.md、gen-skill 與 check-skill 都不再提 `run step N`；拆成兩個指令的 skill，第一個指令跑完都是 completed。
- commit：ca2ad8f7（Step 2）、801216ff（Step 3）、c493c30d（Step 4）、46c112e4（Step 5）、89940be5（Step 6）、b168b6e0（Step 7），以及結案的這一個。

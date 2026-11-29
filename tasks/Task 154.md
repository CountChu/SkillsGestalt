# Task 154 - task 檔的清單改用 ⬜ 與 ✅，不用 [ ] 與 [x]

**Status**：
- 完成——152 個 task 檔改用 ⬜、🔄、✅ 與 ⊘，check_tasks.py 擋下清單開頭的 `[ ]` 與 `[x]`；完成的 [[Task 101]]、[[Task 109]] 與 [[Task 111]] 各留一個 ⬜，當作提醒

**Goal**：
- task 檔的清單項目不再用 `[ ]` 與 `[x]`：
  - 沒完成的項目寫 `- ⬜ …`，完成的寫 `- ✅ …`。
  - task-rules.md、它的中文版與 Task-tmp.md 都照這個寫法。
  - check_tasks.py 擋下 task 檔裡的 `[ ]` 與 `[x]`。
- 現有的 task 檔都換成新的寫法，Forge 從 CHANGES.md 知道要跟著換。

**Raised**：
- 2026-11-19，使用者指出 Markdown 裡的 `[ ]` 與 `[x]` 會畫出刪除線，要改用 ✅。

**Depends on**：
- [[Task 150.2]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 150]] - 評估把已完成的舊格式 task 轉成 Task-tmp.md 格式的轉換 script | 它的轉換 script 照 Task-tmp.md 寫出 `[ ]` 與 `[x]`，要跟著改 |
| [[Task 121]] - 寫清楚 asd-ste 審閱頁面上 review status 的意思 | asd-ste 的 review status 也寫成 `[ ]`、`[v]`、`[?]`、`[x]`，是另一種標記，本 task 不動 |

## 1. 背景

- [task-rules.md](../skill-groups/common/rules/task-rules.md) 第 231–232 行規定「4. 要做的」寫成 `- [ ] Step N - <work>`，完成時改成 `[x]`；它的中文版 [task-rules-tw.md](../skill-groups/common/rules/task-rules-tw.md) 同樣兩行。
- [Task-tmp.md](../skill-groups/common/templates/Task-tmp.md) 的「要收集的資料」「要問使用者的問題」與「4. 要做的」三處都用 `- [ ]`。
- 大約 91 個 task 檔用到 `- [ ]` 或 `- [x]`；task 以外的 Markdown 沒有用到。
- 使用者看的地方會把完成的項目畫出刪除線，讀不清楚。
- 表 1 是使用者在建立時的決定。

**表 1：建立時的決定**

| 問題 | 決定 |
| --- | --- |
| 沒完成的項目用什麼 | ⬜，和 task-summary 的圖例一致 |
| 範圍 | 規則、template、check_tasks.py 的檢查與現有的 task 檔 |
| 規則寫在哪裡 | task-rules.md |
| 編號與分組 | Task 154，表 2.5「task 與發佈的 script」 |
| CHANGES.md | 記一則，在「要做的」裡列一步 |
| 進度 | 只建立，使用者說開始再做 |

## 2. 結論

- [task-rules.md](../skill-groups/common/rules/task-rules.md) 與中文版：清單的每一項以 ⬜、🔄、✅ 或 ⊘ 開頭，⊘ 後面寫原因；不用 `[ ]` 與 `[x]`，因為 Obsidian 把完成的項目畫上刪除線。
- [Task-tmp.md](../skill-groups/common/templates/Task-tmp.md) 的三處清單改成 `- ⬜`；[CHANGES.md](../skill-groups/common/CHANGES.md) 記一則，告訴 Forge 怎麼換。
- 新的 `replace_task_boxes.py` 換掉 152 個 task 檔的方框，見表 2；完成或取消的 task 裡剩下的 ⬜ 由使用者逐項判斷。
- [check_tasks.py](../skill-groups/common/scripts/check_tasks.py) 的第 22 項檢查：清單項目以 `[ ]` 或 `[x]` 開頭就 FAIL；fenced block、inline code 與行中的不算。
- commit 4f28e45e、96497a75 與 19a66349，都只在本地。

**表 2：換掉的方框**

| 項目 | 數量 |
| --- | --- |
| 換掉的 task 檔 | 152，[[Task 66]] 在它的 session 結案之後才換 |
| `[x]` → ✅ | 820 |
| `[ ]` → ⬜ | 131 |
| 完成的 task 裡 ⬜ → ✅（已經做了或問題已回答） | 17 |
| ⬜ → ⊘ 並寫原因 | 31，其中 21 個是取消的 task |
| 完成的 task 裡留著 ⬜ | 3：[[Task 101]] Step 1、[[Task 109]] Step 4、[[Task 111]] Step 4 |
| 改成 inline code、不是方框 | 1：[[Task 121]] 第 74 行 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個用到 `[ ]` 或 `[x]` 的 task 檔與行數，以及有沒有不在清單開頭的用法，例如表格或 inline code 裡的 `[ ]`。
- ✅ check_tasks.py、[[Task 150]] 的轉換 script 與其他 script 有沒有讀或寫 `[ ]` 與 `[x]`。
- ✅ 刪除線是在哪裡出現的，換成 ⬜ 與 ✅ 之後會不會有別的問題。

### 收集的資料

- 清單開頭的方框在 147 個 task 檔：`- [ ]` 142 行，`- [x]` 782 行；有縮排的只在 1 個檔，沒有編號清單用方框。
- 不在清單開頭的用法：
  - [[Task 121]] 寫的是 asd-ste 審閱頁面的 review status `[ ]`、`[v]`、`[?]`、`[x]`；asd-ste 的 SKILL pair、ReviewPage-RSDC pair 與 `make_review.py`、`review_server.js` 也用這組標記。
  - [[Task 150]] 與 [[Task 150.2]] 用 inline code 描述舊的寫法；[CHANGES.md](../skill-groups/common/CHANGES.md) 第 118 行是當時那一則。
- task 以外用到方框的規則與 template 只有 task-rules.md 與中文版的第 231–232 行，以及 Task-tmp.md 的第 36、44 與 52 行。
- check_tasks.py 與 check_chores.py 都不讀也不寫方框；repo 裡沒有 [[Task 150]] 的轉換 script。
- [[Task 150.2]] 的 session 正在把已完成的 task 檔的「要做的」改成 `- [ ] Step N`，做完的打 `[x]`；寫這段時有 171 個 task 檔還沒 commit。
- repo 的根目錄有 `.obsidian/`；刪除線是 Obsidian 畫打勾項目的方式。
  ⬜、🔄、✅ 與 ⊘ 都是一般文字，不會畫成方框，也不會有刪除線；task-summary 的圖例已經用這四個。

### 要問使用者的問題

- ✅ 一個 step 做到一半時，要不要用 🔄。
- ✅ 跳過或取消的項目用什麼，例如 ⊘。
- ✅ 和 [[Task 150.2]] 怎麼銜接。
- ✅ 舊檔用 script 一次換，還是分批。
- ✅ 不是清單方框的用法怎麼辦。
- ✅ check_tasks.py 的新檢查擋什麼。
- ✅ commit 怎麼分。

### 使用者的回答

- 做到一半用 🔄，和圖例一致。
- 取消或跳過用 ⊘，後面寫原因。
- 本 task 等 [[Task 150.2]] 完成再換；Depends on 加上它，兩個 session 不改同一批檔。
- 舊檔用 script 一次換，先試 3 份；完成或取消的 task 裡剩下的 `[ ]` 列出來，由使用者判斷是 ⊘ 還是 ⬜。
- 不是清單方框的用法都不動：asd-ste 的 review status、inline code 裡的描述與 CHANGES.md 的舊則。
- check_tasks.py 對清單項目開頭（含縮排）的 `[ ]` 與 `[x]` 報 FAIL；inline code 與文字裡的不算。
- 兩個 commit：一個是規則、template、check_tasks.py 與 CHANGES.md，一個是換掉的舊檔。

## 4. 要做的

- ✅ Step 1 - 確認 [[Task 150.2]] 已完成，`git status` 沒有別的 session 還沒 commit 的 task 檔。
- ✅ Step 2 - [task-rules.md](../skill-groups/common/rules/task-rules.md) 第 231–232 行改寫：
  - 「4. 要做的」每項寫成 `- ⬜ Step N - <work>`；做到一半改成 🔄，完成改成 ✅，取消改成 ⊘ 並在後面寫原因。
  - 「3. 規劃」的「要收集的資料」與「要問使用者的問題」也用同樣的四個符號。
  - 寫明 task 檔不用 `[ ]` 與 `[x]`，因為 Obsidian 會把打勾的項目畫成刪除線。
  - 中文版走 chinese skill；parity 0 failure，`diff_md.py --verify` 通過。
- ✅ Step 3 - [Task-tmp.md](../skill-groups/common/templates/Task-tmp.md) 第 36、44 與 52 行的 `- [ ]` 改成 `- ⬜`。
- ✅ Step 4 - [check_tasks.py](../skill-groups/common/scripts/check_tasks.py) 加一條檢查：清單項目開頭（含縮排）的 `[ ]` 與 `[x]` 報 FAIL，列出檔名與行號；inline code 與文字裡的不算。
  - 試一個故意寫了 `- [ ]` 與縮排的 `- [x]` 的暫存檔，報 FAIL；寫在 inline code 裡的不報。
- ✅ Step 5 - [CHANGES.md](../skill-groups/common/CHANGES.md) 記一則：Forge 的 task 檔照新規則換掉方框，可以用 Step 6 的 script；換之前 check_tasks.py 會報 FAIL。
  - Step 2 到 5 是第一個 commit；check_tasks.py 在舊檔換掉之前會 FAIL，所以 Step 6 與 Step 7 接著在同一次做。
- ✅ Step 6 - 新增換舊檔的 script，放在 `skill-groups/common/scripts/`，讓 Forge 也能用：
  - 只換清單項目開頭的方框：`[x]` 換成 ✅，`[ ]` 換成 ⬜；inline code 與文字裡的不換。
  - 列出完成或取消的 task 裡剩下的 ⬜，讓使用者判斷是 ⊘ 還是 ⬜。
  - 先試 3 份：一份進行中、一份完成、一份有縮排的方框；給使用者看過再往下。
- ✅ Step 7 - 對所有 task 檔跑 Step 6 的 script，照使用者的判斷改 ⊘；跑 check_tasks.py 與 md-style；第二個 commit。
  - 結果記在日誌的一個 topic。

## 5. 驗證

- task 檔裡沒有 `- [ ]` 與 `- [x]`。
  結果：通過；第 22 項檢查對 152 個檔都沒有報出。
- check_tasks.py 對一個故意寫了 `- [ ]` 的 task 檔報 FAIL，對換好的檔都是 PASS。
  結果：通過；在一份副本的 task 檔裡寫進 `- [ ]` 與縮排的 `- [x]`，兩行都報 FAIL，inline code 與 fenced block 裡的不報；repo 的檔 23 項都通過。
- task-rules.md 與中文版的 parity 是 0 failure。
  結果：通過，chinese run 261119.109。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 對 CHANGES.md 跑 md-style，會連原本就有的句子一起拆開（這次是 32 句）；只加一則時，從 HEAD 重建、只放進新的那一則。
- 另一個 session 還沒 commit 它的 task 檔時，新的檢查先寫在 scratchpad 的副本試，等那個檔換好再放進 repo，別的 session 跑 check_tasks.py 才不會看到 FAIL。

## 7. 日誌

### 2026-11-19

#### 當天摘要

- 建立 task
  - 使用者指出 `[ ]` 與 `[x]` 會畫出刪除線，要改用 ✅；問了 6 個問題，決定見表 1。
- 規劃
  - 收集了方框的用法：147 個 task 檔，`- [ ]` 142 行、`- [x]` 782 行；[[Task 150.2]] 正在寫同樣的方框。
  - 問了使用者 7 個問題，答案在「使用者的回答」；Depends on 加上 [[Task 150.2]]，「要做的」寫成 7 步。
- 動手
  - [[Task 150.2]] 完成之後，問了使用者 6 個問題，都選建議的做法；答案見 2026-11-20 的「判斷剩下的 ⬜ 與換舊檔」。
  - Step 2：task-rules.md 與中文版寫出四個圖示與理由，chinese run 261119.109；clean-checkpoints 與 write-topic 的 README 重記 task-rules.md。
  - Step 3 與 Step 5：Task-tmp.md 的三處清單，以及 CHANGES.md 的一則。
  - Step 4 與 Step 6：第 22 項檢查寫在 scratchpad 的副本；新增 `replace_task_boxes.py`，[[Task 85]]、[[Task 66]] 與 [[Task 97.4]] 的副本試做，只有方框那幾行變了。
  - 這些修改當天都還沒 commit。

#### 當天成果

- 狀態：尚未開始——規劃完成，「要做的」寫好了；等 [[Task 150.2]] 完成再開始
- task 建立，規劃完成：資料、7 個問題的答案與 7 步的「要做的」。
- commit 3ed0994 與 201fd69，都只在本地。

### 2026-11-20

#### 當天摘要

- 判斷剩下的 ⬜ 與換舊檔
  - 對全部的檔試跑，完成或取消的 task 裡剩下 52 個 ⬜；取消的 task 的 21 個與 [[Task 23]] 的兩個改成 ⊘。
  - 其他 29 個由一個 subagent 逐份讀檔、看 commit 判斷；抽查它引的 7 個 commit 都對得上，使用者再答了 4 個問題。
  - [[Task 66]].md 當時有另一個 session 的修改，先換其他 151 個檔；941 行都只換了方框或加上原因。
  - [[Task 66]] 結案（8e6a343f）之後換掉它的 11 個方框，第 22 項檢查放進 check_tasks.py；副本裡寫進的方框都報 FAIL，inline code 與 fenced block 裡的不報。
- 結案
  - 使用者要完成本 task；問了 6 個問題：Status 寫出結果與留下的 3 個 ⬜，不另開 task 接手；「不算知識」寫兩點；結論只補上最後一個 commit。

#### 當天成果

- 狀態：完成——152 個 task 檔改用 ⬜、🔄、✅ 與 ⊘，check_tasks.py 擋下清單開頭的 `[ ]` 與 `[x]`；完成的 [[Task 101]]、[[Task 109]] 與 [[Task 111]] 各留一個 ⬜，當作提醒
- task-rules.md 與中文版、Task-tmp.md、CHANGES.md 與 `replace_task_boxes.py`；152 個 task 檔換好，數量見表 2。
- check_tasks.py 的第 22 項檢查；repo 的檔 23 項都通過。
- 完成或取消的 task 裡的 52 個 ⬜：17 個 ✅、31 個 ⊘ 並寫原因、3 個留 ⬜、1 個改成 inline code。
- commit 4f28e45e、96497a75、19a66349 與結案的這一個，都只在本地。

### 2026-11-29

#### 當天摘要

- [[Task 158.13]] 刪掉 `replace_task_boxes.py`
  - 它是本 task 一次性用的 script，沒有別的檔提到它；結論的連結改成 inline code，因為檔已不在。

#### 當天成果

- 狀態：完成——152 個 task 檔改用 ⬜、🔄、✅ 與 ⊘，check_tasks.py 擋下清單開頭的 `[ ]` 與 `[x]`；完成的 [[Task 101]]、[[Task 109]] 與 [[Task 111]] 各留一個 ⬜，當作提醒
- 結論裡 `replace_task_boxes.py` 的連結改成 inline code。

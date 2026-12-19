# recheck-skills - 定期以 check-skill 檢查每個 skill

**Status**：使用中——有 stale skill 時，照優先序以 check-skill 檢查一批 3 個，只更新 Skills Dashboard，不改 skill。
**Started**：2026-12-13，Skills Dashboard 上的結果會隨 skill、template 與 check-skill 的準則修改而過時，要有人定期重查；由 [[Task 54]] 建立。
**When**：`stale_skills.py list` 列出 stale skill
**Private**：只有 SkillsGestalt 做——它檢查的是 common 的 skill，結果寫進本 repo 的 Skills Dashboard。

## 1. 目的

[Skills Dashboard](../dashboard/skills.md) 記下 check-skill 對每個 skill 最新的檢查結果。
skill 本身、它依據的 template 或 check-skill 的準則一改，舊的結果就不再說明現在的 skill。
本 chore 找出這些 stale skill，一次查一小批，讓儀表板上的結果保持最新。

## 2. 何時要做

- 從根目錄跑 `python {skillGroups.common}/scripts/stale_skills.py list --group-dir {skillGroups.common} --dashboard dashboard/skills.md --fingerprints dashboard/skill-fingerprints.json`。
  它印出 `stale: 0 of ...` 就不必做；否則照它的優先序列出 stale skill，最後一行是這一批。
- 優先序：
  1. 儀表板沒有它的列。
  2. 它的列的 Needs check 打勾。
  3. `dashboard/skill-fingerprints.json` 沒有它的指紋。
  4. skill 資料夾的檔在記下指紋之後改過。
  5. 共用檔在記下指紋之後改過：`SKILL-tmp.md`、`README-tmp.md`、`skill-writing.md` 與 check-skill 的 `checking-criteria.md`。
  - 同一級裡，Checked 最舊的先查，再依名稱。
- 不比 git 的日期：每次 [[publish-gestalt]] 之後，work branch 從快照重新開始，每個檔在 git 裡的日期都變成快照那天。
  所以查完一個 skill 就記下它的內容指紋，之後比的是指紋。
- 使用者要求時也做。

## 3. 怎麼做

1. 確認在 work branch 上，`git status` 沒有本 chore 會改到的檔：`dashboard/skills.md` 與 `dashboard/skill-fingerprints.json`。
2. 跑「何時要做」的 `list`，取最後一行的這一批，預設 3 個。
3. 每個 skill 跑一次 check-skill，例如 `/check-skill build-bundle`，做全部的 check，不指定 criterion。
   - 只跑到 Step 5：報告寫好、儀表板更新了就停，不回答報告，所以 Step 6 不改 skill。
   - 要改的 finding 記進 step 7 建立的 task，由使用者看報告之後在那個 task 裡決定。
   - 一個 skill 一次 run，所以中途停下時，已查完的 skill 仍有結果。
4. 每查完一個 skill，就記下它的指紋：`python {skillGroups.common}/scripts/stale_skills.py record --group-dir {skillGroups.common} --fingerprints dashboard/skill-fingerprints.json --skill <name>`。
   check-skill 停在 Step 5 之前的 skill 不記，下次仍會列出。
5. 再跑一次 `list`，記下還剩幾個 stale skill。
6. 在摘要表 `## 執行紀錄` 的 `### recheck-skills` 下記一筆：查了哪些 skill、各自的 run 編號與 Verdict、還剩幾個 stale skill；摘要表的「上次執行」改成當天。
7. 這一批有 Verdict 不是 ✅ 0 · 0 的 skill 時，以 `new_task.py` 建立一個 task，涵蓋這一批所有有 finding 的 skill；全部是 ✅ 0 · 0 就不建。
   - 「1. 背景」的最前面放一張總覽表，照這一批查的順序，每個 skill 一列：skill、run、Verdict 與 review page。
     - review page 寫網址 `http://127.0.0.1:8792/<run>/` 與檔案路徑 `checkpoints/check-skill/<run>/review.html`；網址要 review server 在跑才開得了。
     - 報告已不在的 skill 照列，review page 寫「已不在」與原因。
   - 每個 skill 一節：run 編號、Verdict 與 `review.html` 的路徑，再從那次 run 的 `entries.json` 抄出每個 issue 與 warning，一個 finding 一列：criterion、說明與行號。
   - 「要問使用者的問題」是每個 finding 要不要修、怎麼修。
   - 照 [task-rules.md](../skill-groups/common/rules/task-rules.md) 跑 `check_tasks.py`；step 6 的那一筆記下 task 編號。
8. 以 `commit_own.py` 把 `dashboard/skills.md`、`dashboard/skill-fingerprints.json`、`dashboard/chore-summary.md`，以及 step 7 的 task 檔與 `dashboard/task-summary.md` 一起 commit，前綴是 `chore recheck-skills: `；再跑 `check_chores.py`。

### 閒置時自動跑

桌面 app 的排程工作每天凌晨 2 點醒來一次，在使用者不在時跑一批；排程由 [[Task 254]] 建立，用 Auto 模式。
條件與做法如下。

- 閒置：其他 session 都沒在跑，而且最後活動超過 30 分鐘；以 `list_sessions` 的 `isRunning`、`state` 與 `lastActivityAt` 判斷，它不列出排程的 session 自己。
- 額度：`get_usage` 的 5 小時用量 < 50%，而且每週用量 < 70%。
  - `get_usage` 沒有 5 小時的項目時，只看每週的用量。
- 上一次的結果還沒 commit：step 1 看到 `dashboard/skills.md` 或 `dashboard/skill-fingerprints.json` 有改動，就結束，結果不會堆起來。
- 有一個條件不符合，就直接結束，什麼都不做，也不記執行紀錄。
- 照上面的 step 1 到 7 做，一批 3 個。
- 不做 step 8：不 commit；執行紀錄那一筆與 step 7 的 task 都標明「未 commit」，使用者回來審過再一起 commit。

## 4. 驗證

- 這一批的每個 skill 在儀表板上都有新的 Checked 日期，Needs check 沒有打勾。
- 這一批的每個 skill 在 `skill-fingerprints.json` 都有當天的指紋，`list` 不再列出它。
- 這一批有 finding 時，有一個 task 列出每個 finding，`check_tasks.py` PASS。
- `check_chores.py` PASS。

## 5. 與其他 task、chore 的關係

- [[Task 54]]：建立本 chore 與 `stale_skills.py`。
- [[Task 165.2]]：把 Skills Dashboard 搬進本 repo 的 `dashboard/`，本 chore 才能把結果與指紋一起 commit。
- [[publish-gestalt]]：它讓 git 的日期都變成快照那天，所以本 chore 比內容指紋。

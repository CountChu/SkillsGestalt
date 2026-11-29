# Task 158.15 - hook 擋下沒有 chinese run record 的 twin 變更

**Status**：
- 完成——commit-msg 的規則 13 擋下沒有 chinese run 的 twin 變更，`No chinese run:` 行是例外；gen-skill 指向它，CHANGES.md 告訴 Forge。

**Goal**：
- commit 改到一份 `-tw.md` 時，git hook 確認這份 twin 是 chinese skill 寫的；不是就擋下。
  - gen-skill 的 `SKILL.md` L93–95「twin 由 chinese skill 寫，不手寫」縮成一行，指向 hook 的規則。

**Raised**：
- 2026-11-28，[[Task 158.9]] 把 gen-skill 的 twin 那一列另開成 sub task

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.9]] - run record 的共用 script | 它的表 1 有 gen-skill 的 twin 那一列，使用者選了另開成本 task。 |
| [[Task 158.6]] - git hook：commit 的開頭、只 commit 自己的 hunk 與 pre-commit 檢查 | hook 的規則由它定下，本 task 加一條。 |

## 1. 背景

- 這一項來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10，[[Task 158.9]] 的表 1 也列了它：「pre-commit hook 擋沒有 chinese run record 的 twin 變更；md 只留一行」，犯過 0 次。
- [[Task 158.9]] 之後，chinese 的 run record 由共用的 step saver 寫，它的 `prompts` 記下每次叫用；hook 可以拿它對照 commit 裡的 twin。

## 2. 結論

- commit-msg 的規則 13 查 commit 裡每份新增或修改的 `-tw.md`：要有一次 completed 的 chinese run 指名它的 source，而且不早於 twin 的最後一次 commit；不然 FAIL。
- 一次性 script 改的 twin 以 commit message 的 `No chinese run: <twin> - <原因>` 通過，每份一行。
- gen-skill 的「絕不手寫 TW twins」縮成指向規則 13 的一行；CHANGES.md 告訴 Forge。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ chinese 的 run record 怎麼對應一份 twin，以及 hook 的規則 12 在哪裡加這一條。

### 收集的資料

- hook 有 12 條規則：commit-msg 的 1 到 5，pre-commit 的 6 到 12；新的一條是 pre-commit 的規則 13，寫在 `hooks.py`、`hooks.md` 與中文版、`test_hooks.py`。
- chinese 的 run record 在 `database/skill-runs/chinese/`，這個目錄在 `.gitignore` 裡，所以只在本機；hook 也在本機跑，可以讀它。
  - 479 個 run record 裡，477 個還是舊格式的單一 `prompt`，只有 1 個是新的 `prompts`：hook 要兩種都認。
  - prompt 是 `/chinese <source 的路徑>`，從 twin 的路徑去掉 `-tw` 就是 source 的路徑。
- twin 不全是 chinese 寫的：[[Task 169]] 與 [[Task 158.9]] 的一次性 script 一次改了幾十份 twin，check_parity.py 驗過但沒有 chinese 的 run record；這種 commit 會被新規則擋下。

### 要問使用者的問題

- ✅ 沒有 run record 的 twin 變更是 FAIL 還是 WARN；手改一個字的 twin 要不要例外。

### 使用者的回答

- 找不到 chinese 的 run record 時 FAIL；commit message 每份 twin 寫一行 `No chinese run: <twin 的路徑> - <原因>` 就放行，跟規則 4 的 No change 一樣。
- 查 repo 裡每一份 `-tw.md`，新增的 twin 也查。
- 算有 run record：chinese 的一次 run 的 prompt 指名 source，result 是 `completed`，而且 run 的日期不早於 twin 最後一次 commit 的日期；舊格式的 `prompt` 與新格式的 `prompts` 都認。
- gen-skill 的 L93–95 縮成一行，指向 hook 的規則，原因移到 `hooks.md`。

## 4. 要做的

- ✅ Step 1 - 收集資料，問使用者 6 個問題，寫出要做的。
- ✅ Step 2 - commit-msg 的新規則 13：`hooks.py` 查 commit 裡的每份 `-tw.md`，`hooks.md` 與中文版寫出規則、原因、例外與訊息，`test_hooks.py` 加對錯的 case。
- ✅ Step 3 - gen-skill 的 `SKILL.md` 與中文版：L93–95 縮成一行，指向 hook 的規則 13；README 照它的 When the Skill Is Changed 改並跑檢查。
- ✅ Step 4 - 驗證、CHANGES.md 一筆給 Forge、結案。

## 5. 驗證

- commit 一份不是 chinese 寫的 twin 時被擋下，訊息說出怎麼改；chinese 寫的 twin 照常 commit。

**表 1：驗證結果**

| 檢查 | 結果 |
| --- | --- |
| `test_hooks.py` | 43 個 case 都通過，含規則 13 的 FAIL、例外行與有 run record 的 3 個 |
| repo 上的 `SKILL-tw.md` of chinese | 今天由一次性 script 改的，被擋下 |
| repo 上的 `check_rsdc-tw.md` | 由 chinese run 261128.48 寫的，通過 |
| 本 task 的 Step 2 與 Step 3 的 commit | 改了 `hooks-tw.md`、gen-skill 的兩份 twin，以例外行通過 |
| `hooks.md` 的 `check_ste.py --ste`、`check_parity.py` 與 `--verify` | PASS、0 failure |

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-28

#### 當天摘要

- 開 task 與行號
  - [[Task 158.9]] 把表 1 的 gen-skill 一列開成本 task；gen-skill 的行號改成 L93–95。
- Step 1 完成：資料與問題
  - chinese 的 run record 只在本機，477 個是舊格式；使用者回答 6 個問題，要做的有 4 個 step。
- Step 2 與 Step 3 完成：規則 13 與 gen-skill
  - `hooks.py` 的 commit-msg 加規則 13，`hooks.md` 與中文版寫出它，`test_hooks.py` 加 3 個 case；gen-skill 的規則縮成指向它的一行。
- Step 4 完成：CHANGES.md 與結案
  - CHANGES.md 加一筆，驗證見表 1。

#### 當天成果

- 狀態：完成——commit-msg 的規則 13 擋下沒有 chinese run 的 twin 變更，`No chinese run:` 行是例外；gen-skill 指向它，CHANGES.md 告訴 Forge。
- 驗證的結果見「5. 驗證」的表 1。
- commit：`197e3b35`、`aeae43b2`、`34e54810`、`e7b6d8a9`、`7f3f52c8` 與結案的 commit，只在本機的 repository。
- 留下的：其他 session 的 agent 改 twin 時，現在要經過 chinese，或寫例外行。

### 2026-11-29

#### 當天摘要

- 只改檔頭引用區的 twin
  - [[Task 158.10]] 重記 31 份 README 的 `md-style.md` 時，5 份 README-tw 只改了檔頭引用區的一行，也被規則 13 擋下；那些行由 `depends_on.py record` 寫，沒有要翻譯的文字。
  - 規則 13 改成不查只改檔頭引用區的 twin；`hooks.md` 與中文版的例外加這一句，`test_hooks.py` 加一個 case，44 個 case 都通過。

#### 當天成果

- 狀態：完成——commit-msg 的規則 13 擋下沒有 chinese run 的 twin 變更，`No chinese run:` 行是例外；gen-skill 指向它，CHANGES.md 告訴 Forge。
- 規則 13 不再擋下只重記檔頭的 twin。

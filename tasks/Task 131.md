# Task 131 - 修正 asd-ste 的 description 長度與 depends_on.py 的記錄

**Status**：
- 完成——description 在 1024 字元以內（1023），兩份 README 重新記錄 depends_on.py，check-skill 的兩條 recommendation 也套用了，check 1 與 3 都通過。

**Goal**：
- asd-ste 的 description 縮到 1024 字元以內，每一項由 step 做到的 claim 都保留。
- asd-ste 的兩份 README 對 `depends_on.py` 重新記錄，`depends_on.py check` 都是 UNCHANGED。
- README 列的檢查與 `/check-skill asd-ste 1 3` 都通過。

**Raised**：
- 2026-11-15，[[Task 124]] 的 session 用 `scan_skill.py` 掃 asd-ste 時發現兩個問題，都不是那次改動造成的，所以另開一個 session 來修。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 124]] - 修正 check-skill run 261115.3 找到的 3 個 checker 缺陷 | 它的 session 掃 asd-ste 時發現這兩個問題，交給本 task。 |
| [[Task 123]] - 改寫 STE 檔裡的 reader | 最後一次改 asd-ste 的 SKILL.md（`5ad47e1`）；description 在那之前就是 1039 字元。 |
| [[Task 127]] - 給 check-skill 一個審核頁，在頁面上選要套用的 item | 同一天各自給 check-skill 與 check-rsdc 加審核頁；check-skill run 261115.10 的 facts file 被一個 check-rsdc 的掃描蓋掉，是同一天另一個 session 的事。 |
| [[Task 125]] - 給 check-rsdc 一個審核頁，在頁面上選要套用的 item | 同一天各自給 check-skill 與 check-rsdc 加審核頁；check-skill run 261115.10 的 facts file 被一個 check-rsdc 的掃描蓋掉，是同一天另一個 session 的事。 |
| [[Task 130]] - template twin 的「識別碼」改回 identifier | 把 template twin 的「識別碼」改回 identifier；它也改了 asd-ste 的 SKILL-tw.md:166 與 README-tw.md:193，和本 task 改的行不重疊。 |

## 1. 背景

- asd-ste 的 [SKILL.md](../skill-groups/common/skills/asd-ste/SKILL.md) 的 frontmatter `description` 有 1039 字元，skill loader 的上限是 1024。
  check-skill 的準則 1.1 把超過上限記成 issue，因為 loader 會略過這個 skill，而且不報錯。
  commit `5ad47e1` 之前就已經是 1039 字元。
- asd-ste 的 [README.md](../skill-groups/common/skills/asd-ste/README.md) 的 header quote 把 [depends_on.py](../skill-groups/common/scripts/depends_on.py) 記在 `53b1d3e60eca`（2026-10-16），`depends_on.py check` 現在給 CHANGED，指紋是 `77c6d6159b67`。
  [README-tw.md](../skill-groups/common/skills/asd-ste/README-tw.md) 照抄 header quote，所以也要重新記錄。

## 2. 結論

- description 從 1039 縮到 1018 字元，三處都只改措辭，每一項由 step 做到的 claim 都還在，見表 1 與「縮短 description」一節。
- 套用 check-skill 的 3.1 之後，description 說 Step 7 只在仍成立的 dependent 重新記錄，是 1023 字元，仍在上限之內。
- `depends_on.py` 的改動不影響 asd-ste：SKILL.md 的 Step 0 本來就要每支 script 都用 `.venv` 的 `{python}` 跑，所以兩份 README 只重新記錄，內文不改。
- README 列的檢查都通過，見表 2；check-skill run 261115.12 另外找到 2 條 recommendation，見表 3，兩條都套用了，重新檢查的 run 261115.13 沒有 finding。
- 第一部分是 commit `61139c8`，只在本機的 `m1`；表 3 的兩條與這段紀錄是同一個 commit，也只在本機的 `m1`。
- Skills Dashboard 上 asd-ste 的 check 1 與 3 回到 ✅ 0 · 0；needs check 要六個 check 全跑才會清掉，留給之後的完整檢查。
- 留下的問題：`depends_on.py` 自己有兩個小問題，見「depends_on.py 的兩個小問題」一節；SKILL-tw.md 與 README-tw.md 的「腳本」與「標準形式的 skill 呼叫」的 keep-English warning 在 HEAD 上就有，本 task 沒動。

**表 1：改動**

| 檔案 | 改動 |
| --- | --- |
| [SKILL.md](../skill-groups/common/skills/asd-ste/SKILL.md) | description 三處措辭精簡，1039 → 1018 字元 |
| [SKILL-tw.md](../skill-groups/common/skills/asd-ste/SKILL-tw.md) | chinese run 261115.22 只重譯 description 的一句：「不是英文的來源檔」改成「非英文的來源檔」 |
| [README.md](../skill-groups/common/skills/asd-ste/README.md)、[README-tw.md](../skill-groups/common/skills/asd-ste/README-tw.md) | header quote 的 `depends_on.py` 改記 `77c6d6159b67`、2026-11-15；內文不改 |
| [SKILL.md](../skill-groups/common/skills/asd-ste/SKILL.md) | 表 3 的 1.1：CONFIGURATION 的 Dependents 只給值；3.1：description 改成 `in each dependent that still holds`，1018 → 1023 字元 |
| [SKILL-tw.md](../skill-groups/common/skills/asd-ste/SKILL-tw.md) | chinese run 261115.23 跟著改這兩處：Dependents 那一行，以及 description 的「在每一份仍成立的 dependent 中重新記錄 source file」 |

**表 2：檢查**

| 檢查 | 結果 |
| --- | --- |
| `check_parity.py`：SKILL、README、ste-custom 三對 | 0 failure；SKILL 2 則、README 1 則 warning，HEAD 上一模一樣；原本各多 1 則「識別碼」，[[Task 130]] 改掉了 |
| `depends_on.py check`：SKILL.md、SKILL-tw.md、README.md、README-tw.md | 20 個 dependency 都是 UNCHANGED |
| `reformat_md.py --mode clean` 加 `check_reformat.py --twin`：SKILL、README 兩對 | 沒有改動，PASS |
| `/check-skill asd-ste 1 3`，run 261115.12 | description_chars 1018；0 issue、2 recommendation，見表 3 |
| `/check-skill asd-ste 1 3`，run 261115.13，套用表 3 之後 | description_chars 1023；0 issue、0 recommendation |

**表 3：check-skill run 261115.12 的 recommendation**

| # | 在哪裡 | 問題 | 處理 |
| --- | --- | --- | --- |
| 1.1 | SKILL.md:127 | CONFIGURATION 的 **Dependents** 是 glossary 的 **dependent** 的第二個定義，而且漏了「仍成立」的條件 | 已套用：只給值 |
| 3.1 | SKILL.md:3 | description 說在每一份宣告 source file 的文件中重新記錄，Step 7 只記仍成立的 | 已套用：`in each dependent that still holds` |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 使用者的決定

- 開工前問了兩輪共 7 個問題。
- 縮短方案：三處措辭精簡，到 1018 字元。
- task：新開一個 task；129 在問問題的時候、130 在起草本檔的時候，各被另一個 session 用掉，所以是 131。
- README：只重新記錄，內文不改。
- 中文 twin：英文措辭變、中文意思不變的地方，中文也跟著改字，讓 twin 與英文一起 commit。
- commit：全部放在一個 commit，使用者說 yes 才做。
- 檢查：script 檢查，加上 `/check-skill asd-ste 1 3`。
- `depends_on.py` 的兩個小問題：記在本 task，不修。

#### 縮短 description

- 三處改動，每一處的意思都不變：
  - `a source that is not English` 改成 `a non-English source`，少 8 字元。
  - `keeps the model and the time of each step` 改成 `keeps each step's model and time`，少 9 字元。
  - `in each document that declares it` 改成 `in each document declaring it`，少 4 字元。
- 字元數用 `yaml.safe_load` 讀 frontmatter 來算，和 `scan_skill.py` 的 `description_chars` 一樣是 1018。
- 另外看過的兩個方案：只改前兩處是 1022 字元；把第一句與第四句重複的「核准後取代」併成一句是 1013 字元，但要改的字較多。

#### depends_on.py 的改動

- `53b1d3e60eca` 是 2026-10-16 記錄時的版本，到 2026-11-02 的快照 [1b41f68](https://github.com/CountChu/SkillsGestalt/commit/1b41f68bb0052ab4175219cdc32ff43d63355412) 都沒變；只有 2026-11-13 的快照 [49cf1fc](https://github.com/CountChu/SkillsGestalt/commit/49cf1fc263fe3e5b681118256017c121223e8fc5) 改了它。
- 那次只加了兩件事：
  - `import yaml` 失敗時，用 `.venv/Scripts/python.exe` 或 `.venv/bin/python` 重跑自己，並以 `GESTALT_VENV_RERUN` 防止一直重跑；兩個都沒有，就印出 `pip install pyyaml` 並以 exit 2 結束。
  - stdout 與 stderr 改成 UTF-8，讓 Windows 的 console 也能印中文。
- 指令、選項、輸出格式、header quote 的格式與指紋的算法都沒變。
- asd-ste 的 SKILL.md Step 0 本來就要每支 script 都用 `.venv` 的 `{python}` 跑，README 也沒有提到這兩件事，所以兩份檔案的內容都還成立。
- 以 `depends_on.py record --target "../../scripts/depends_on.py"` 分別記錄 README.md 與 README-tw.md：`53b1d3e60eca`、2026-10-16 變成 `77c6d6159b67`、2026-11-15，只改這一行。

#### chinese run 261115.22

- Step 1：`scan_md.py` 的 verdict 是 translatable；`diff_md.py` 的 baseline 是 `5ad47e1`，只在本機的 `m1`，verdict 是 INCREMENTAL，只有 frontmatter 的 description 變了，21 個 section 中 0 個要重譯。
- Step 2：只改 description 的一句；另兩處的中文「每個 step 的 model 與時間」「在每一份宣告 source file 的文件中」本來就是新英文的意思，不動。
- Step 3：`check_parity.py` 0 failure，3 則 warning（`腳本`、`識別碼`、`標準形式的 skill 呼叫`）在 HEAD 上一模一樣，都在這次改動之外；`diff_md.py --verify` 0 failure，22 個 section 逐字保留。
- Step 4：和本 task 的 commit 一起問。
- 之後 [[Task 130]] 在 `a4cce96`（只在本機的 `m1`）把 SKILL-tw.md:166 與 README-tw.md:193 的「識別碼」改成 identifier；它只 stage 自己的那一行，本 task 的改動沒有被帶進去，parity 也還是 0 failure。

#### check-skill run 261115.12

- 第一次的 run 261115.10 在 Step 2 掃描之後 1 秒，另一個 session 也用 261115.10 跑了 `scan_skill.py`，把 `checkpoints/check-skill/261115.10/facts.yaml` 蓋成 check-rsdc 的資料。
  我沒有動那個檔，261115.10 留在 `stopped_at: step_2`；261115.11 也被別的 session 用掉，所以重跑成 261115.12。
- 261115.12 跑了 check 1 與 check 3 的全部準則，Step 5 更新了 Skills Dashboard：asd-ste 的 Template alignment 與 Description accuracy 都從 ✅ 0 · 0 變成 ⚠️ 0 · 1。
- 表 3 的兩條是同一個原因：兩處摘要 Step 7 時，都漏了「dependent 仍成立才重新 record」這個條件。
- 3.1 的修法是把 `in each document declaring it` 改成 `in each dependent that still holds`，description 會是 1023 字元，仍在上限之內。

#### 套用 check-skill 的兩條

- 又問了兩輪共 6 個問題。
- 1.1 與 3.1 都套用。
- 3.1 改成 `in each dependent that still holds`。
- 1.1 的那一行只給值：`the header quote of each **dependent** that still holds, in the file at the path that the draft tool's `dependents` prints.`。
- SKILL-tw.md 照提議的譯法：「在每一份仍成立的 dependent 中重新記錄它」，以及「每一份仍成立的 **dependent** 的 header quote，位於 draft tool 的 `dependents` 印出的路徑。」。
- SKILL-tw.md 有還沒 commit 的改動時，`diff_md.py` 給 FULL，要整份重譯；所以使用者決定分兩個 commit：先 commit 第一部分，再以新的 chinese run 逐句改 twin。
- 套用之後重跑 `/check-skill asd-ste 1 3`；Skills Dashboard 的 needs check 要六個 check 全跑才會清掉，留給之後的完整檢查。

#### 套用之後

- 第一部分先 commit 成 `61139c8`，chinese run 261115.22 的 Step 4 也就是這個 commit。
- check-skill run 261115.12 的 Step 6：照順序套用 1.1 與 3.1，改 SKILL.md:127 與 SKILL.md:3；`draft.py dependents` 確實印出每一份 dependent 的路徑，所以新的 Dependents 那一行說得對；Skills Dashboard 標上 needs check。
- chinese run 261115.23：baseline 是 `61139c8`，verdict 是 INCREMENTAL，要重譯 description 與 `# CONFIGURATION` 一節；只改那兩處，其他 21 個 section 逐字保留。
- 第一次的 parity check 多一則 warning：**source file** 未加粗的用法英文 96 次、中文 95 次。
  原因是先前提議的譯法把 `records the source file again` 譯成「重新記錄它」，而「它」也可能被讀成 skill 自己；使用者決定改成「重新記錄 source file」，之後 parity 只剩 HEAD 上原本就有的 2 則 warning。
- 重新檢查的 check-skill run 261115.13：check 1 的 17 條與 check 3 的 5 條都通過，Skills Dashboard 上 asd-ste 從 ⚠️ 0 · 2 回到 ✅ 0 · 0。
- description 只剩 1 字元的餘裕：之後再加 claim，就要先刪字。

#### depends_on.py 的兩個小問題

- docstring 沒寫缺 PyYAML 時會改用 `.venv` 的 python 重跑，也沒在 Exit status 寫「找不到 `.venv` 時 exit 2」。
- 它從目前目錄找 `.venv`，不是從 workspace 的根目錄找；從子目錄用沒有 PyYAML 的 python 跑，就找不到根目錄的 `.venv`。
  [run-data-rules.md](../skill-groups/common/rules/run-data-rules.md) 說 script 要從目前目錄往上找 `config.yaml` 有 `skillGroups` 的目錄當根目錄。
- 兩個都不是 asd-ste 的問題，使用者決定只記在本 task，`depends_on.py` 不改。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

—

## 5. 驗證

- `scan_skill.py` 的 `description_chars` 是 1018，套用 3.1 之後是 1023，都在 1024 以內。
- `check_parity.py` 對 SKILL、README 兩對都沒有 failure。
- `depends_on.py check` 對 asd-ste 的 SKILL.md、README.md 與兩個 twin，每一個 dependency 都是 UNCHANGED。
- `/check-skill asd-ste 1 3` 的 run 261115.12 沒有 issue；套用 1.1 與 3.1 之後的 run 261115.13 沒有任何 finding。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- `depends_on.py` 的兩個小問題，見「depends_on.py 的兩個小問題」一節，要由另一個 task 修。
- 兩個 session 同時取 check-skill 的 Run Number，後一個的 `scan_skill.py` 會蓋掉前一個 Working Dir 的 `facts.yaml`，而且不報錯。

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出並開始
  - 提出並開始：description 縮到 1018 字元，SKILL-tw.md 跟著改一句，兩份 README 重新記錄 `depends_on.py`；README 列的檢查都過，check-skill run 261115.12 找到 2 條 recommendation。
- 分兩個 commit
  - 使用者決定兩條都套用，並分兩個 commit；第一部分已 commit。
- 套用 recommendation 並結案
  - 套用 check-skill 的 1.1 與 3.1，SKILL-tw.md 以 chinese run 261115.23 跟著改；run 261115.13 重新檢查 check 1 與 3 都通過，task 完成。

#### 當天成果

- 狀態：完成——description 在 1024 字元以內（1023），兩份 README 重新記錄 depends_on.py，check-skill 的兩條 recommendation 也套用了，check 1 與 3 都通過。

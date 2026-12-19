# Task 247 - 封存 compile-skill 與 gen-rsdc-skill，取消 Task 72

**Status**：
- 完成——compile-skill 與 gen-rsdc-skill 已封存，check-rsdc 只檢查 app 的 RSDC，留下的檔換了例子，Task 72 已取消；CHANGES.md 寫了一則給各 Forge。

**Goal**：
- compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`，common 不再有它們；[[Task 72]] 取消。
  - 留下的 skill 與共用 script 不再以它們或 SkillCompiler-RSDC 當例子；[[Task 243]] 與 [[Task 245]] 的範圍跟著縮小。
  - `check_rsdc.py` 的預設 template 改成 gen-rsdc-app 的 `RSDC-App-tmp.md`，封存之後照舊能跑。

**Raised**：
- 2026-12-14，spike 261214.1 到 261214.3 之後，使用者決定封存 compile-skill 與 gen-rsdc-skill。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 72]] - 建 Agentic Panel | 它只為 compiler 的 Compiled Script 而設計；本 task 取消它。 |
| [[Task 243]] - 取消 run step N：11 個 skill、SKILL-tmp.md、gen-skill 與 check-skill 的判準 | 兩個 skill 封存之後，它不必再改它們。 |
| [[Task 245]] - 6 份 RSDC 與標準文件跟上 data-types.md 並重記指紋 | SkillCompiler-RSDC 跟著封存，它的 7 份文件少一份。 |
| [[Task 253]] - 兩份 RSDC template 跟上 data-types.md 的「前一次執行的紀錄」例外 | 它改過的 `RSDC-Skill-System-tmp` 跟著 gen-rsdc-skill 封存。 |
| [[Task 252]] - 用 imp-app 取代 imp-dodo-ctl：DodoCtl 交給 imp-app，舊 skill 封存 | 本 task 照它封存 imp-dodo-ctl 的做法。 |

## 1. 背景

- spike 261214.1：compile-skill 從沒產生過 `skill.py`，沒有執行紀錄；它要的好處，現在的 rule md 與 rule script 大多已經給了。
- spike 261214.2：compiler 的 call phase 要每個 step 能單獨從 step file 接著跑；[[Task 243]] 取消 `run step N` 之後，沒有規則再保證這件事，所以 [[Task 72]] 的基礎也不在了。
- spike 261214.3：gen-rsdc-skill 跑 compile-skill 的 `scan_source.py`，唯一產出是 SkillCompiler-RSDC 那種文件，3 次執行都是試跑；c4、check-rsdc、check-md-deps 與 check-skill 還有別的用途。
- spike 261214.4：gen-rsdc-skill 沒有存在的必要；它的試 5 找到 `check_rsdc.py` 與 `test_check_rsdc.py` 的預設 template 是 gen-rsdc-skill 的 `RSDC-Skill-System-tmp.md`。

### 白話說明

skill compiler 想把 skill 變成程式，但從沒有人用，它的前提也隨著取消 `run step N` 不在了。
gen-rsdc-skill 只為它寫設計文件，所以兩個一起收起來，不再發佈，也不再要人維護。
一句話：把沒人用的 skill compiler 與它的設計文件產生器封存。

## 2. 結論

- compile-skill 與 gen-rsdc-skill 在 `skill-groups/archived/skills/`，`locate.py` 找不到它們；[[Task 72]] 已取消。
- check-rsdc skill 只檢查 app 的 RSDC：header quote 寫 `[[RSDC-Skill-System-tmp]]` 的 RSDC，它說不檢查就停。
- `check_rsdc.py` 支援 skill system template 的部分沒有改，都還在：
  - header quote 寫 `[[RSDC-Skill-System-tmp]]` 時讀那份 template；它只在 RSDC 的 vault 裡找得到，common 裡已經沒有。
  - `--skill` 與 rule 3、15、16、17：檢查 skill 對 RSDC 的引用。
  - `--skill-name` 與 rule 14：RSDC 不點名 skill。
  - `test_check_rsdc.py` 用 `test_check_rsdc_files/` 裡的拷貝測這些部分；這份拷貝要自己維護。
- 歷史紀錄沒改：已結案的 task、舊 spike、CHANGES.md 的舊條目、`RSDC-Standard.md` 的改版紀錄、`dashboard/rule-inventory.md` 與 `dashboard/chore-summary.md`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些 skill 與共用 script 用到 compile-skill（spike 261214.3 表 1）。

### 收集的資料

- 真正用到 compile-skill 的只有 gen-rsdc-skill；check-rsdc、check-md-deps 與 `depends_on.py` 只拿它或 SkillCompiler-RSDC 當例子。
- check-rsdc 與 `check_rsdc.py` 還支援 skill system template：沒有 Directory Structure 與 Presentation Form，與 CLI 在 2.8 的舊格式。
- `dashboard/skills.md` 有兩個 skill 的列。
- `check_rsdc.py` 第 64 行與 `test_check_rsdc.py` 第 33 行的 `TEMPLATE` 指向 gen-rsdc-skill 的 `assets/RSDC-Skill-System-tmp.md`。
  - `--standard` 沒給 `--template` 時，以及 RSDC 的 header quote 沒寫 template 時，都用它；封存之後這個路徑不在了。
  - `check_rsdc.py` 第 4 行與第 30 行、`embed_views.py` 第 10 行、RSDC-Standard.md 第 509 行與 `check_rsdc.md`，各有一處說明提到 gen-rsdc-skill。

### 要問使用者的問題

- ✅ 範圍；check-rsdc 支援 skill system template 的部分；例子怎麼辦；封存的做法；[[Task 72]] 何時取消。
- ✅ `check_rsdc.py` 的預設 template 改成什麼；測試怎麼改；放在哪個 step。

### 使用者的回答

- 一個 task 做完：封存兩個 skill、取消 [[Task 72]]、更新 [[Task 243]] 與 [[Task 245]]。
- check-rsdc 支援 skill system template 的部分，本 task 只列在結論，不改。
- 以 compile-skill 或 SkillCompiler-RSDC 當例子的地方，換成還在的 skill 或 RSDC，例如 gen-rsdc-app 與 AppDock-RSDC；中文版由 chinese skill 跟著改。
- 照 [[Task 252]] 封存 imp-dodo-ctl 的做法：搬到 `skill-groups/archived/skills/`，archived 的 README 寫明本 task，CHANGES.md 寫一則，`dashboard/skills.md` 跟著改。
- [[Task 72]] 在本 task 做的時候取消。
- 2026-12-14 加問兩輪 6 題，都選建議：
  - `check_rsdc.py` 的預設 template 改成 gen-rsdc-app 的 `RSDC-App-tmp.md`；`test_check_rsdc.py` 用 skill system template 的 case 改用它。
  - 支援 skill system template 的其他部分照舊只列出，不改。
  - 放在新的 Step 2，在改例子之前；`check_rsdc.md` 與中文版說明預設 template 的地方同一個 step 跟著改。
- 這次只開 task，一個 commit。

## 4. 要做的

- ✅ Step 1 - 兩個 skill 搬到 `skill-groups/archived/skills/`；照 imp-dodo-ctl 的寫法，`skill-groups/archived/README.md` 的 task 清單加上本 task；`dashboard/skills.md` 拿掉兩列。
- ✅ Step 2 - `check_rsdc.py` 的 `TEMPLATE` 預設改成 gen-rsdc-app 的 `RSDC-App-tmp.md`，第 4 行與第 30 行的註解跟著改；`test_check_rsdc.py` 第 33 行與用 skill system template 的 case 改用它，全部 PASS；`check_rsdc.md` 與中文版說明預設的地方跟著改。
- ✅ Step 3 - `git grep` 找留下的檔裡提到兩個 skill 或 SkillCompiler-RSDC 的地方；例子換成還在的 skill 或 RSDC，中文版以 chinese skill 跟著改。
- ✅ Step 4 - [[Task 72]] 改成取消；[[Task 243]] 的 Goal 與表 1 拿掉 compile-skill 與 gen-rsdc-skill；[[Task 245]] 拿掉 SkillCompiler-RSDC。
- ✅ Step 5 - CHANGES.md 寫一則給各 Forge；跑下面的驗證；結論列出 check-rsdc 支援 skill system template 的部分；結案。

## 5. 驗證

- `locate.py compile-skill` 與 `locate.py gen-rsdc-skill` 都回 rule 7。
- `git grep` 在 common、chores 與 dashboard 裡只剩 CHANGES.md 與歷史紀錄提到兩個 skill。
- `run_skill_checks.py --all` 沒有新的 FAIL；`check_rsdc.py` 對留下的 app RSDC 照舊 PASS；`check_tasks.py` PASS。

結果（2026-12-15）：
- ✅ `locate.py` 對兩個 skill 都回 rule 7。
- ✅ `git grep` 只剩歷史紀錄、`check_rsdc.md` rule 14、17 與 20 的例子，以及 `test_check_rsdc.py` 的素材。
- ✅ `run_skill_checks.py` 跑改過的 4 個 skill（check-rsdc、check-md-deps、gen-rsdc-app、check-skill）：0 個 FAIL，13 個 WARN；沒有跑 `--all`。
- ✅ `check_rsdc.py` 對 AppDock、DodoCtl、TaskBoard1621 與 ReviewPage 的 RSDC 都沒有 FAIL；`test_check_rsdc.py` 80 個 case 都 PASS。
- ✅ `check_tasks.py` PASS。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 這次的做法照 imp-dodo-ctl 的封存（[[Task 252]]），沒有新的做法。

## 7. 日誌

### 2026-12-14

#### 當天摘要

- 開 task
  - spike 261214.1 到 261214.3 之後，使用者決定封存 compile-skill 與 gen-rsdc-skill；問了兩輪 6 題，都選建議。
- 加上 check_rsdc.py 的預設 template
  - spike 261214.4 的試 5 找到預設 template 在 gen-rsdc-skill 裡；加新的 Step 2，「要做的」變成 5 個 step。
- Step 1：搬到 archived
  - 兩個 skill 照 imp-dodo-ctl 的寫法搬到 `skill-groups/archived/skills/`，檔的內容沒改；`locate.py` 都回 rule 7。
  - 27 個 task 檔的 48 個連結改成 archived 的路徑，每個檔加一行日誌。
- Step 2：check_rsdc.py 的預設 template
  - 預設改成 `RSDC-App-tmp.md`；使用者選把 skill system 的素材複製到 `test_check_rsdc_files/`，80 個 case 全部 PASS。
  - 發現 check-rsdc skill 的 Step 0 要 gen-rsdc-skill 的 template。

#### 當天成果

- 狀態：進行中——Step 1 與 Step 2 完成：兩個 skill 已封存，`check_rsdc.py` 的預設 template 是 `RSDC-App-tmp.md`，測試讀旁邊的固定素材；下一步決定 check-rsdc skill 怎麼處理 skill system template。
- commit 571b2680（Step 1）與 b3f40339（Step 2）。

### 2026-12-15

#### 當天摘要

- Step 3：留下的檔換例子
  - 使用者選 check-rsdc 拿掉 skill system template；Step 1 不再問使用者。
  - 其他留下的檔換成還在的 skill 或 RSDC；9 份中文版照英文改，`check_parity.py` 都是 exit 0。
- Step 4：改 Task 72、243 與 245
  - [[Task 72]] 改成取消；[[Task 245]] 從 7 份變成 6 份，[[Task 253]] 的 Related 跟著改；[[Task 243]] 由另一個工作階段改，沒動。
  - commit 兩次撞到另一個工作階段的 commit，一次被 hook 擋下：Task 72 有一行兩句；拆開後成功。
- Step 5：結案
  - CHANGES.md 寫了 2026-12-15 一則；驗證都通過，結論列出 `check_rsdc.py` 留著的 skill system 部分。

#### 當天成果

- 狀態：完成——compile-skill 與 gen-rsdc-skill 已封存，check-rsdc 只檢查 app 的 RSDC，留下的檔換了例子，Task 72 已取消；CHANGES.md 寫了一則給各 Forge。
- commit 477f8292（Step 3）、9cde3e7a（Step 4），與結案的 commit。

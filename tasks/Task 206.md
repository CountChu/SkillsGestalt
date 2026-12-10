# Task 206 - 修正 gen-rsdc-app 在 check-skill run 261202.1 的 finding

**Status**：
- 完成——表 1 的 18 項與之後三次 check-skill 新報的 9 項都已修好；run 261202.9 六項全跑沒有 entry，dashboard 是 ✅ 0 · 0。

**Goal**：
- 表 1 的每一個 entry 都決定改不改，要改的就改。
  - 改 skill 時照它 README 的 When the Skill Is Changed，最後再跑一次 `/check-skill gen-rsdc-app`。

**Raised**：
- 2026-12-02，Task 200 Step 2 的 check-skill run 261202.1 找到 18 個 entry，使用者決定另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 200]] - 修正 gen-rsdc-app 在 check-skill run 261201.1 的既有 finding | 它 Step 2 的 check-skill run 261202.1 找到表 1；它修的 5 項不在表 1。 |
| [[Task 184]] - 修正 Task 181 的試跑與 check-skill 找到的既有問題 | 表 2 的 checker defect 是 check-skill 的問題。 |
| [[Task 207]] - 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷 | 也是 `scan_skill.py` 與 check-skill 的 checker 缺陷；表 2 的 defect 可以和它一起修。 |
| [[Task 199]] - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | 它改了 `scan_skill.py` 的 `unused_terms`，也重新 record gen-rsdc-app 的 README；表 1 與表 2 不受影響。 |

## 1. 背景

- 表 1 是 check-skill run 261202.1 的 entry，review page 是 http://127.0.0.1:8792/261202.1/ 。
- run 的 entries 檔與 review page 在 `checkpoints/check-skill/261202.1/`，git 不收，只在這台電腦。
- 這些 entry 多半在 run 261201.1 時就有，那次 run 沒有判出來，見 [[Task 200]] 的知識。
- 行號是 run 261202.1 時的行號，先寫 twin，再寫英文檔。

**表 1：run 261202.1 的 entry**

| # | 位置 | 種類 | Entry |
| --- | --- | --- | --- |
| 1.1 | SKILL L112／L113 | recommendation | MUST FOLLOW 沒有一行 Obey 連到 STE rules |
| 1.2 | SKILL L107／L108 | recommendation | 沒說執行在寫 run record 之前停下時怎麼辦 |
| 1.3 | README L189 | recommendation | Step 3 的 Purpose 只重述指令 |
| 1.4 | SKILL L84／L85 | recommendation | Working Dir 那一行漏了 Step 4 寫的 `englishFix-{K}/` |
| 1.5 | SKILL L155、190、197／L156、191、198 | recommendation，決定 | Step 0 只按行號解析 prompt，一句話的 Prompt 3 會四項都問 |
| 1.6 | SKILL L199–203／L200–204 | issue，決定 | Step 0 的 template 檢查漏了 twin，也把 STE 檔的改動當成標準改了，`NO_RECORD`、`MISSING` 與 exit 2 沒說怎麼處理 |
| 3.1 | SKILL L4–8／L4–10 | recommendation | description 沒說會提議 commit，也沒說會改 C4 model 的名稱 |
| 4.1 | SKILL L62／L63 | issue | RSDC Checker 的定義說 twin 只由 parity check 證明，但 Step 4 也用 `--tw` 檢查 |
| 4.2 | SKILL L33／L34 | issue | app dir 的定義重抄了只寫哪些檔的規則，而且漏了 view files |
| 4.3 | SKILL L39、45、49、50、55、57／L40、46、50、51、56、58 | issue | glossary 有五處重抄 step 或 MUST FOLLOW 的規則 |
| 4.4 | SKILL L303–307／L304–308 | issue | Step 3 重抄 RSDC standard 與 design template 的規則 |
| 4.5 | SKILL L271／L272 | recommendation | **python kernel** 在 body 沒有用到 |
| 4.6 | SKILL L253–258／L254–259 | issue，決定 | Step 2 重抄 c4 skill Step 5 的 export，還漏了 zsh 刪 `.mmd` 的細節 |
| 5.1 | SKILL L124、378／L125、379 | issue | 依賴只能在 macOS 與 Linux 執行的 c4 skill，卻沒宣告平台，還提到 `Stop-Process` |
| 5.2 | SKILL L165／L166 | recommendation | `depends_on.py` 從目前目錄讀相對路徑，skill 給的路徑從 workspace 根目錄算 |
| 6.1 | README L146、163、165、171、172 | recommendation | 第 3、4、16、52、58 條箭頭進了 record，卻畫成黑色 |
| 6.2 | README L56–82、152、166 | issue | Dataflow 沒有 Step 0 與 Step 3 讀指紋的 `ASD-STE100_ISSUE9.pdf` 和 `ste-custom` |
| 6.3 | SKILL L334／L335 | issue | handoff file 的 Findings 表要的三欄，`step_3.yaml` 沒有存 |

- 同一次 run 也記了一個 checker defect，見表 2；修不修，問使用者。

**表 2：run 261202.1 的 checker defect**

| # | 位置 | Defect |
| --- | --- | --- |
| 1 | `scan_skill.py` | 把 frontmatter 裡的用法也算成詞的用法，所以 **python kernel** 在 body 沒用到，`unused_terms` 卻是空的 |

### 白話說明

[[Task 200]] 修完 gen-rsdc-app 原本的 5 個問題後，再用 check-skill 檢查一次，這次找到另外 18 個問題，多半是說明重抄了別處的規則，或圖上少畫了東西。
這個 task 逐項決定要不要改、怎麼改，改完再檢查一次。
一句話：修好 check-skill 第二次檢查 gen-rsdc-app 找到的 18 個問題。

## 2. 結論

- 表 1 的 18 項都照使用者的決定改，分 3 個 step：
  - Step 2：Step 0 改用 `check_rsdc.py --standard --template`，從一句話的 prompt 找各項，在 Windows 停下，說指令都在根目錄執行（1.5、1.6、5.1、5.2）。
  - Step 3：glossary 與 Step 3 刪掉重抄的規則，Step 2 照 c4 skill 的 Step 5 export view（4.1–4.4、4.6）。
  - Step 4：單句修正、description 與 Dataflow 的藍色箭頭（1.1–1.4、3.1、4.5、6.1–6.3）。
- 之後六項全跑了 4 次 check-skill，每次舊的都消失，又找到新的，改完再跑：
  - run 261202.5：表 3 的 4 項，3 項由本 task 的修改帶出。
  - run 261202.7：表 4 的 3 項，app name 與 output dir 改成和 imp-app 一致，imp-app 不改。
  - run 261202.8：表 5 的 2 項，**RSDC** 改成一份四章的設計文件，output dir 的預設值只留在 Step 0。
  - run 261202.9：沒有 entry。
- dashboard 的 gen-rsdc-app 從 ❌ 9 · 9 變成 ✅ 0 · 0；checker 缺陷都交給 [[Task 207]]（第 4–6 項）。
- run 261202.9 的一個觀察不是 finding：glossary 的 **output dir** 與 **design pair** 互相引用，output dir 從 prompt 來只寫在 Step 0；沒有改。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每一項在現在的檔裡是否仍成立，以及可以怎麼改。

### 收集的資料

- 18 項都仍成立：gen-rsdc-app 的 `SKILL.md`、twin 與 `assets/` 自 run 261202.1 後沒有改，表 1 的行號不變；README 只有 [[Task 199]] 改了檔頭的兩行紀錄。
- 每一項的修法取自 run 261202.1 的 `entries.json`；1.5、1.6 與 4.6 各有 (a)、(b) 兩個選項，check 都推薦 (a)。
- 1.6 (a)：`check_rsdc.py --standard RSDC-Standard.md --template RSDC-App-tmp.md` 檢查 template 與它的 twin 記下的標準版本與指紋，不看 STE 連結；2026-12-02 試跑 8 項 PASS。
- 1.6 選 (a) 時，6.2 只要畫 STE 來源到 Step 3 的箭頭，6.1 要多畫 template twin 到 Step 0 的藍箭頭；4.1、4.2、4.3 一起套用時行號會移動，照內容找行。
- 5.1：[[Task 201]] 對 gen-rsdc-skill 在 MUST FOLLOW 宣告只在 macOS 與 Linux 執行並說明原因，Step 0 在 Windows 停下。
- 表 2：`scan_skill.py` 仍把 frontmatter 的用法算進去；[[Task 199]] 只讓 `unused_terms` 也數 CONFIGURATION 的 term。

- check-skill run 261202.5（六項全跑）：表 1 的 18 項都已消失，dashboard 從 ❌ 9 · 9 變成 ❌ 3 · 1；新的 4 項見表 3，其中 3 項由本 task 的修改帶出。

**表 3：check-skill run 261202.5 的新 entry**

| # | 位置 | 種類 | Entry | 由誰帶出 |
| --- | --- | --- | --- | --- |
| 4.1 | SKILL L33–37 | issue | glossary 仍說四個輸入在 prompt 的第幾行，與 Step 0 從句子找各項不一致 | 1.5 (a) |
| 4.2 | SKILL L54 | issue | **dependency checker** 的定義重述連結的規則，又以已沒有 step 執行的 `check` 說明它 | 1.6 (a) |
| 4.3 | SKILL L254、L257 | issue，決定 | Step 2 指向整個 c4 skill 的 Step 5，照字面會寫進 c4 那次執行的 step file 與 run record | 4.6 (a) |
| 6.1 | README L149 | recommendation | 從 caller 出來的第 0、9、17 條箭頭是黑色，資料卻經旗形進入 record | 上次漏了 |

- check-skill run 261202.7（六項全跑）：表 3 的 4 項都已消失，dashboard 從 ❌ 3 · 1 變成 ❌ 1 · 2；新的 3 項見表 4。
  - 4.1 由 Step 6 的 4.3 (a) 帶出；4.2 與 4.3 由 [[Task 139]] 新加的 criterion 4.8 找到，跟 imp-app 比對同名的詞。
  - imp-app 以五行的 prompt 呼叫本 skill，第三行是 app name，第四行是 `{appDir}/docs`。

**表 4：check-skill run 261202.7 的新 entry**

| # | 位置 | 種類 | Entry | 由誰帶出 |
| --- | --- | --- | --- | --- |
| 4.1 | SKILL L258 | issue | Step 2 說 c4 skill 的 Step 5 停下，但 Step 2 已不執行那個 step，停下的是它自己對 `step_1.yaml` 的檢查 | 表 3 的 4.3 (a) |
| 4.2 | SKILL L34 | recommendation，決定 | **app name** 在本 skill 是 prompt 給的名稱，在 imp-app 由 app dir 推導；直接執行時名稱可能不同，imp-app 就找不到 design pair | criterion 4.8 |
| 4.3 | SKILL L36 | recommendation，決定 | **design pair** 在本 skill 寫在 output dir，imp-app 讀 `{appDir}\docs\`；直接執行時可能不一致 | criterion 4.8 |

- check-skill run 261202.8（六項全跑）：表 4 的 3 項都已消失，dashboard 從 ❌ 1 · 2 變成 ❌ 1 · 1；新的 2 項見表 5。
  - 這次依 working tree 裡另一個 session 還沒 commit 的 criterion 4.8 判：只報互相矛盾的定義與不同種類的東西。

**表 5：check-skill run 261202.8 的新 entry**

| # | 位置 | 種類 | Entry | 由誰帶出 |
| --- | --- | --- | --- | --- |
| 4.1 | SKILL L44 | recommendation | **RSDC** 在本 skill 是文件的四個部分，check-rsdc 與 gen-rsdc-skill 則定義成一份文件，本 skill L55 也寫 an RSDC | criterion 4.8，run 261202.7 漏判 |
| 4.2 | SKILL L36、L197 | issue，決定 | output dir 的預設值在 glossary 與 Step 0 各寫一次，違反 glossary 擁有定義 | 表 4 的 4.3 (a) |

### 要問使用者的問題

- ✅ 表 1 每一項改不改、怎麼改。
- ✅ 表 2 的 checker defect 修不修、在哪裡修。
- ✅ 要怎麼分 step 與 commit。

### 使用者的回答

- 1.6：選 (a)，Step 0 改用 `check_rsdc.py --standard`，exit 1 或 2 就停下；README 照著改。
- 1.5：選 (a)，Step 0 也從一句話的 prompt 找出各項，只問沒給的。
- 4.6：選 (a)，Step 2 保留 validate，export 改成照 c4 skill 的 Step 5。
- 5.2：Step 0 只加一句：每個指令都在 workspace 根目錄執行，並說明原因；`depends_on.py` 不改。
- 4.1–4.4：照 check 刪掉重抄的規則句，Step 3 留兩句指向 RSDC standard 的指令。
- 1.1–1.4、3.1、4.5、6.3：都照 check 給的句子改。
- 5.1：照 [[Task 201]] 的做法，MUST FOLLOW 宣告只在 macOS 與 Linux 執行並說明原因，Step 0 在 Windows 停下，刪掉 `Stop-Process`。
- 6.1、6.2：照 check 並配合 1.6 (a)。
- 表 2 的 defect 加進 [[Task 207]]。
- run 261202.5 的表 3：4.1、4.2、6.1 照 check 修，4.3 選 (a)，都在本 task 的 Step 6 修；rule 9 的誤報加進 [[Task 207]]。
- run 261202.7 的表 4：4.1 照 check 改；4.2 選 (a)，照 imp-app 從 app dir 推導，保留 prompt 第三行並檢查，不同就停下，imp-app 不改；4.3 選 (a)，prompt 沒指名 output dir 時用 `{app dir}\docs\`；都在本 task 修。
- 表 4 之後分成 Step 7 修、Step 8 再跑；Step 7 修完 commit 一次，結案再 commit 一次；再跑時只有 recommendation 也逐項問，沒有 issue 才結案。
- run 261202.8 的表 5：4.2 選 (a)，預設值只留在 Step 0；4.1 照 check 改成一份文件，用 RSDC standard 的「四章」，其他寫 part 的行不動；criterion 4.8 漏判與多個 skill 同名沒有提醒，加進 [[Task 207]] 第 6 項；分成 Step 8 修、Step 9 再跑。
- 分 4 個 step，各 commit 一次，twin 都以 chinese 流程改；`CHANGES.md` 寫一則，逐步補；最後六項全跑 `/check-skill gen-rsdc-app`，新找到的 issue 問使用者後再修、再跑，直到沒有 issue。

## 4. 要做的

- ✅ Step 1 - 收集資料、問問題。
- ✅ Step 2 - Step 0 與平台（1.5、1.6、5.1、5.2）：`SKILL.md`、README 與 twin。
- ✅ Step 3 - 重抄的規則（4.1–4.4、4.6）：`SKILL.md` 與 twin。
- ✅ Step 4 - 單句修正與 Dataflow（1.1–1.4、3.1、4.5、6.1–6.3）：`SKILL.md`、README 與 twin。
- ✅ Step 5 - 六項全跑 `/check-skill gen-rsdc-app`（run 261202.5）。
- ✅ Step 6 - 修 run 261202.5 的新 entry（表 3）。
- ✅ Step 7 - 六項全跑 `/check-skill gen-rsdc-app`（run 261202.7），修它的新 entry（表 4）。
- ✅ Step 8 - 六項全跑 `/check-skill gen-rsdc-app`（run 261202.8），修它的新 entry（表 5）。
- ✅ Step 9 - 再六項全跑 `/check-skill gen-rsdc-app`（run 261202.9），沒有 issue，結案。

## 5. 驗證

- 表 1 每一項都有決定，要改的都已改。
- `/check-skill gen-rsdc-app` 沒有表 1 改過的 entry；`check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

- 併進 [[Task 200]] 的 topic「check-skill 每次 run 的判斷不同」：修 finding 本身也會帶出新 finding，要一直跑到沒有 issue。
  - run 261202.5、261202.7、261202.8 各找到 4、3、2 項新的 entry，其中 5 項是上一輪的修改帶出的。
  - 同樣的 facts，run 261202.7 沒判 **RSDC**，run 261202.8 才判出。
  - 來源：[[Task 206]] Step 5 到 Step 9，check-skill run 261202.5 到 261202.9。

### 不算知識

- 各項都是 gen-rsdc-app 自己的修正，做法已寫在 `SKILL.md`、README 與 `CHANGES.md`。

## 7. 日誌

### 2026-12-02

#### 當天摘要

- 開 task 與更新
  - [[Task 200]] Step 2 的 check-skill run 261202.1 找到表 1 的 18 個 entry，使用者決定另開本 task。
  - 隨 [[Task 199]] 與 [[Task 202]] 更新 Related；表 1 的行號不變。
- Step 1 到 Step 4
  - 18 項都仍成立；問了 12 題，都照推薦，分 3 個 step 改，表 2 的 defect 加進 [[Task 207]]。
  - Step 0、平台、重抄的規則、單句修正與 Dataflow 照決定改；中文版由 chinese run 261202.18 到 261202.22 改。
- Step 5 到 Step 9
  - check-skill run 261202.5、261202.7、261202.8 各找到 4、3、2 項新的 entry，都照使用者的決定改；中文版由 chinese run 261202.26、261202.27、261202.29、261202.30 改。
  - rule 9 的誤報與 criterion 4.8 的漏判加進 [[Task 207]] 第 5、6 項。
  - run 261202.9 沒有 entry，寫了結論與知識，結案。

#### 當天成果

- 狀態：完成——表 1 的 18 項與之後三次 check-skill 新報的 9 項都已修好；run 261202.9 六項全跑沒有 entry，dashboard 是 ✅ 0 · 0。
- 9 次 commit：`f2ae1115`、Step 1 `4f7ba3ff`、Step 2 `dde66de9`、Step 3 `5c4fe6e1`、Step 4 `16cd85c2`、Step 5 與 6 `be0c686a`、Step 7 `10632f2b`、Step 8 `3f2b2785`，與 Step 9。
- dashboard 的 gen-rsdc-app 從 ❌ 9 · 9 變成 ✅ 0 · 0；`CHANGES.md` 的一則逐步補齊。

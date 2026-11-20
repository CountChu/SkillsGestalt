# Task 136.1 - imp-app 加 doc 指令，update 改成只改程式

**Status**：
- 完成——imp-app 有了 doc 指令，update 只改程式；`/check-skill imp-app` 跑了 11 次、套用 10 輪，run 261119.21 六個 check 都通過；MUST FOLLOW 與 step 不一致的兩處交給 [[Task 153]]

**Goal**：
- imp-app 照 [[Task 136]] 的結論改好：
  - update 只改程式，使用者用 start 試到符合。
  - 新的 doc 指令把改的程式寫進文件。
  - SKILL.md、中文版與 script 都跟著改。
- `/check-skill imp-app` 找到的問題都由使用者決定並處理。

**Raised**：
- 2026-11-18，[[Task 136]] 寫完結論後，使用者決定照結論改 imp-app。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | imp-app 還沒有 README.md；run 261118.16 的 1.5 建議交給它補。 |
| [[Task 132]] - RSDC 用 C4 圖與讀寫表取代 DFD，c4 改成只讀 app | 它的 c4 run 重用了 [[Task 136]] 試驗用過的 Run Number 261118.3 與 261118.4，已通知它的 session。 |
| [[Task 137]] - check-skill 與 check-rsdc 的報告在有 twin 時以中文為主 | 它記下 `check_rsdc.py` 用系統的 temp 目錄、留給之後的 task；run 261118.16 的 5.5 是同一件事。 |

## 1. 背景

- [[Task 136]] 的結論：update 只改程式；使用者用 start 試用，不符預期就再 update；使用者說符合之後，新的 doc 指令把上一次 doc 之後改的程式寫進文件；不用 reverse。
- 要改 imp-app 的地方是 [[Task 136]] 的表 14，待探討各項的建議是它的表 15。
- 要改的檔：
  - [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md) 與它的 twin [SKILL-tw.md](../skill-groups/common/skills/imp-app/SKILL-tw.md)。
  - [resolve_session.py](../skill-groups/common/skills/imp-app/scripts/resolve_session.py) 的 `COMMANDS`。
  - [CHANGES.md](../skill-groups/common/CHANGES.md)：Forge 會用到新指令，加一則。
- imp-app 沒有 README.md，改 skill 照 [skill-writing.md](../skill-groups/common/rules/skill-writing.md)。
- gen-imp-app、imp-home 與 check-skill 只提到 imp-app，不用改。

## 2. 結論

- imp-app 照 [[Task 136]] 的結論改好：update 只改程式，使用者用 start 試到符合；新的 doc 指令（Step 7）由 code hasher `code_hashes.py` 找出上一次 doc 之後改的 **code files**，寫進文件。
  SKILL.md、中文版、`resolve_session.py` 與 CHANGES.md 都改好；commit 869229f、314c205 與 8ef9d74，見 2026-11-18 的「當天摘要」。
- Step 7 的 `check_rsdc.py` 範例拆成 `--c4` 與 `--tw` 兩道，C4 model 的比對才真的會跑；Home-RSDC 試跑兩道都通過（b13b4fe）。
- `/check-skill imp-app` 跑了 11 次、套用 10 輪，entry 從 22 項降到 0 項，見表 1。
  每一輪的選擇都由使用者在 review page 決定；最後一輪照使用者的規則自動套用，run 261119.21 六個 check 都是 ✅。
- 交給別的 task 的部分：
  - imp-app 的 README pair 由 [[Task 24]] 補上。
  - `check_rsdc.py` 寫進系統 temp 目錄的問題由 [[Task 146]] 改成 `--work-dir`。
  - review page 的「白話解釋」按鈕由 [[Task 151]] 加上。
  - MUST FOLLOW 與 step 不一致的兩處，以及兩個 unknown，交給 [[Task 153]]。
- 這些 commit 都只在本地，不在 server 上。

**表 1：每一次 `/check-skill imp-app` 的項數**

| Run | entry | Skills Dashboard | 套用 |
| --- | --- | --- | --- |
| 261118.16 | 22 | ❌ 8 · 17 | 20 項；1.5 交給 [[Task 24]]，5.5 開了 [[Task 146]] |
| 261119.1 | 13 | ❌ 5 · 8 | 11 項；1.2 留給 [[Task 24]]，5.3 由 [[Task 146]] 解決 |
| 261119.5 | 9 | ❌ 3 · 6 | 8 項；1.2 留給 [[Task 24]] |
| 261119.9 | 6 | ❌ 4 · 2 | 5 項；1.1 留給 [[Task 24]] |
| 261119.12 | 5 | ❌ 3 · 2 | 4 項；1.2 由 [[Task 24]] 的 README 解決 |
| 261119.15 | 11 | ❌ 3 · 8 | 11 項，改到 SKILL pair 與 README pair |
| 261119.16 | 4 | ❌ 2 · 2 | 4 項 |
| 261119.17 | 4 | ❌ 4 · 0 | 4 項 |
| 261119.18 | 3 | ❌ 2 · 1 | 3 項 |
| 261119.19 | 2 | ❌ 1 · 1 | 2 項 |
| 261119.21 | 0 | ✅ 0 · 0 | — |

- 表 1 不含 run 261119.14：那是 [[Task 24]] 補 README 時跑的，留下 ❌ 1 · 0，由它自己套用。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ [[Task 136]] 的表 14（要改 imp-app 的地方）與表 15（待探討各項的建議）。
- ✅ imp-app 的 SKILL.md 全文與 skill-writing.md，以及 imp-app 有沒有 README.md。
- ✅ 哪些 skill 與 script 提到 imp-app 或它的 command。

### 收集的資料

- 要改的檔：SKILL.md 與它的 twin、resolve_session.py 的 `COMMANDS`，以及 CHANGES.md，因為 Forge 會用到新指令。
- imp-app 沒有 README.md，所以沒有「When the Skill Is Changed」可照，改 skill 照 skill-writing.md。
- gen-imp-app、imp-home 與 check-skill 只提到 imp-app，不用改。
- run 261118.16 找到 22 項，見日誌的表 2。

### 要問使用者的問題

- ✅ doc 怎麼知道上一次 doc 之後改了哪些程式。
- ✅ unit test 由哪個指令寫。
- ✅ 每一次試用的回饋記在哪裡。
- ✅ 改成新做法的 app，第一次 doc 的起點怎麼定。
- ✅ 建立 task 之後的進度。
- ✅ 改完要跑哪些檢查。
- ✅ commit 怎麼分。
- ✅ [[Task 136]] 試驗用的 c4 run 被重用，怎麼處理。
- ✅ Step 7 的 `check_rsdc.py` 範例同時傳 `--tw` 與 `--c4`，要在本 task 修，還是另開 task。
- ✅ run 261118.16 的 22 項要套用哪些：在 review page 選，decision entry 也選它的 option。

### 使用者的回答

- doc 完成時在 `.imp-app.json` 記下每個程式檔的 hash；下一次 doc 用它找出改了哪些檔，app 在 git 裡時再看 git diff；不改 fixed shape。
- update 寫 unit test；doc 只寫文件、重跑 test。
- 記在 `Prompts.md`：每次 update 記的那一輪，加上試了什麼、哪裡不對、改成什麼；doc 讀上一次 doc 之後的各輪。
- 沒有 hash 的 app，update 在改程式之前先記下每個程式檔的 hash。
- 建立之後馬上開始改。
- md-style、twin 的 parity 與 depends_on，最後跑一次 `/check-skill imp-app`，結果由使用者在 review page 決定。
- 分三個 commit：建立 task；英文的 SKILL.md 與 resolve_session.py；twin 與 CHANGES.md。
- 在 [[Task 136]] 的試驗結果加註，並告訴 [[Task 132]] 的 session。
- 本 task 加一步修：範例拆成 `--c4` 與 `--tw` 兩道指令，英文檔與中文版一起改。
- review page 的選擇：1.1–1.4、3.1、4.1–4.5、5.1 與 5.2 直接改；1.5 (b)、1.6 (a)、3.2 (b)、4.6 (a)、4.7 (a)、4.8 (a)、5.3 (a)、5.4 (a)、5.5 (a)、5.6 (a)。

## 4. 要做的

- ✅ Step 1 - 讀 skill-writing.md 與 imp-app 的 SKILL.md 全文。
- ✅ Step 2 - 照 [[Task 136]] 的表 14 改 SKILL.md：DEDICATED TERMINOLOGY、MUST FOLLOW、Workflow 的 routing、Step 0 的 gate、Step 3、新的 doc step、Step 5 與 Step 6、Prompt Examples。
- ✅ Step 3 - resolve_session.py 的 `COMMANDS` 加 doc。
- ✅ Step 4 - 新增 code hasher `code_hashes.py`，記 hash 與比對 code files。
- ✅ Step 5 - SKILL-tw.md 走 chinese skill；CHANGES.md 加一則。
- ✅ Step 6 - 跑 md-style、parity、depends_on 與 `/check-skill imp-app`。
- ✅ Step 7 - 修 Step 7 的 `check_rsdc.py` 範例：
  - [SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md) 的 Step 7 把同時傳 `--tw` 與 `--c4` 的一道指令拆成兩道：`--rsdc … --c4 …` 比對 C4 model，`--rsdc … --tw …` 檢查中文版；說明的句子跟著改。
  - SKILL-tw.md 走 chinese skill。
  - 檢查：對有 C4 model 的 Home-RSDC 跑這兩道指令，`--c4` 那一道印出比對 `workspace.dsl` 的項目；parity 是 0 failure，`diff_md.py --verify` 通過。
  - 結果記在日誌的一個 topic。
- ✅ Step 8 - 照使用者在 review page 的選擇，以 check-skill 的 Step 6 套用 run 261118.16 的 entries：
  - 等「3. 規劃」最後一題有答案才做。
  - 只改選到的項，改的是 imp-app 的 SKILL.md 與 `assets/Wireframe-tmp.md`；每一項的中文版走 chinese skill。
  - 5.5 選 (a) 時另開一個 task 改 `check_rsdc.py`，這一步不改它。
  - 套用之後，在 Skills Dashboard 標 needs check；結果記在日誌的一個 topic。
- ✅ Step 9 - 重跑 `/check-skill imp-app`，確認套用的各項不再出現，也沒有新的 issue；結果記在日誌的一個 topic。

## 5. 驗證

- `/check-skill imp-app` 沒有因這次修改而新增的 issue，或每個都已處理；各項由使用者在 review page 決定。
  結果：通過；經過 11 次 check-skill，run 261119.21 的六個 check 都是 ✅，沒有 entry，見「日誌」的「Step 9：自動迴圈」。
- twin 的 parity 是 0 failure，`depends_on.py check` 通過。
  結果：通過；parity 的 5 個 WARN 和基準點的那一對相同，也沒有檔以 header quote 記錄 imp-app 的 SKILL.md。
- resolve_session.py 接受 `--command doc`。
  結果：通過。
- Step 7 修好後，`check_rsdc.py` 的 `--c4` 那一道指令印出比對 C4 model 的項目。
  結果：通過；對 Home-RSDC，`--c4` 那一道印出 10 行 C4 model 的比對，47 passed、0 failed；舊的合併指令一行 C4 的比對都沒有。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- c4 的 Run Number 只看 run record：沙盒試驗不寫 run record 時，之後的 run 會拿到同一個編號；imp-app 的 resolve_session.py 會連 Checkpoint Dir 一起看。
- run 261118.16 的 checker defect 裡，除了 Step 7 的 `--c4` 範例，都是 check-skill 判準、`scan_skill.py` 或 imp-app 的 `deploy_app.py` 的問題，例如 `deploy_app.py` 接受相對的 target `appDir`；要由別的 task 修，清單在 run 的 entries.json。
- imp-app 的 MUST FOLLOW 說「Every command appends to the lifecycle record」，但 test 與 start 的 step 都不寫它；check-skill run 261119.16 記成 checker defect，沒有判準比對 MUST FOLLOW 與 step；交給 [[Task 153]]。
- imp-app 的 Step 1 的 Prove 與 Step 2 的掃描都啟動 app，之後沒有一行說要停掉它，和 MUST FOLLOW「`vibe`、`reverse`、`update` 與 `doc` 不留下 app 的伺服器在跑」不合；check-skill 沒有判準比對 step 的動作與 MUST FOLLOW，所以 run 261119.5 只記成 checker defect；交給 [[Task 153]]。
- `check_rsdc.py` 同時收到 `--c4` 與 `--tw` 或 `--skill` 時，只做 pair 或 skill 的檢查，不跑 C4 比對也不提示；要由別的 task 修，例如在這種組合時報錯。

## 7. 日誌

### 2026-11-18

#### 當天摘要

- 建立 task
  - 照 [[Task 136]] 的結論建立：問了使用者 8 個問題，答案在「使用者的回答」；狀態進行中。
  - [[Task 136]] 的試驗結果加註：c4 run 261118.3 與 261118.4 之後被 [[Task 132]] 的 run 重用；已通知它的 session。
- 改英文的 SKILL.md 與 scripts
  - 新增 code hasher `code_hashes.py`：`--record` 記 hash，`--compare` 列出改了、新增與刪掉的 **code files**，`--diff` 寫出 git diff；在 InvFinSight 的副本測過。
  - `resolve_session.py` 的 `COMMANDS` 加上 doc。
  - SKILL.md 照 [[Task 136]] 的表 14 改：glossary 加 7 個 term，doc 是新的 Step 7，phase 多了 `doc`，description 是 1007 個字元。
- twin 與 CHANGES.md
  - SKILL-tw.md 由 chinese run 261118.38 改，新的 glossary term 保留英文；順手補上中文版原本漏的一句。
  - 沒有檔記錄 imp-app 的 SKILL.md，不必重記；CHANGES.md 加一則。
- check-skill run 261118.16
  - 六個 check，由三個 subagent 判斷；Skills Dashboard 加上 imp-app 一列，8 個 issue、17 個 recommendation。
  - 22 項見表 2；Step 7 的 `--c4` 範例是本 task 的錯，由 Step 7 修。

#### 當天成果

- 狀態：進行中——照 [[Task 136]] 的結論改 imp-app：update 只改程式，使用者用 start 試到符合，新的 doc 指令把改的程式寫進文件。
- imp-app 有了 doc 指令（Step 7）與 code hasher `code_hashes.py`；update 只改程式。
- SKILL.md、SKILL-tw.md、`resolve_session.py` 與 CHANGES.md 都改好。
- check-skill run 261118.16 的 22 項留給之後的 step 處理（表 2）。
- commit `869229f`、`314c205` 與 `8ef9d74`，只在本地。

**表 2：run 261118.16 的 22 項**

| # | severity | 問題 | 建議 |
| --- | --- | --- | --- |
| 1.1 | issue | `step_0.yaml` 沒存 review focus、`vaultName` 與 `skillGroups` | 直接改 |
| 1.2 | recommendation | MUST FOLLOW 重述 skill-writing.md 的規則 | 直接改 |
| 1.3 | recommendation | 顯示路徑的規則少了 template 的兩行 | 直接改 |
| 1.4 | recommendation | CONFIGURATION 的 playwright-cli 給的是定義，不是值 | 直接改 |
| 1.5 | issue | 沒有 README.md，該放在 README 的內容留在 SKILL.md | (b) 交給 [[Task 24]] |
| 1.6 | recommendation | TERMINOLOGY 有 template 沒有的 no forward-reference | (a) 和 1.2 一起刪 |
| 3.1 | recommendation | description 說只有 update 關上 reverse | 直接改 |
| 3.2 | recommendation | description 沒提 prompt log、C4 model 與 Structurizr local | (b) 只補 C4 model 與 Structurizr local |
| 4.1 | recommendation | adopted 的定義重述 Step 0 的規則 | 直接改 |
| 4.2 | recommendation | 「輸出目錄」是 Working Dir 的另一個名字 | 直接改 |
| 4.3 | recommendation | 兩行寫出 `.imp-app.json` 的路徑，沒用已定義的 term | 直接改 |
| 4.4 | recommendation | 表格的 Test 欄放的是 unit test | 直接改 |
| 4.5 | recommendation | reverse 的 MD report 區段叫 Documents | 直接改 |
| 4.6 | issue | Step 2 重述 Wireframe-tmp.md，兩份不一致 | (a) 改成照 template |
| 4.7 | recommendation | glossary 有九處重述 MUST FOLLOW 的規則 | (a) 刪掉 |
| 4.8 | recommendation | session 是同一次執行的第二個名字 | (a) 改成 run |
| 5.1 | issue | reverse 交給 gen-rsdc-app 的路徑用反斜線 | 直接改 |
| 5.2 | recommendation | playwright-cli 的 snapshot 存在 Working Dir 之外 | 直接改 |
| 5.3 | issue | c4 只在 macOS 與 Linux 上跑，imp-app 沒有說 | (a) 寫明，並在 Step 0 擋下 |
| 5.4 | issue | playwright-cli 不是這個 workspace 的 skill | (b) 改成指名程式 |
| 5.5 | issue | `check_rsdc.py` 把 export 寫進系統的 temp 目錄 | (a) 另開 task |
| 5.6 | recommendation | 每次 update 都換掉 `{app}-copy\` | (a) 改成編號 |

### 2026-11-19

#### 當天摘要

- Step 7：拆開 check_rsdc 的範例
  - 問了使用者 7 個問題，都選建議的做法。
  - [SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md) 的 Step 7 拆成 `--c4` 與 `--tw --keep` 兩道指令；中文版走 chinese run 261119.25。
  - Home-RSDC 試跑兩道都通過；舊的合併指令沒有任何 C4 的項目，證實這個缺陷；三個 WARN 是 Home-RSDC 原本就有的，只記不修。
  - [CHANGES.md](../skill-groups/common/CHANGES.md) 2026-11-18 imp-app 那一則加上這次的修正。
- Step 8：套用 run 261118.16 的選擇
  - 問了使用者 7 個問題；5.4 照 (a) 把 playwright-cli 匯入 `skill-groups/external/`（7a78649），使用者同意當作 check-skill Step 6 的例外。
  - SKILL.md 套用 20 項，[Wireframe-tmp.md](../skill-groups/common/skills/imp-app/assets/Wireframe-tmp.md) 改一行；中文版走 chinese run 261119.26。
  - 1.5 交給 [[Task 24]]，5.5 開了 [[Task 146]]；CHANGES.md 2026-11-19 加一則。
- Step 9：重跑 check-skill（run 261119.1）
  - 上一輪的 20 項都已落實；這一輪 13 項，5 個 issue、8 個 recommendation，見表 3。
  - 1.1、2.1 與 4.4 是 Step 8 自己漏改或放錯位置。
- Step 9：套用 run 261119.1 的選擇
  - 問了使用者 6 個問題；SKILL.md 套用 11 項，playwright-cli 的檢查合成兩處。
  - 5.3 由 [[Task 146]] 解決（5e0396c）；中文版走 chinese run 261119.44。
- Step 9：第三次 check-skill（run 261119.5）
  - 用 [[Task 145]] 改過的判準；9 項，3 個 issue、6 個 recommendation，見表 4。
  - 6 項來自上一輪改的 Step 0 與 Step 2；Step 1 與 Step 2 沒停掉 app 的事記成 checker defect。
- Step 9：套用 run 261119.5 的選擇
  - 問了使用者 6 個問題；SKILL.md 套用 8 項，每次 doc 給 `--work-dir` 自己的 `doc-{K}/`。
  - 中文版走 chinese run 261119.58。
- Step 9：第四次 check-skill（run 261119.9）
  - 6 項，4 個 issue、2 個 recommendation，見表 5；4.1、4.3 與 5.1 來自上一輪的替換句。
- Step 9：套用 run 261119.9 的選擇
  - 問了使用者 5 個問題；SKILL.md 套用 5 項，MUST FOLLOW 的四行章節規則換成一行，照 RSDC-Standard.md。
  - 中文版走 chinese run 261119.73。
- Step 9：第五次 check-skill（run 261119.12）
  - 5 項，3 個 issue、2 個 recommendation，見表 6；Step 0 仍確認 [[Task 132]] 已刪掉的 DFD.md。
- README 由 Task 24 補上
  - [[Task 24]] 的 Step 17 給 imp-app 補上 README.md 與 README-tw.md，SKILL.md 拿掉該放在 README 的內容；run 261118.16 的 1.5 因此解決。
- Step 9：套用 run 261119.12 的選擇
  - 等 [[Task 24]] commit（c34df3e）之後才套用，每一項都依內容重新找到現在的行。
  - SKILL.md 套用 4 項；中文版走 chinese run 261119.80。
- Step 9：第六次 check-skill（run 261119.15）
  - check 6 第一次真的比對 Dataflow；11 項，3 個 issue、8 個 recommendation，見表 7，其中 7 項在新的 README。
  - 6.1：閘門擋不住接管時就有文件的 app dir 再 vibe。
- Step 9：套用 run 261119.15 的選擇
  - SKILL.md 套用 6 項，README 套用 7 項；閘門的改動記進 CHANGES.md。
  - README 那一半已被 [[Task 24]] 的 b0e6838 一起 commit，內容沒有遺失。
  - 中文版走 chinese run 261119.82 與 261119.83。
- Step 9：第七次 check-skill（run 261119.16）
  - 4 項，2 個 issue、2 個 recommendation，見表 8；都是上一輪改的句子沒有連帶改到別處。
  - lifecycle record 的不一致記成 checker defect。
- Step 9：套用 run 261119.16 的選擇
  - SKILL pair 與 README pair 套用 4 項；linkStyle 用 script 重排並核對顏色。
  - 中文版走 chinese run 261119.88 與 261119.89。
- Step 9：第八次 check-skill（run 261119.17）
  - 4 個 issue，見表 9；4.1 與 4.2 是順著上一輪改的 **prompt log** 定義追出來的。
- Step 9：套用 run 261119.17 的選擇
  - **prompt log** 都從 Prompts.md 讀；Dataflow 加上 git history 與四條藍色箭頭。
  - 中文版走 chinese run 261119.90 與 261119.91。
- Step 9：第九次 check-skill（run 261119.18）
  - 3 項，2 個 issue、1 個 recommendation，見表 10。
  - 使用者請我白話解釋 4.1，之後要 review page 也有同樣的按鈕，開了 [[Task 151]]。
- Step 9：套用 run 261119.18 的選擇
  - 使用者讀過 [[Task 151]] 的白話解釋之後選了 3 項；**cycle** 寫出第一個 cycle 從第一次 update 起。
  - 中文版走 chinese run 261119.93 與 261119.94。
- Step 9：第十次 check-skill（run 261119.19）
  - 只剩 check 4 的 2 項，都來自上一輪改的 **cycle** 與 **prompt log**；每一項都有白話解釋。
- Step 9：套用 run 261119.19 的選擇
  - Step 3 與 Step 7 不再重說 cycle 的界線；Step 1、3 與 7 寫進 Prompts.md 的那一筆指名它的 command。
  - 中文版走 chinese run 261119.96 與 261119.97。
- Step 9：自動迴圈
  - 問了使用者 6 個問題：decision entry 選 best、最多 20 輪、遇到要改 imp-app 以外的檔或改變行為就停。
  - 第 1 輪 run 261119.21 六個 check 都是 ✅，沒有 entry；Step 9 勾掉。
- 結案
  - 使用者要完成本 task；問了問題之後決定只完成本 task，[[Task 136]] 仍是進行中。
  - 兩處不一致、兩個 unknown 與「沒有判準比對 MUST FOLLOW 與 step」移到新的 [[Task 153]]。
  - 「2. 結論」改寫成最後的結果，表 1 是每一次 check-skill 的項數。

#### 當天成果

- 狀態：完成——imp-app 有了 doc 指令，update 只改程式；`/check-skill imp-app` 跑了 11 次、套用 10 輪，run 261119.21 六個 check 都通過；MUST FOLLOW 與 step 不一致的兩處交給 [[Task 153]]
- imp-app 的 Step 7 範例拆開，C4 model 的比對真的會跑；run 261118.16 的 20 項套用了。
- Step 9 跑了 10 次 check-skill、套用 9 輪，entry 從 13 項降到 0 項；Skills Dashboard 的 imp-app 是 ✅ 0 · 0。
- playwright-cli 匯入 `skill-groups/external/`；imp-app 有了 README pair（[[Task 24]]）。
- 開了 [[Task 146]]、[[Task 151]] 與 [[Task 153]]。
- 問題：[[Task 24]] 的 b0e6838 把本 task 還沒 commit 的 README 修改一起 commit 進去；內容沒有遺失，沒有改寫歷史。
- commit：從 cbd6ff8 到 6a28680 共 23 個 `task 136.1:`、7a78649，以及結案的這一個；都只在本地。

**表 3：check-skill run 261119.1 的判定**

| Check | 判定 | issue | recommendation | entry |
| --- | --- | --- | --- | --- |
| 1 Template alignment | ❌ | 1 | 1 | 1.1、1.2 |
| 2 Config conformance | ❌ | 1 | 1 | 2.1、2.2 |
| 3 Description accuracy | ⚠️ | 0 | 1 | 3.1 |
| 4 Terminology usage | ❌ | 2 | 3 | 4.1–4.5 |
| 5 Cross-platform compatibility | ❌ | 1 | 2 | 5.1–5.3 |
| 6 Dataflow | ➖ | 0 | 0 | — |

**表 4：check-skill run 261119.5 的判定**

| Check | 判定 | issue | recommendation | entry |
| --- | --- | --- | --- | --- |
| 1 Template alignment | ❌ | 1 | 1 | 1.1、1.2 |
| 2 Config conformance | ⚠️ | 0 | 1 | 2.1 |
| 3 Description accuracy | ✅ | 0 | 0 | — |
| 4 Terminology usage | ❌ | 1 | 2 | 4.1–4.3 |
| 5 Cross-platform compatibility | ❌ | 1 | 2 | 5.1–5.3 |
| 6 Dataflow | ➖ | 0 | 0 | — |

**表 5：check-skill run 261119.9 的判定**

| Check | 判定 | issue | recommendation | entry |
| --- | --- | --- | --- | --- |
| 1 Template alignment | ❌ | 1 | 0 | 1.1 |
| 2 Config conformance | ✅ | 0 | 0 | — |
| 3 Description accuracy | ✅ | 0 | 0 | — |
| 4 Terminology usage | ❌ | 3 | 1 | 4.1–4.4 |
| 5 Cross-platform compatibility | ⚠️ | 0 | 1 | 5.1 |
| 6 Dataflow | ➖ | 0 | 0 | — |

**表 6：check-skill run 261119.12 的判定**

| Check | 判定 | issue | recommendation | entry |
| --- | --- | --- | --- | --- |
| 1 Template alignment | ❌ | 1 | 1 | 1.1、1.2 |
| 2 Config conformance | ✅ | 0 | 0 | — |
| 3 Description accuracy | ✅ | 0 | 0 | — |
| 4 Terminology usage | ❌ | 2 | 1 | 4.1–4.3 |
| 5 Cross-platform compatibility | ✅ | 0 | 0 | — |
| 6 Dataflow | ➖ | 0 | 0 | — |

**表 7：check-skill run 261119.15 的判定**

| Check | 判定 | issue | recommendation | entry |
| --- | --- | --- | --- | --- |
| 1 Template alignment | ⚠️ | 0 | 4 | 1.1–1.4 |
| 2 Config conformance | ✅ | 0 | 0 | — |
| 3 Description accuracy | ✅ | 0 | 0 | — |
| 4 Terminology usage | ❌ | 2 | 1 | 4.1–4.3 |
| 5 Cross-platform compatibility | ✅ | 0 | 0 | — |
| 6 Dataflow | ❌ | 1 | 3 | 6.1–6.4 |

**表 8：check-skill run 261119.16 的判定**

| Check | 判定 | issue | recommendation | entry |
| --- | --- | --- | --- | --- |
| 1 Template alignment | ⚠️ | 0 | 1 | 1.1 |
| 2 Config conformance | ✅ | 0 | 0 | — |
| 3 Description accuracy | ✅ | 0 | 0 | — |
| 4 Terminology usage | ❌ | 1 | 1 | 4.1、4.2 |
| 5 Cross-platform compatibility | ✅ | 0 | 0 | — |
| 6 Dataflow | ❌ | 1 | 0 | 6.1 |

**表 9：check-skill run 261119.17 的判定**

| Check | 判定 | issue | recommendation | entry |
| --- | --- | --- | --- | --- |
| 1 Template alignment | ✅ | 0 | 0 | — |
| 2 Config conformance | ✅ | 0 | 0 | — |
| 3 Description accuracy | ✅ | 0 | 0 | — |
| 4 Terminology usage | ❌ | 2 | 0 | 4.1、4.2 |
| 5 Cross-platform compatibility | ✅ | 0 | 0 | — |
| 6 Dataflow | ❌ | 2 | 0 | 6.1、6.2 |

**表 10：check-skill run 261119.18 的判定**

| Check | 判定 | issue | recommendation | entry |
| --- | --- | --- | --- | --- |
| 1 Template alignment | ✅ | 0 | 0 | — |
| 2 Config conformance | ✅ | 0 | 0 | — |
| 3 Description accuracy | ✅ | 0 | 0 | — |
| 4 Terminology usage | ❌ | 1 | 0 | 4.1 |
| 5 Cross-platform compatibility | ✅ | 0 | 0 | — |
| 6 Dataflow | ❌ | 1 | 1 | 6.1、6.2 |

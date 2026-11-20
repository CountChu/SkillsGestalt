# Task 132.3 - c4 改成只讀 app

**Status**：
- 完成——c4 只讀 app 的原始碼，每個元素以 property `source` 註明出處，詢問部署在寫檔之後，舊版 c4 畫的部署不留；七次 run 的驗證通過，重跑的 check-skill 261117.5 六項全是 ✅。

**Goal**：
- c4 只讀 app 的原始碼寫出 C4 model，不讀 RSDC 與它的 twin；說明與動詞片語用英文。
  - 每個元素註明出處，也就是程式碼的檔案路徑；id 只從程式碼產生，每次都一樣。
  - 輸出在 app 的 `docs/c4/`；gen-rsdc-skill 的情況在 skill 的 `references/c4/`。
  - `workspace.dsl` 已經存在時改成更新，列出新增、刪除與改名的元素與關係。
  - 跑 `structurizr export -f mermaid`，每個 view 一個 `.mmd`，給呼叫的 skill 嵌進 RSDC。
- 詢問部署移到寫檔之後，只在 workspace file 沒有部署時才問。
- SKILL.md、README、c4-modeling-rules.md 與它們的 twin 一起改，CHANGES.md 加 entry；在 InvFinSight 上驗證，`/check-skill c4` 的結果都有決定。

**Raised**：
- 2026-11-16，[[Task 132]] 決定採用「目前的方案」。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.8]] - check-rsdc 以檔案路徑比對 RSDC 與 workspace.dsl | 等這個 task 定好每個元素的檔案路徑格式，再以檔案路徑比對 RSDC 與 `workspace.dsl`。 |
| [[Task 132.4]] - gen-rsdc-app、gen-rsdc-skill 與 imp-app 呼叫 /c4 {app} | 的 skill 呼叫 `/c4 <app 的目錄>`，嵌入 `views/structurizr-<key>.mmd`；和使用者對好的名稱，c4 更新時會保留。 |

## 1. 背景

- [c4](../skill-groups/common/skills/c4/SKILL.md) 原本讀 RSDC 與它的 twin，寫 RSDC 旁邊的 `c4/workspace.dsl`；說明與動詞片語用 twin 的繁體中文。
- `workspace.dsl` 已經存在時，Step 3 只問「取代或停止」，是整份重寫。
- MUST FOLLOW 寫著 "Put nothing in the model that the RSDC does not give"。

其他關係：

- c4 改好後，InvestForge 要對 InvFinSight 重跑 `/c4 {app}`，這件事不在這個 workspace。

## 2. 結論

- c4 的參數只剩 app 的目錄，從原始碼讀出 model，不讀 RSDC 與它的 twin；目錄有 `SKILL.md` 時當成 skill，讀它執行的程式；每項改動見表 1。
- 每個元素以 `properties { "source" "<路徑>" }` 註明出處：路徑從 app 根目錄起算，兩個以上以 `, ` 分隔，設定檔給的位址或路徑寫成 `app.config.json#quotes.tpex.url`。
  這是 [[Task 132.8]] 比對時要讀的格式，`structurizr export -format json` 讀得到。
- id 依 modeling rules 的規則只從原始碼產生；更新時，同 id 的元素保留舊檔的名稱，所以 [[Task 132.4]] 和使用者對好的名稱不會被蓋掉。
- 使用者的決定，見「收集的資料」的「決定」一節；我自己另外定的三項：原始碼沒給部署、舊檔有時，沿用舊檔的部署不再問；「打開頁面」也算一個動作，條件是 server 為它讀寫資料或連到外部系統；每個 dynamic view 的第一步從啟動動作的 person 開始。
- 驗證：在 InvFinSight 的副本上跑兩次 `/c4`；部署移到寫檔之後再跑三次；做完兩件待辦後，在放了舊檔的副本上再跑兩次，見表 2。
- `/check-skill c4`（run 261117.1）找到 4 個 issue、2 個 recommendation，使用者全部套用，4.2 與 6.3 都選 (a)；重跑的 run 261117.2 六項全是 ✅，Dashboard 的「待重新檢查」已清掉，見表 3。
- 套用 6.3(a) 時，使用者也決定名稱與先前 run 的部署都從 workspace file 本身取，previous workspace file 只給 Step 4 比對差異；modeling rules 的「Updating a Workspace File」改說 workspace file 已經存在時。
- 使用者接著決定把詢問部署移到寫檔之後：Step 2 寫 workspace file，保留同 id 的名稱，原始碼沒給部署時也保留舊檔的部署；Step 3 只在 workspace file 沒有部署時才問，並把答案寫進 workspace file；選「不要 Deployment view」時，software system 加上值為 `none` 的 property `deployment`，之後不再問；見「收集的資料」的「部署移到寫檔之後」一節。
- 重跑的 check-skill 261117.3 只有 check 4 找到 1 個 issue：Step 2 與 Step 3 重述了這次加進 modeling rules 的兩條部署規則；使用者選 (b) 套用，再重跑的 261117.4 六項全是 ✅，Dashboard 的「待重新檢查」已清掉，見表 4。
- 套用 4.1(b) 時記下的兩件待辦也做了，見「收集的資料」的「做完兩件待辦」一節：
  - c4 由元素沒有 property `source` 認出舊版 c4 從 RSDC 畫的 workspace file，不留它的部署，因為它以舊 id 指稱各個 container；同 id 的元素照樣保留舊名。
    CHANGES.md 的 2026-11-17 那一則跟著說明。
  - Step 1 寫明 model file 的每個字串都加雙引號，因為沒有引號的字串會在 `{...}` 裡的逗號處被 YAML 截斷而不報錯。
- 重跑的 check-skill 261117.5 六項全是 ✅。
- 留下的問題：property `deployment` 為 `none` 這條路還沒有在 run 中驗證過，因為兩次問部署時使用者都選了一台電腦。
- 照現行的 DFD.md 重畫 c4 `README.md` 的 Dataflow，並重記 c4 的 `README.md` 與 `README-tw.md` 記錄的 DFD.md，[[Task 132.7]] 要重記的 README 剩 11 份。

**表 1：改了的檔**

| 檔 | 改了什麼 |
| --- | --- |
| [SKILL.md](../skill-groups/common/skills/c4/SKILL.md) 與 twin | prompt 改成 app 的目錄；Step 0 判斷 app 或 skill、把舊的 workspace file 存成 previous workspace file；Step 1 從原始碼讀 model，model file 的字串加雙引號；Step 2 寫 workspace file，保留同 id 的名稱與原始碼沒給時的舊部署，也讀舊檔的元素是否有 property `source`，並寫明 `run step 2` 之後要再跑 Step 4；Step 3 只在 workspace file 沒有部署時詢問，答案寫進 workspace file；Step 4 用 `--previous`；新增 Step 5 Export the views；原 Step 5 改成 Step 6；description 縮到 1020 個字元 |
| [c4-modeling-rules.md](../skill-groups/common/skills/c4/references/c4-modeling-rules.md) 與 twin | 「From an RSDC to a C4 Model」改成「From the Source to a C4 Model」：source、id、名稱、container、component、dynamic view 與部署的規則；新增 property 一詞與「Updating a Workspace File」；描述、動詞片語、標題與註解用英文；property `deployment` 為 `none`，以及更新時留下舊部署的規則；元素沒有 property `source` 的舊檔不留部署 |
| [check_dsl.py](../skill-groups/common/skills/c4/scripts/check_dsl.py) | `--previous` 比對新舊兩份 workspace file，列出新增、刪除、改名的元素與新增、刪除的關係；`no_source` 列出沒有 source 的元素 |
| [README.md](../skill-groups/common/skills/c4/README.md) 與 twin | Dataflow 重畫成七個 step，加上 previous workspace file 與 view files，Steps 2、3、4 與 workspace file 之間是雙頭箭頭；Step Purposes、Files Each Step Uses 與 When the Skill Is Changed 跟著改；重記 DFD.md |
| [CHANGES.md](../skill-groups/common/CHANGES.md) | 2026-11-17 一則，Forge 以新的 prompt 重跑 `/c4`；部署移到寫檔之後、舊檔的部署不留、同 id 的元素保留舊名，也寫在這一則 |

**表 2：在 InvFinSight 副本上的 run**

| run | 結果 |
| --- | --- |
| c4 261117.1 | validate 一次就過；沒有缺 source 的元素；每個元素都在某個 view；17 個 view 各匯出一個 `.mmd`；Structurizr local 有回應 |
| c4 261117.2 | 先把 `User` 改成 `The reader`，模擬 [[Task 132.4]] 的對名稱 step；id 與第一次相同，差異清單是空的，`The reader` 保留在 kept_names，新舊 workspace file 逐位元相同；view 檔只差這個名稱 |
| c4 261117.3 | 部署移到寫檔之後的更新 run，副本有 `start.sh`：Step 3 不問，`deployment: source`；差異清單是空的，`The reader` 保留；14 個 finding 都是預期的；17 個 view 各匯出一個 `.mmd`，Structurizr local 顯示 17 個 view |
| c4 261117.4 | 第一次 run，副本拿掉 `start.sh` 與 `start.cmd`：Step 3 問部署，使用者選一台電腦，deployment environment 與 Deployment view 寫進 workspace file；validate 一次就過，多一個 finding：deployment node 沒有 technology，因為回答沒給，Step 4 判 keep |
| c4 261117.5 | 同一個副本再跑一次：Step 3 不問，`deployment: kept`；Step 2 寫出的檔和先前逐位元相同，差異清單是空的；Step 6 沿用已開的 Structurizr local |
| c4 261117.6 | 沒有 start script 的副本，放進 InvestForge 的舊 workspace.dsl 與 workspace.json：Step 2 不留舊部署，新檔沒有任何 `ifs.*`，`tpex` 保留舊名 "TPEx daily closes"；Step 3 問部署，使用者選一台電腦；比起舊檔，元素新增 27、刪除 28、改名 0；model file 的每個字串都有雙引號 |
| c4 261117.7 | 同一個副本再跑一次：Step 2 留下 261117.6 寫的部署，寫出的檔和先前逐位元相同；Step 3 不問，`deployment: kept`；差異清單是空的；Step 6 沿用已開的 Structurizr local |

**表 3：check-skill 261117.1 的項目**

| 項目 | 問題 | 結果 |
| --- | --- | --- |
| 1.1 | description 1297 個字元，超過 1024 | 已套用：換成 1020 個字元的版本，twin 重譯 |
| 4.1 | Step 1 重述 modeling rules 對 dynamic flow 的規則 | 已套用：改成照 modeling rules 所說 |
| 4.2 | 只讀原始碼、語言與保留名稱等規則寫了二到四份 | 已套用 (a)：MUST FOLLOW 與 modeling rules 保留，Step 1 與 Step 3 改成照 modeling rules 所說 |
| 6.1 | `CK4 --> S5` 應該是藍線 | 已套用：linkStyle 加上這條邊 |
| 6.2 | `run step 3` 會丟掉 Step 4 的修正 | 已套用：Step 3 寫明之後要再跑 Step 4 |
| 6.3 | Step 0 讀了 Step 3 之後才寫的 workspace file | 已套用 (a)：Step 2 與 Step 3 讀 workspace file 本身，圖畫成 `S3 <--> DSL` |

**表 4：check-skill 261117.3 的項目**

| 項目 | 問題 | 結果 |
| --- | --- | --- |
| 4.1 | Step 2 第 3 項與 Step 3 的「no Deployment view」一項，重述了 modeling rules 對部署的兩條規則 | 已套用 (b)：兩項改成照 modeling rules 所說，modeling rules 拿掉「a later run keeps it and does not ask again」；重跑的 261117.4 六項全是 ✅ |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 決定

動手前問了使用者 8 個問題，都照建議選：
- 檔案路徑寫在 properties 的 `source`，technology 改回執行期或格式。
- 目錄有 `SKILL.md` 就是 skill，輸出到 `references/c4/`；參數仍只有一個。
- 更新時保留同 id 的名稱，直接寫檔並列出差異，不再問「取代或停止」。
- dynamic view 是使用者在頁面上能啟動、會呼叫 server 的每個動作，或 skill 程式的每個命令。
- `.mmd` 放在 C4 Dir 的 `views/`，是 last output。
- 差異清單與 source 的檢查都由 `check_dsl.py --previous` 做。
- 驗證在 scratchpad 的 InvFinSight 副本上跑，不動 InvestForge。
- 跑 `/check-skill c4`；[[Task 132.2]] 漏跑的兩項 README 檢查記成 132.2 的待辦，132.2 改回進行中；完成後 commit。

#### 實作與驗證

- structurizr 的 JSON export 以 `linkedRelationshipId` 標示由其他關係推導出來的關係，InvFinSight 的舊 model 有 63 條關係，其中 33 條是推導的；`--previous` 只比 DSL 宣告的關係。
- 以 software system 為範圍的 dynamic view 只能畫 container 之間的呼叫，所以規則寫成：每一步在兩個 container 之間，或在 container 與 person、external system 之間，同一個 container 裡 component 之間的呼叫不算一步。
- 在 InvFinSight 副本上，model 有 2 個 person、6 個 external system、8 個 container、12 個 component、39 條關係與 11 個 dynamic flow；dynamic view 以控制項的 id 或 `load` 命名，例如 `Dynamic-index-fetchForm`、`Dynamic-history-load`。
- 打開 history 頁時會寫出 Record export，所以「打開頁面」也要算一個動作；只問設定的頁面（`/api/config` 由 Node 從記憶體回答）不算。
- c4 的 `README.md` 與 `README-tw.md` 有別的 session 還沒 commit 的第 7、8 行；README-tw 的 change set 照 [[Task 132.2]] 的做法在 HEAD 的暫時 worktree 取得。
- 套用 check-skill 的項目時，SKILL-tw 已有這次未 commit 的修改，chinese 的 `diff_md.py` 會判 FULL；改在 scratchpad 建一個暫時的 git repo，放入目前的 SKILL.md 與 twin 當 baseline，取得 INCREMENTAL 的 change set，不在這個 repo 留下 commit。
- chinese run：261117.1 改 modeling rules 的 twin，261117.2 改 SKILL-tw，261117.3 改 README-tw，261117.4 套用 check-skill 項目後改 SKILL-tw；四個都是 `check_parity.py` 0 failure、`diff_md.py --verify` 通過。
- 驗證用的 Structurizr local 開在 8081，驗證後已關閉。

#### 套用 6.1–6.3

- 使用者問這三項是否和 c4 有關：都是 c4 自己的 `README.md` Dataflow 與它的 step，和 c4 畫出的 model、RSDC 無關；skill 的 README 仍照 DFD.md 畫 Dataflow（[[Task 132.7]]）。
- 使用者選 `fix 6.1 6.2 6.3(a)`，再回答了 6 個問題，都照建議選：Step 2 與 Step 3 都讀 workspace file 本身；modeling rules 的那一句改成 workspace file；6.2 那一句只放 Step 3；六項 check 全部重跑；圖說改寫成 workspace file 在 run 開始前就存在；重跑乾淨就標完成並 commit。
- 重算 Dataflow 的藍線：46 條邊中 26 條是藍線，`DSL --> S2` 是黑線，因為 Step 2 只在其中找部署。
- chinese run：261117.5 改 SKILL-tw，261117.6 改 modeling rules 的 twin，261117.7 在 HEAD 的暫時 worktree 改 README-tw；三個都是 `check_parity.py` 0 failure、`diff_md.py --verify` 通過。
- 重跑的 check-skill 261117.2：workspace file 列在 records_read_as_found，是更新時 run 開始前就有的檔，第一次執行時 Step 0 與 Step 2 不讀它，所以不是 issue；[SKILL.md](../skill-groups/common/skills/c4/SKILL.md) 第 255 行提到的 Step 4 是控制流程。

#### 部署移到寫檔之後

- 使用者問 workspace.dsl 由哪個 step 產生、為何讀部署的 step 要讀 DSL，接著要求把那個 step 移到後面，確定有 DSL 再執行。
- 使用者回答了 6 個問題，都照建議選：
  - 新的順序是 0 Warmup、1 讀原始碼成 model、2 寫 workspace file、3 取得部署、4 檢查、5 匯出 view、6 開圖。
  - 寫檔的 step 像名稱一樣保留舊部署；原始碼有部署時用原始碼的。
  - 部署的 step 自己把 deployment environment 與 Deployment view 寫進 DSL，Steps 2、3、4 輪流修改它。
  - 「不要 Deployment view」記成 software system 的 property `deployment` 為 `none`，之後的 run 保留它，不再問。
  - 直接改 CHANGES.md 已 commit、未發布的 2026-11-17 那一則。
  - 記在 132.3：改回進行中，兩種情形都驗，重跑 `/check-skill c4`，照之前的方式 commit。
- 實作時另外定的：Step 3 判斷 `source` 或 `kept` 時讀 `step_1.yaml` 的 `deployment_found`，不讀 `step_2.yaml`。
  否則同一個 run 再跑一次 `run step 3` 時，會把 Step 3 自己先前寫的部署標成 `source`；所以 `step_2.yaml` 不再有 `kept_deployment`，README 的 `CK1 --> S3` 是藍線。
- 順手改了 README「When the Skill Is Changed」裡三處過時的 step 編號：讀「Writing the DSL」的是 Steps 2、3、4，open_viewer.py 由 Step 6 執行，model file 的鍵由 Steps 1 到 4 使用。
- 驗證的 Step 1 沿用 261117.2 的 model.yaml，因為 Step 1 沒改、原始碼也沒變。
  那份 model.yaml 以 YAML flow style 寫成，含逗號而沒加引號的描述與動詞片語在逗號處被截斷，例如 "The folder of the app, with its configuration and its data." 只剩前半；這次先接回再跑。
  這是我手寫 model.yaml 的問題，不是 c4 的；但 c4 的 Step 1 沒有提醒這一點。
- 三次 run 的結果見表 2；驗證用的 Structurizr local 開在 8081，驗證後已關閉，使用者在 8080 的伺服器沒動。
- chinese run：261117.8 改 SKILL-tw，261117.9 改 modeling rules 的 twin，261117.10 在 HEAD 的暫時 worktree 改 README-tw；三個都是 `check_parity.py` 0 failure、`diff_md.py --verify` 通過。
- `depends_on.py check` 全是 UNCHANGED；三組檔案經 `reformat_md.py` 後沒有變。
- 重跑的 check-skill 261117.3：check 1、2、3、5、6 是 ✅；check 4 的 4.1 見表 4。
  三筆 forward reference 都是控制流程：Step 2 說沒有部署時由 Step 3 詢問，以及 `run step 2` 之後要再跑 Step 4。
- 從 RSDC 畫出的舊 workspace.dsl 有部署、原始碼又沒給時，Step 2 會留下它；這件事在調換順序之前就有，見「結論」的留下的問題。

#### 套用 4.1(b)

- 使用者在審核頁選 (b)，在對話說「套用」，再回答了 6 個問題，都照建議選：
  - Step 2 第 3 項用審核頁的原文。
  - Step 3 的「no Deployment view」一項不寫理由。
  - modeling rules 第 115 行冒號後的整句拿掉。
  - 舊 workspace.dsl 的部署與 model.yaml 的引號兩件，只記成待辦。
  - 六項 check 全部重跑。
  - 重跑乾淨後，132.3 保持進行中並 commit。
- 現在「不再問」只寫在 Step 3 的第一項，是 step 自己的判斷；Step 2 第 3 項與 Step 3 的那一項只說照 modeling rules，modeling rules 只寫 DSL 裡有什麼。
- chinese run：261117.11 改 SKILL-tw，261117.12 改 modeling rules 的 twin；兩個都是 `check_parity.py` 0 failure、`diff_md.py --verify` 通過。
- 重跑的 check-skill 261117.4 六項全是 ✅；Dashboard 的 Terminology usage 從 ❌ 1 · 0 變回 ✅ 0 · 0，「待重新檢查」清掉。

#### 做完兩件待辦

- 看了實際情形：InvestForge 的 `InvFinSight/docs/c4/workspace.dsl` 是 c4 run 261115.1 依 RSDC 寫的，元素一個 property `source` 也沒有；它的部署 `Standalone` 指向 `ifs.pages`、`ifs.node` 這類舊 id，說明是繁體中文；只有 `maintainer` 與 `tpex` 兩個 id 和新的相同。
  InvFinSight 自己有 `start.sh`，部署取自原始碼，所以不受影響；受影響的是沒有 start script 的 app。
- model.yaml：c4 的 script 都不解析它，Step 2 的 agent 讀的是文字；截斷只發生在用 YAML 解析器讀它的程式，例如我驗證用的 helper。
- 使用者回答了 7 個問題，都照建議選：
  - c4 自己認出舊檔：元素沒有 property `source` 的 workspace file，部署不留。
  - 舊檔裡同 id 的名稱照樣保留。
  - Step 1 寫明 model file 的每個字串都加雙引號。
  - 驗證：舊檔放進沒有 `start.sh` 的副本跑兩次。
  - 直接改 CHANGES.md 的 2026-11-17 那一則。
  - MUST FOLLOW 不寫這個例外，只寫在 modeling rules。
  - 重跑六項 check，乾淨就標完成並 commit。
- 驗證的 run 261117.6 問部署時，使用者選了一台電腦，沒有照計畫選「不要 Deployment view」，所以 property `deployment` 為 `none` 的路徑仍沒有在 run 中驗證過。
- chinese run：261117.13 改 SKILL-tw，261117.14 改 modeling rules 的 twin，261117.15 在 HEAD 的暫時 worktree 改 README-tw；三個都是 `check_parity.py` 0 failure、`diff_md.py --verify` 通過。
- 重跑的 check-skill 261117.5 六項全是 ✅；新加的兩句都不重述 reference：引號是 Step 1 自己的規則，舊檔的處理照 modeling rules。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ 參數只有 app 的目錄；c4 讀原始碼，不讀 RSDC 與它的 twin。
  gen-rsdc-skill 呼叫時，app 是 skill 執行的那組程式。
- ✅ [c4-modeling-rules.md](../skill-groups/common/skills/c4/references/c4-modeling-rules.md) 的 "From an RSDC to a C4 Model" 改寫成從原始碼讀出 model；說明與動詞片語用英文。
- ✅ 輸出位置：app 的 `docs/c4/`；gen-rsdc-skill 的情況放在 skill 的 `references/c4/`。
- ✅ id 只從程式碼產生，每次都一樣，讓 `workspace.json` 的版面不掉。
- ✅ Step 3 從「取代或停止」改成更新：列出新增、刪除與改名的元素與關係。
- ✅ MUST FOLLOW 改成每個元素註明出處，也就是程式碼的檔案路徑。
- ✅ 加一步跑 `structurizr export -f mermaid`，產生每個 view 的 `.mmd`，給呼叫的 skill 嵌進 RSDC。
- ✅ SKILL.md、README、c4-modeling-rules.md 與它們的 twin 一起改；CHANGES.md 加 entry。
- ✅ 使用者決定 check-skill 261117.1 的 6.1–6.3 之後，照決定套用或略過，再重跑 `/check-skill c4`。
  三項都套用，重跑的 261117.2 六項全是 ✅。
- ✅ 把詢問部署移到寫檔之後：Step 2 寫檔並保留舊部署，Step 3 只在 workspace file 沒有部署時問，答案寫進 workspace file；「不要」記成 property `deployment` 為 `none`。
- ✅ 驗證兩種情形：有 `start.sh` 的更新 run 不問；沒有 `start.sh` 與 `start.cmd` 的第一次 run 會問，第二次不問。
- ✅ 使用者決定 check-skill 261117.3 的 4.1 之後，照決定套用或略過，再重跑 `/check-skill c4`。
  選 (b) 套用，重跑的 261117.4 六項全是 ✅。
- ✅ 決定怎麼處理從 RSDC 畫出的舊 workspace.dsl 的部署：原始碼沒給部署時，Step 2 會留下它，它的 `containerInstance` 用舊 id、說明是繁體中文。
  c4 由元素沒有 property `source` 認出舊檔，不留它的部署；同 id 的名稱照樣保留。
- ✅ 決定 c4 的 Step 1 要不要提醒：model.yaml 中含逗號的字串要加引號，否則 YAML flow style 在逗號處截斷它。
  Step 1 寫明每個字串都加雙引號。

## 5. 驗證

- 對 InvFinSight 跑兩次 `/c4 {app}`：第二次的 id 與第一次一樣，差異清單是空的。
  結果：通過，見表 2。
- 每個元素有檔案路徑當出處；說明是英文。
  結果：通過，`no_source` 是空的。
- c4 README 的「After a change」：三組 twin 的 `check_parity.py` 0 failure，`depends_on.py check` 全是 UNCHANGED，`/check-skill c4` 的 run 261117.2 六項全是 ✅。
  結果：通過，見表 3。
- 部署移到寫檔之後：有 `start.sh` 的副本更新時 Step 3 不問；拿掉 `start.sh` 與 `start.cmd` 的副本第一次 run 問一次，第二次不問。
  結果：通過，見表 2。
- 部署移到寫檔之後的「After a change」：三組 twin 0 failure，`depends_on.py check` 全是 UNCHANGED，`/check-skill c4` 的 run 261117.3 在 check 4 找到 1 個 issue。
  結果：4.1 套用 (b) 之後，重跑的 261117.4 六項全是 ✅，見表 4。
- 舊檔：InvestForge 的舊 workspace.dsl 放進沒有 `start.sh` 的副本，第一次 run 不留舊部署、`tpex` 保留舊名、Step 3 會問，第二次不問。
  結果：通過，見表 2；property `deployment` 為 `none` 的路徑沒有驗證到。
- 做完兩件待辦後的「After a change」：三組 twin 0 failure，`depends_on.py check` 全是 UNCHANGED，`/check-skill c4` 的 run 261117.5 六項全是 ✅。
  結果：通過。

## 6. 知識

### 適合寫成新 topic

- 標題：YAML flow mapping 中沒加引號的逗號會截斷字串。
  內容：`{name: App folder, description: The folder of the app, with its data.}` 讀出的 description 只有 "The folder of the app"，後半變成一個沒有值的鍵，YAML 解析器不報錯；block style 中，空格後的 `#` 開始註解，也會截斷字串；字串加雙引號就不會。
  來源：這個 task 驗證 c4 時手寫的 model.yaml，見「收集的資料」的「部署移到寫檔之後」一節。

### 適合併進現有 topic

—

### 不算知識

- InvFinSight 的副本與各次 run 的 Working Dir 只在 session 的 scratchpad 與 `checkpoints/c4/`，重開機或清理後可能不在。
- `structurizr export -format mermaid -output <目錄>` 的檔名是 `structurizr-<key>.mmd`，subgraph 的標題是「System Context View: …」這類固定格式。

## 7. 日誌

### 2026-11-16

#### 當天摘要

- 提出
  - 建立 sub task，內容來自 [[Task 132]] 的「目前的方案」。
- 新開 Task 132.8
  - [[Task 132.2]]：新開的 [[Task 132.8]] 等這個 task，以 c4 為每個元素註明的檔案路徑比對 RSDC 與 `workspace.dsl`。

#### 當天成果

- 狀態：尚未開始——c4 的參數只剩 app，從原始碼讀出 model，寫英文的 `docs/c4/workspace.dsl`，更新時 id 穩定並列出差異，再 export 成 mermaid。

### 2026-11-17

#### 當天摘要

- 改寫 c4
  - 改寫 c4：只讀 app 的原始碼，每個元素有 source，更新時保留名稱並列出差異，新增 Export the views；在 InvFinSight 副本上跑兩次驗證通過。
- 第一次 /check-skill c4
  - 跑 `/check-skill c4`，使用者套用 1.1、4.1 與 4.2(a)；6.1–6.3 標「?」，等說明後決定。
  - 套用 check-skill 的 6.1、6.2 與 6.3(a)：Step 2 與 Step 3 改讀 workspace file 本身，README 的 Dataflow 跟著改；重跑 `/check-skill c4`（261117.2）六項全是 ✅，task 完成。
- 重畫 README 的 Dataflow
  - 重畫 c4 README 的 Dataflow，重記 DFD.md（[[Task 132.7]]）。
- 詢問部署移到寫檔之後
  - 把詢問部署移到寫檔之後：Step 2 寫 workspace file，Step 3 只在沒有部署時才問；三次 run 驗證通過；重跑 `/check-skill c4`（261117.3）找到 4.1，task 改回進行中。
  - 套用 check-skill 的 4.1(b)，重跑 `/check-skill c4`（261117.4）六項全是 ✅；舊 workspace.dsl 的部署與 model.yaml 的引號記成待辦，task 仍在進行中。
- 結案
  - 做完兩件待辦：c4 不留舊版 c4 從 RSDC 畫的部署，Step 1 寫明 model file 的字串加雙引號；兩次 run 驗證通過，重跑 `/check-skill c4`（261117.5）六項全是 ✅，task 完成。

#### 當天成果

- 狀態：完成——c4 只讀 app 的原始碼，每個元素以 property `source` 註明出處，詢問部署在寫檔之後，舊版 c4 畫的部署不留；七次 run 的驗證通過，重跑的 check-skill 261117.5 六項全是 ✅。

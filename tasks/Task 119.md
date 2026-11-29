# Task 119 - 新增 check-rsdc skill：對照 RSDC-Standard.md 檢查一份 RSDC

**Status**：
- 完成——check-rsdc 已建立並通過 check-skill（run 261115.11 六項全 ✅），在 InvFinSight 第 2 章找到 25 處 forward reference。

**Goal**：
- 新的 skill check-rsdc：對照 [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) 檢查一份現成的 RSDC，含 README.md 與 SKILL-tw.md。
- `check_rsdc.py` 搬到 `skill-groups/common/scripts/` 共用，各處路徑跟著改，CHANGES.md 加一筆。
  - 認得不合 template 格式的章節標題，並列出第 1 章的程式名稱。
- 用 `/check-skill check-rsdc` 檢查新的 skill。
- 用 InvestForge 的 InvFinSight-RSDC.md 驗證：找到第 2 章那約 20 處 forward reference。

**Raised**：
- 2026-11-14，InvestForge 的 InvFinSight-RSDC.md 被使用者發現 1.5 指向 2.1，臨時 script 掃出約 26 處 forward reference；使用者問有沒有 skill 檢查 RSDC，沒有，要求開 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 123]] - 改寫 STE 檔裡的 reader | 改寫其他 STE 檔裡的 reader，在本 task 決定不核准這個字。 |
| [[Task 125]] - 給 check-rsdc 一個審核頁，在頁面上選要套用的 item | 給 check-rsdc 一個審核頁，並以 check-skill 再查 check-rsdc 三次。 |

## 1. 背景

- [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) 規定每一章的責任，例如 No Forward Reference（包括跨章）、第 1 章不能寫系統怎麼做事、每條規則要寫出違反時會壞掉什麼。
- 現有與 RSDC 有關的 skill 都不檢查一份現成的 RSDC：
  - gen-rsdc-app 從程式重寫整份 RSDC，只把自己的 template 對照標準。
  - gen-rsdc-skill 替 skill 的程式系統寫 RSDC。
  - check-md-deps 只查 header quote 的依賴與 twin。
  - chinese 的 `check_parity.py` 只查中英兩份的結構。
  - check-skill 只查 SKILL.md 與 README.md。
- 在 InvestForge 的 Task 24 中，InvFinSight-RSDC.md 的 forward reference 是用臨時 regex 掃的，可能有漏掉的寫法；第 1 章 6 處已修，第 2 章約 20 處還在。
- 標準的修訂紀錄說，之前寫的 RSDC 要照擴大後的 No Forward Reference 再改；有哪些 RSDC 還沒改，現在沒有工具能列出。

其他關係：

- Task 24 @ InvestForge：InvFinSight 改由 imp-app 管理；在那裡發現這個缺口，第 2 章的 forward reference 也記在那裡。

## 2. 結論

- gen-skill run 261114.1 建立了 `skill-groups/common/skills/check-rsdc/`，見「收集的資料」一章的「gen-skill 261114.1 建立 check-rsdc」。
- script 的部分不另寫一套：沿用 gen-rsdc-skill 的 `check_rsdc.py`，搬到 `skill-groups/common/scripts/`，讓三個 skill 共用。
- `check_rsdc.py` 已搬到 `skill-groups/common/scripts/`，依標題編號讀章節，並以 `[WARN]` 列出第 1 章的程式名稱，見「收集的資料」一章的「搬移並擴充 check_rsdc.py」。
- check-skill run 261115.1 的 4 項都已套用，run 261115.2 再查一次；之後 [[Task 125]] 加審核頁時又跑了 run 261115.5、261115.6、261115.11，最後六項全 ✅，見「5. 驗證」。
- check-rsdc run 261115.1 在 InvFinSight-RSDC.md 第 2 章找到 25 處 forward reference，達到本 task 的驗證條件；InvestForge 的 Task 24 隨後以 gen-rsdc-app 重寫這份 RSDC，見「5. 驗證」。
- 留下的問題：
  - check-skill 判準 1.12 的 checker 缺陷，見「6. 知識」的「不算知識」。
  - check-rsdc run 261115.5 的 item 7.1 沒有改 InvFinSight，留給 template 的 twin。

**表 1：check-rsdc 的七項 check**

| # | Check | 由誰判斷 |
| --- | --- | --- |
| 1 | Template shape | script |
| 2 | Forward references | 帶編號的由 script，不帶編號的由 agent |
| 3 | Requirements boundary | inline code、URL 路徑、檔名、旗標由 script 列為 `[WARN]`，其餘由 agent |
| 4 | Rule consequences | agent |
| 5 | Specification scope | agent |
| 6 | Goals and rules | goals table 由 script，規則是否守住 goal 由 agent |
| 7 | Twin parity | script |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 現有 check_rsdc.py 對 InvFinSight 的結果

- gen-rsdc-skill 的 `check_rsdc.py --rsdc` 已經檢查 template 形狀、帶編號的 forward reference 與 goals table，gen-rsdc-app 也拿它檢查 app 的 RSDC。
- 對 InvFinSight-RSDC.md 跑它，forward reference 得到 `[PASS]`，但這是假的：InvFinSight 的章標題是 `## 1 Requirements`，不是 template 的格式，script 認不出任何章節，把每行都當成在 0.0，只留下 40 則「引用不存在的節」的 `[WARN]`。
- InvFinSight 的 header quote 沒有指名 template，script 於是退回用 skill 系統的 template，報了一堆缺少的節。

#### gen-skill 261114.1 建立 check-rsdc

- 使用者的選擇：不寫 MD report 也不寫 step 檔，在對話中回報；Working Dir 用 temp；要繁體中文 twin。
- `check_rsdc.py` 搬到 `skill-groups/common/scripts/`，在 gen-skill 跑完後搬。
- app 與 skill 系統的 RSDC 都查；header quote 沒有指名 template 時問使用者，並記成 check 1 的 finding。
- agent 判斷四項：規則寫出違反後果、第 2 章不管外觀、不帶編號的 forward reference、goal 與規則對應。
- 修改流程照 check-skill：先報告，使用者點名後才改，twin 由 chinese skill 改，改完再跑一次 checker。
- SKILL.md 已經寫新路徑 `{skillGroups.common}\scripts\check_rsdc.py`；README.md 的 header quote 暫時連到舊路徑，搬移時再改並重新記錄。

#### 搬移並擴充 check_rsdc.py

- 使用者的選擇：搬移與擴充一次做；刪掉空的 `gen-rsdc-skill/scripts/`；Forge 由 CHANGES.md 通知，舊路徑不留轉接；task 檔裡的舊路徑是當時的紀錄，不改。
- 章節依標題的編號辨認，不看層級：開頭是 1 到 4（可有點）的第 1 或第 2 層標題是章，開頭是 N.M 的任何層標題是節，N.M.K 算在 N.M 裡；只用在 forward reference 與「引用不存在的節」兩項，template 形狀的檢查照舊。
- 第 1 章的 inline code、URL 路徑、檔名與命令列旗標，都印成一個 `[WARN]`，不讓既有的 RSDC 突然 FAIL。
- 只改描述現況的文件：gen-rsdc-skill 與 gen-rsdc-app 的 glossary 改成「the shared `check_rsdc.py`」，tw-keep-english.md 第 54 行只改措辭、不換版本；RSDC-Standard.md 第 408 行是 261016 版的修訂紀錄，不改。
- 依賴舊路徑的還有 asd-ste 與 compile-skill 的 README 各一行，一起改；check-rsdc 的 README 重新記錄 `check_rsdc.py` 與 `tw-keep-english.md`。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - ~~照 SKILL template 在 `skill-groups/common/skills/check-rsdc/` 寫 skill，含 README.md 與 SKILL-tw.md。
  ~~ 已由 gen-skill 261114.1 完成。
- ✅ Step 2 - ~~把 `check_rsdc.py` 搬到 `skill-groups/common/scripts/`，改各處路徑，在 CHANGES.md 加一筆。
  ~~ 已完成。
- ✅ Step 3 - ~~擴充 `check_rsdc.py`：認得不合 template 格式的章節標題；列出第 1 章的程式名稱。
  ~~ 已完成。
- ✅ Step 4 - ~~用 `/check-skill check-rsdc` 檢查新 skill。
  ~~ 已完成，run 261115.11 六項全 ✅。
- ✅ Step 5 - ~~用 InvestForge 的 InvFinSight-RSDC.md 驗證：應找到第 2 章那約 20 處 forward reference。
  ~~ 已完成，check-rsdc run 261115.1 找到 25 處。

## 5. 驗證

- 搬移後的 `check_rsdc.py --rsdc` 對 InvFinSight-RSDC.md 找到 25 處 forward reference，都在第 2 章；第 1 章列出 7 行 inline code。
- 拿新舊兩版對 14 份 RSDC 跑 `--rsdc`，比對輸出：

**表 2：新舊 check_rsdc.py 的回歸比對**

| RSDC | 結果 |
| --- | --- |
| template 格式的 10 份（SkillsGestalt 4 份、其他 workspace 6 份） | 除了新的第 1 章 `[WARN]`，輸出相同 |
| InvFinSight-RSDC.md、InvestForge 的 Home-RSDC.md | 以前 forward reference 是假的 `[PASS]`，現在列出真正的 forward reference 而 FAIL |
| 其他 2 份不合 template 格式的 | 輸出相同 |

**表 3：check-skill 與 InvFinSight 的檢查結果**

| 檢查 | 結果 |
| --- | --- |
| check-rsdc run 261115.1 對 InvFinSight-RSDC.md | 第 2 章 25 處 forward reference；使用者選了 1.1、1.2(a)、7.1，交給 gen-rsdc-app 重寫 |
| gen-rsdc-app 重寫後（InvestForge `16768d0`）的 `check_rsdc.py` | 英文 28 項全過，沒有 forward reference；加上 twin 13 項通過，另有 1 個 `[WARN]`：twin 把 account 譯成中文，account 不在 keep-English list，不用改 |
| check-skill run 261115.11 對 check-rsdc | 六項 check 全 ✅ |

- check-skill run 261115.5、261115.6、261115.11 由 [[Task 125]] 執行；check-rsdc run 261115.2 到 261115.5 由 InvestForge 的 Task 24 執行，選定的 item 都寫進了 InvFinSight-RSDC.md（最後是 InvestForge `e0af512`），細節記在那兩個 task。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- check-skill 判準 1.12 的掃描只認粗體句裡有 script 這個字，沒有認出 check-rsdc 的「run the RSDC Checker」；要由另一個 task 修 check-skill。
- 章標題不合 template 格式的 RSDC，例如 InvFinSight 的 `## 1 Requirements`，會讓搬移前的 `check_rsdc.py` 把 forward reference 判成假的 `[PASS]`。

## 7. 日誌

### 2026-11-14

#### 當天摘要

- 提出
  - 建立：使用者問有沒有 skill 檢查 RSDC，盤點後沒有，要求開 task。
- 建立 check-rsdc
  - gen-skill run 261114.1 建立 check-rsdc 的 SKILL.md、README.md 與兩份 twin（chinese run 261114.8、261114.9），gen_config.py 把它加進 AGENTS.md 的 skill 表。
- 改 README 的說明
  - check-rsdc 的 README.md 在「How to read the diagram」最前面說明 Answers：它和 prompt 的差別，以及三種 Answers（Step 1 的 template、報告後指名的 item、Step 5 追問的 option）；README-tw.md 由 chinese run 261114.10 更新。
  - 同一份 README 把 prompt 與 Answers 拆成兩項分別說明；README-tw.md 由 chinese run 261114.11 更新。
  - 同一份 README 的圖例在 standard、兩份 RSDC template、keep-English list、checker output 與 checked RSDC 後面補上它們的檔名，因為這些 term 只在 SKILL.md 定義；README-tw.md 由 chinese run 261114.12 更新。
- README 改寫成 STE
  - asd-ste run 261114.1 審閱 README 的 STE draft 時，使用者決定 Step 5 改名為 Apply the Selected Items：check-rsdc 的 SKILL.md、README.md 與兩份 twin 把「使用者指名 item」都改成「選定」，因為 STE 字典不核准動詞 name；twin 由 chinese run 261114.14、261114.15 更新。
  - asd-ste run 261114.1 把 check-rsdc 的 README.md 改寫成 STE，使用者審閱 15 項全部通過後取代原檔；README-tw.md 換成 draft 的 twin。
    forward reference 依審閱保留為技術用字，Step 5 的 Purpose 維持「a change that no person approved」。
- 搬移 check_rsdc.py
  - `check_rsdc.py` 搬到 `skill-groups/common/scripts/`，依標題編號讀章節，並以 `[WARN]` 列出第 1 章的程式名稱；改 gen-rsdc-skill、gen-rsdc-app、check-rsdc、asd-ste、compile-skill 與 tw-keep-english.md 中的說法，CHANGES.md 加一筆。

#### 當天成果

- 狀態：進行中——check-rsdc 已寫好，check_rsdc.py 已搬到 common/scripts 並擴充；還沒以 check-skill 檢查，也還沒以 check-rsdc 跑 InvFinSight。

### 2026-11-15

#### 當天摘要

- SKILL.md 改寫成 STE
  - asd-ste run 261114.2 審閱 check-rsdc 的 SKILL.md 的 STE draft 時，使用者把 own 的動詞與 responsibility 加進 ste-custom.md 的 Words 表，讓 draft 能寫回「the responsibilities of the four chapters」與「It owns the rules」；ste-custom-tw.md 由 chinese run 261115.1 更新。
    今天改完後要跑一次 `draft.py recheck`。
  - 使用者決定不核准 reader：asd-ste run 261114.2 的 draft 用它同時指執行 skill 的 agent 與讀報告的使用者。
    ste-custom.md 拿掉 reader 那一列，新增「Words Not Approved」一節寫明改用哪些詞；其他 7 個 STE 檔共 37 處另開 [[Task 123]] 改寫。
  - asd-ste run 261114.2 把 check-rsdc 的 SKILL.md 改寫成 STE，使用者審閱 18 項全部通過後取代原檔；SKILL-tw.md 換成 draft 的 twin。
    審閱中依使用者決定：用 own 的動詞與 responsibility 寫回 standard 的定義，RSDC template 的可選節寫成「the sections that are not necessary in the RSDC of a system」，主詞 reader 改成 the agent 或 the user。
- check-skill 檢查
  - check-skill run 261115.1 檢查 check-rsdc，6 項 check 共 2 項 issue、2 項 recommendation，使用者選了全部 4 項：description 從 1349 字元縮成 907 字元（上限 1024）；CONFIGURATION 的 checked RSDC 改給具體的值；Step 2 不再重列 RSDC template 的形狀；README 的 Dataflow 補上 Step 3、Step 4 讀的 template 與執行設定。
    另有一個 checker 缺陷：判準 1.12 的掃描只認粗體句裡有 script 這個字，沒認出「run the RSDC Checker」。
    要再跑一次 check-skill 確認。
  - check-skill run 261115.2 在 run 261115.1 的 4 項套用後再查一次 check-rsdc；之後的 run 261115.5、261115.6、261115.11 由 [[Task 125]] 執行，最後六項全 ✅。
- check-rsdc 檢查 InvFinSight
  - check-rsdc run 261115.1 檢查 InvFinSight-RSDC.md，第 2 章找到 25 處 forward reference；使用者選了 1.1、1.2(a)、7.1，交給另一個 session 以 gen-rsdc-app 重寫，InvestForge `16768d0` 之後 checker 沒有 forward reference。
    之後的 check-rsdc run 261115.2 到 261115.5 屬於 InvestForge 的 Task 24。
- 結案
  - 完成：補上「5. 驗證」的表 3，劃掉「4. 要做的」最後兩項，Status 改成完成。

#### 當天成果

- 狀態：完成——check-rsdc 已建立並通過 check-skill（run 261115.11 六項全 ✅），在 InvFinSight 第 2 章找到 25 處 forward reference。

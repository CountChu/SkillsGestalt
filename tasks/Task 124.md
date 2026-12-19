# Task 124 - 修正 check-skill run 261115.3 找到的 3 個 checker 缺陷

**Status**：
- 完成——3 個 checker 缺陷修好了；重新檢查的 21 個 item 有 19 個照 Step 6 修好，2 個交給 [[Task 115]]；表 4 第 2 項另開 [[Task 128]]，使用者決定不再重新檢查就結案。

**Goal**：
- 修好 check-skill run 261115.3 找到、記在第 3 章表 1 的 3 個 checker 缺陷。
  - check-skill README 列的檢查都通過：`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷；它找到的 item 照 Step 6 處理。

**Raised**：
- 2026-11-15，[[Task 122]] 重新檢查時找到；使用者決定另開 task，讓 Task 122 修完它的 item 就能結案。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 122]] - 修正 check-skill run 261114.2 找到的 2 個 checker 缺陷 | 在它的重新檢查（run 261115.3）找到這些缺陷，記在它的表 4；它照 Step 6 修的 check-skill 與 gen-skill 在 Skills Dashboard 上會標著 needs check，留給本 task 第 4 章第 3 項的檢查清掉。 |
| [[Task 115]] - 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | 修沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題；表 1 第 1 項的 gen-skill 少跑 `gen_config.py` 由它修，重新檢查交給它的 gen-skill 1.1 與 5.1 記在它的表 4。 |
| [[Task 128]] - 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷 | 表 4 第 2 項記在那裡；它修好之後的檢查，清掉本 task 留下的 needs check。 |
| [[Task 127]] - 給 check-skill 一個審核頁，在頁面上選要套用的 item | 給 check-skill 加審核頁；它等本 task 結案之後才改 check-skill。 |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 定期以 check-skill 檢查每個 skill 的 chore；這些缺陷修好之後，那個 chore 的結果更可靠。 |

## 1. 背景

[[Task 122]] 修好 check-skill 的 2 個 checker 缺陷之後，以 check-skill run 261115.3 再檢查 check-skill、compile-skill 與 gen-skill，6 個 check 全做。
那次報告另外列出 4 個 checker 缺陷：第 1 個是 Task 122 給準則 1.8 加的那行說窄了，在 Task 122 補上了；其餘 3 個記在本 task。
checker 缺陷是 check-skill 自己的問題：它讓 check 漏判或誤判，但不計入任何 skill 的 finding。
check-skill 不寫 MD report，那次的報告只在對話裡，所以每一項的重點都寫在第 3 章的表裡；行號是 commit `c486a16` 的。

## 2. 結論

- 表 1 的 3 個 checker 缺陷修好了，修法見表 2；commit 是 `69e6788`，只在本機的 `m1`。
- 重新檢查（run 261115.4）：check-skill ⚠️ 0·9、compile-skill ❌ 1·6、gen-skill ❌ 2·3，check-skill 與 gen-skill 的 needs check 清掉了；3 條改過的準則都判出了表 1 的例子，item 見表 3，新的 checker 缺陷見表 4。
- 表 4 第 1 項是本 task 給準則 4.4 加的那行說窄了，在本 task 補上 reference。
- 表 4 第 2 項另開 [[Task 128]]（`5d552aa`）。
- 表 3 的 19 個 item 照 Step 6 修好了：check-skill 9 個、compile-skill 7 個、gen-skill 3 個；commit 與這段紀錄是同一個，也只在本機的 `m1`。
- gen-skill 的 1.1 與 5.1 會改 gen-skill 的做法，交給 [[Task 115]]，記在它的表 4；gen-skill 4.2 刪掉的那一行，就是 Task 115 表 2 的第 6 項。
- 使用者決定不再重新檢查就結案：Skills Dashboard 上 check-skill、compile-skill 與 gen-skill 標著 needs check，留給 [[Task 128]] 修好 checker 之後的那次檢查。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 1：run 261115.3 找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | 準則 5.6 | 只判工具名稱，不判只對某個 agent 成立、因而漏掉一個動作的假設；check 5 說 step 要能在每個 agent 上執行 | gen-skill SKILL.md:147 說不必登記，理由是 VS Code 的 `chat.agentSkillsLocations`；AGENTS.md 卻要求新增 skill 後跑 `gen_config.py`，agent 只在那張 skill 表裡找 skill |
| 2 | 準則 4.4 | 只判一個方向：判 step 重述 term 的定義，不判 glossary 的定義重述 MUST FOLLOW 的規則 | compile-skill SKILL.md:37 的 **compile SOP** 重述 :87、:88 與 :91，兩份已經不一樣：:91 把 "the programs" 算進 step 加的東西 |
| 3 | 準則 6.3 | 沒說「檢查檔案在不在、不在就停止」算不算一次讀取 | compile-skill SKILL.md:180 到 181 在 skill.py 不在時停止 `run step 3` 與 `run step 4`，圖上沒有從 Compiled Script 到 Step 0 的箭頭；check-skill README.md:56 則為 Step 1 的檢查畫了 |

- 第 1 項也是 gen-skill 自己的問題：照它寫出的新 skill 不會出現在 AGENTS.md 的 skill 表裡，agent 找不到；gen-skill 的寫法由 [[Task 115]] 修（它的表 2 第 5 項），本 task 只修準則 5.6。
- 第 3 項那次判為不是缺口，因為 README-tmp.md 也沒有畫這種箭頭；要先決定哪一種畫法對。

#### 修法

- 使用者確認了修法與措辭，8 個問題都照建議：
  - 6.3 的存在檢查算讀取，但 skill 自己的檔案不算，因為 gen-skill 與 check-skill 本來就這樣畫。
  - 5.6 擴充並改名，check 5 為此讀工作區的 `AGENTS.md`。
  - 4.4 加上反方向，嚴重度照通則判。
  - CHANGES.md 加一筆，重新檢查交給 subagent，Step 6 的 item 由使用者選，分兩個 commit。

**表 2：修法**

| 缺陷 | 改在哪裡 | 修法 |
| --- | --- | --- |
| 表 1 第 1 項 | 準則 5.6 與 check 5 的開頭；SKILL.md 的 `# CONFIGURATION`、MUST FOLLOW 與 check 5 的輸入；README 的 Dataflow、圖說與 Files Each Step Uses | 5.6 改名為 Agent-specific tools and assumptions；因為某個 agent 或編輯器會自己做、step 就省略的動作也是 issue，例子是 VS Code 的 `chat.agentSkillsLocations` 與 `AGENTS.md` 要求的 `gen_config.py`；check 5 為此讀工作區的 `AGENTS.md`，`# CONFIGURATION` 叫它 **Workspace instructions**，Dataflow 多一個平行四邊形與一條到 Step 3 的黑色箭頭 |
| 表 1 第 2 項 | 準則 4.4、SKILL.md 裡 check 4 的輸入 | glossary 的條目重述 `# MUST FOLLOW` 或某個 step 的規則，也是那條規則的第二份；條目只說那個東西是什麼 |
| 表 1 第 3 項 | 準則 6.3 | 檢查某個檔案在不在，沒有它 step 就停止、詢問或略過工作，就是對那個檔案的一次讀取，畫黑色箭頭；Step 0 檢查 skill 執行所需的 script、reference、規則與 template 在不在則不算，README-tmp.md 也沒畫 |

- check 5 讀 `AGENTS.md` 之後，SKILL.md 的 `# CONFIGURATION` 與 MUST FOLLOW 列出的檔案也補上它；這兩處不在使用者看過的預覽裡，使用者同意保留。
- 三項都是準則與輸入的改動，掃描器不改。
- 三份 twin 經 chinese run 261115.13 到 261115.15 更新，parity 與 verify 都是 0 failure。
- CHANGES.md 在 2026-11-15 加了一筆：4.4、5.6 與 6.3 可能多出 finding。
- 檢查：
  - 掃描 asd-ste、gen-skill 與 check-skill：README 沒有缺少的 heading 或 step。
  - check-skill 與 gen-skill 的 header quote 都是 UNCHANGED。
    asd-ste 的 README 記錄的 `depends_on.py` 從 2026-11-13 這支 script 改過之後就是 CHANGED，不是這次改動造成的。
  - 三組 twin 的 `check_parity.py` 沒有 `[FAIL]`，check-skill README 的 `depends_on.py check` 是 UNCHANGED，md-style 也沒有改動。

#### 重新檢查

- 以 `/check-skill check-skill, compile-skill, gen-skill` 6 個 check 全做（run 261115.4，subagent 跑 Steps 0 到 5）。
  check-skill ⚠️ 0·9、compile-skill ❌ 1·6、gen-skill ❌ 2·3；check-skill 與 gen-skill 的 needs check 清掉了，compile-skill 本來就沒有。
- 表 1 的 3 個缺陷都判得出來了：準則 5.6 判出 gen-skill 5.1，準則 4.4 判出 compile-skill 4.1，準則 6.3 判出 compile-skill 6.1。
- 4.4 新加的反方向判出 17 個 recommendation：check-skill 8 個、compile-skill 6 個、gen-skill 3 個。

**表 3：run 261115.4 的 item**

| Skill | Item | 種類 | 問題 | 報告的修法 |
| --- | --- | --- | --- | --- |
| check-skill | 3.1 | recommendation | description 只說指令與 script 在三個平台上能跑，沒說 step 在每個 agent 上都能跑（準則 3.5） | 改成 "whether its commands, scripts and steps run on Windows, macOS, Linux and any agent"，並把 "or the original lines and lettered options" 縮成 "or lettered options"，1021 變 1016 個字元 |
| check-skill | 4.1 | recommendation | :28 的 **checked skill** 重述 MUST FOLLOW :95 到 :97 的只檢查規則 | 刪掉 :28 |
| check-skill | 4.2 | recommendation | :30 的 **skill directory** 重述 Step 2 與 MUST FOLLOW 說的讀每一份文字檔 | 刪掉 :30 |
| check-skill | 4.3 | recommendation | :39 到 :40 的 **region** 與 Step 2 的 :253 對 `SKILL.md` 外的 fact 帶什麼，說法已經不一樣 | :39 到 :40 換成一行，只說這種 fact 沒有 region |
| check-skill | 4.4 | recommendation | :48 的 **item** 重述 Step 4 的編號規則 | 刪掉 :48 |
| check-skill | 4.5 | recommendation | :54 的 **checker defect** 重述 Step 3 與 Step 4 | 刪掉 :54 |
| check-skill | 4.6 | recommendation | :56 的 **Skills Dashboard** 重述 MUST FOLLOW 的合併規則 | 改成 "It is a current view, never a history." |
| check-skill | 4.7 | recommendation | :58 的 **needs check** 重述 Step 5 的清除規則 | 刪掉 :58 |
| check-skill | 4.8 | recommendation | :25 到 :26 的 **`{yymmdd-hh}`** 重述 Step 0 只讀一次時間，與 Step 5 記下的日期 | :25 拿掉 "read once in Step 0"，刪掉 :26 |
| compile-skill | 4.1 | recommendation | :37 的 **compile SOP** 重述 MUST FOLLOW 的 :87、:88 與 :91，兩份已經不一樣 | 刪掉 :37 |
| compile-skill | 4.2 | recommendation | :22 的 **`run step N`** 重述 MUST FOLLOW 的 :81 | 刪掉 :22 |
| compile-skill | 4.3 | recommendation | :42 的 **Compiled Script** 重述輸出的規則，還漏了 run record | 刪掉 :42 |
| compile-skill | 4.4 | recommendation | :48 的 **Step Action type** 後半句重述 :91 | 改成 "Its table owns what each one means." |
| compile-skill | 4.5 | recommendation | :52 的 **Agentic Panel** 後半句重述 :98 | 改成 "The **compile SOP** does not name it." |
| compile-skill | 4.6 | recommendation | :57 的 **core work** 重述 Step 2 的 :216 | 刪掉 :57 |
| compile-skill | 6.1 | issue | Step 0 在 `skill.py` 不在時停止 `run step 3` 與 `run step 4`，圖上卻沒有 Compiled Script 到 Step 0 的箭頭（準則 6.3） | 加 `CS --> S0`，黑色，是第 34 條，linkStyle 不變；圖說加一句，Files Each Step Uses 的 Step 0 加一行 |
| gen-skill | 1.1 | issue，要選 | 殘留掃描只看形狀，會刪掉新 skill 的 step 刻意顯示的 token（準則 1.8） | (a) 讓刻意顯示的 token 留下，並逐一列出；(b) 只掃 template 自己的 token；(c) MUST FOLLOW 寫明不寫這種 skill；報告建議 (a) |
| gen-skill | 4.1 | recommendation | :30 的 **placeholder** 重述 :227 與 :275 的殘留規則，兩份已經不一樣：定義有結尾的大括號，掃描沒有 | :30 拿掉 "A run is not finished while one survives, inside backticks or not; "，把 "inside backticks or not" 移到 :227 與 :275 |
| gen-skill | 4.2 | recommendation | :33 的 **new skill directory** 重述輸出的規則，還漏了 run record | 刪掉 :33 |
| gen-skill | 4.3 | recommendation | :18 的 **Run record** 說的 "every skill writes one" 重述 :165 與 :214 | 拿掉 "; every skill writes one" |
| gen-skill | 5.1 | issue，要選 | :147 到 :148 以 VS Code 為由不登記，漏跑 `AGENTS.md` 要求的 `gen_config.py`；:148 還要把新的 group 加進 `config.yaml`，違反 `AGENTS.md:18`（準則 5.6） | (a) 新增 Step 7 跑 `gen_config.py`；(b) 放在 Step 6 的最後；報告建議 (a) |

**表 4：重新檢查找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | 準則 4.4（本 task 加的那行） | 只判 MUST FOLLOW 與 step 的規則，不判 glossary 條目抄 reference 的內容 | compile-skill SKILL.md:55 抄 SKILL-Compile.md:192 的例子，而 :91 不准抄 compile SOP；check-skill SKILL.md:42 與 :45 抄準則的 :18 到 :20 |
| 2 | check 2 | 說 `config.yaml` 是唯一的來源，卻沒有準則判叫 agent 去改它的 step | gen-skill SKILL.md:148 要把新的 group 加進 `config.yaml` 的 `skillGroups`，`AGENTS.md:18` 卻說只能改 `config.shared.yaml` 或 `config.local.yaml` |

#### 使用者的決定與 4.4 的補充

- 使用者決定，8 個問題都照建議：
  - Step 6 修 check-skill 的 9 項、compile-skill 的 7 項，與 gen-skill 的 4.1 到 4.3。
  - gen-skill 1.1 與 5.1 會改 gen-skill 的做法，交給 [[Task 115]]，和它表 2 第 5 項、表 3 第 9 項一起設計，只跑一次沙盒測試；:148 改 `config.yaml` 的問題也記進那裡。
  - 表 4 第 1 項是本 task 給 4.4 加的那行說窄了，在本 task 補；第 2 項另開新 task。
  - check-skill 的 picker（SKILL.md:219）描述 check 5 時沒有 5.6 的新內容，一併補上。
  - Step 6 之後不再重新檢查就結案。
- 準則 4.4 那行改成「`# MUST FOLLOW`、某個 step 或 step 遵循的 reference 的規則」，check 4 為此也讀 skill directory 裡 step 要 agent 遵循的 reference；SKILL.md 的 check 4 那一列、README 的 Files Each Step Uses 與 CHANGES.md 那一筆跟著改。
- picker 的 check 5 加上「也不因為某個 agent 會自己做就省略動作」。
- twin 在 chinese run 261115.13 到 261115.15 裡一起更新，parity 與 verify 都是 0 failure；scan、`depends_on.py check` 與 md-style 的結果和修法那一節相同。
- 4.4 的補充是在重新檢查之後改的，所以表 4 第 1 項的例子要到下一次檢查才會列成 finding。
- commit 本 task 的修正（`69e6788`），再以 [[Task 128]] 記下表 4 第 2 項（`5d552aa`）。

#### Step 6

- 照 check-skill 的 Step 6，依報告的修法改表 3 的 19 個 item：
  - check-skill 3.1 改 description，1021 變 1016 個字元；4.1 到 4.8 刪掉或縮短 glossary 裡重述規則的 8 處。
  - compile-skill 4.1 到 4.6 刪掉或縮短 glossary 裡重述規則的 6 處，**compile SOP** 的那一句也刪了；6.1 在 Dataflow 加 `CS --> S0`，是第 34 條黑色箭頭，圖說加一句，Files Each Step Uses 的 Step 0 加一行。
  - gen-skill 4.1 把 :30 的殘留規則移進 :227 與 :275 的掃描，4.2 刪掉 :33，4.3 拿掉 :18 的 "every skill writes one"。
- gen-skill 的 1.1 與 5.1 照使用者的決定交給 [[Task 115]]，連同 :148 改 `config.yaml` 的問題，記在它的表 4。
- twin 經 chinese run 261115.16 到 261115.19 更新，parity 與 verify 都是 0 failure。
- 檢查：
  - 掃描 asd-ste、gen-skill、check-skill 與 compile-skill：README 沒有缺少的 heading 或 step。
  - 三份 README 的 `depends_on.py check` 都是 UNCHANGED，md-style 也沒有改動。
  - compile-skill 新畫的箭頭，掃描器記成執行前就有的 record 被讀取，沒有成為讀後面才寫的資料。
  - gen-skill 的 3 項只改文字，不改它寫出的 skill，所以不必再跑沙盒測試。
- check-skill、compile-skill 與 gen-skill 在 Skills Dashboard 上標了 needs check；run 261115.4 的 run record 加了 Step 6。
- 順帶看到：asd-ste 的 description 有 1039 個字元，超過 1024 的上限；它的 README 記錄的 `depends_on.py` 也是 CHANGED。
  兩處都不是本 task 改的，本 task 沒有動。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

—

## 5. 驗證

- check-skill README 列的檢查都通過：掃描 asd-ste、gen-skill、check-skill，`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷。
- 結果：準則與輸入的改動不動掃描器；README 的檢查都通過；run 261115.4 判出表 1 的 3 種問題，見第 3 章。
- Step 6 之後沒有再跑 `/check-skill`：使用者決定留給 [[Task 128]]。

## 6. 知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 提出：[[Task 122]] 重新檢查（run 261115.3）時找到，使用者決定另開 task。
  - gen-skill 少跑 `gen_config.py` 改由 [[Task 115]] 修，本 task 只修準則 5.6；其他內容不變。
- 修三個缺陷
  - 開始：使用者確認了 3 個缺陷的修法與措辭；改好準則 4.4、5.6 與 6.3，以及 SKILL.md、README、三份 twin 與 CHANGES.md；開始重新檢查，還沒 commit；見第 3 章。
- 重新檢查
  - 重新檢查（run 261115.4）：表 1 的 3 個缺陷都判得出來了；item 記在表 3，新的 checker 缺陷記在表 4；使用者決定 Step 6 要修的 item，表 4 第 1 項在本 task 補 4.4，第 2 項另開新 task；也補上 picker 的 check 5；commit 準則、SKILL.md、README、三份 twin 與 CHANGES.md；見第 3 章。
- 結案
  - 結案：照 Step 6 修好表 3 的 19 個 item，gen-skill 的 1.1 與 5.1 交給 [[Task 115]]；表 4 第 2 項另開 [[Task 128]]；Skills Dashboard 上三個 skill 標著 needs check；見第 3 章。

#### 當天成果

- 狀態：完成——3 個 checker 缺陷修好了；重新檢查的 21 個 item 有 19 個照 Step 6 修好，2 個交給 [[Task 115]]；表 4 第 2 項另開 [[Task 128]]，使用者決定不再重新檢查就結案。

### 2026-12-13

#### 當天摘要

- 改 Related 的標題
  - [[Task 54]] 的標題把 Chore 3 改成 chore recheck-skills，Related 表跟著改；意思沒有改。

#### 當天成果

- 狀態：完成——3 個 checker 缺陷修好了；重新檢查的 21 個 item 有 19 個照 Step 6 修好，2 個交給 [[Task 115]]；表 4 第 2 項另開 [[Task 128]]，使用者決定不再重新檢查就結案。

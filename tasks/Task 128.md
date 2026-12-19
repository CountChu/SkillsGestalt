# Task 128 - 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷

**Status**：
- 完成——7 個 checker 缺陷都修好了，重新檢查（run 261118.1）沒再看到它們；Step 6 改了 compile-skill 與 gen-skill，新找到的 2 個 checker 缺陷交給 [[Task 138]]。

**Goal**：
- 修好 check-skill 的 7 個 checker 缺陷：run 261115.4 找到的（表 1）與 [[Task 115]] 的沙盒測試找到的（表 2）。
  - 準則的措辭改動先請使用者確認；README 照 When the Skill Is Changed 一起改，twin 照 chinese 更新。
- 以 `/check-skill check-skill, compile-skill, gen-skill` 6 個 check 全做重新檢查：報告不再列出這些缺陷，也清掉 Skills Dashboard 上的 needs check。

**Raised**：
- 2026-11-15，[[Task 124]] 重新檢查時找到；使用者決定另開 task，讓 Task 124 修完它的 item 就能結案。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 124]] - 修正 check-skill run 261115.3 找到的 3 個 checker 缺陷 | 在它的重新檢查（run 261115.4）找到這個缺陷，記在它的表 4；它照 Step 6 修的 check-skill、compile-skill 與 gen-skill，在 Skills Dashboard 上會標著 needs check，留給本 task 第 4 章第 3 項的檢查清掉。 |
| [[Task 115]] - 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | 修 gen-skill；gen-skill SKILL.md:148 叫 agent 改 `config.yaml` 的這一處由它修；表 2 來自它的兩次沙盒測試，第 2 項的 template 那一半也由它修；它要的 `/check-skill gen-skill` 留給本 task 第 4 章第 3 項。 |
| [[Task 135]] - 修正第二次沙盒測試看到的 gen-skill 與 template 問題 | 它的第 4 項和準則 6.2 有關，要和本 task 一起看。 |
| [[Task 138]] - 修正 check-skill run 261118.1 找到的 2 個 checker 缺陷 | 接手重新檢查新找到的 2 個 checker 缺陷。 |
| [[Task 127]] - 給 check-skill 一個審核頁，在頁面上選要套用的 item | 給 check-skill 加審核頁，也會改 check-skill 的 SKILL.md 與 README；兩個 task 不要同時改這些檔案。 |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 定期以 check-skill 檢查每個 skill 的 chore；這個缺陷修好之後，那個 chore 的結果更可靠。 |

## 1. 背景

[[Task 124]] 修好 check-skill 的 3 個 checker 缺陷之後，以 check-skill run 261115.4 再檢查 check-skill、compile-skill 與 gen-skill，6 個 check 全做。
那次報告另外列出 2 個 checker 缺陷：第 1 個是 Task 124 給準則 4.4 加的那行說窄了，在 Task 124 補上了；另一個記在本 task。
checker 缺陷是 check-skill 自己的問題：它讓 check 漏判或誤判，但不計入任何 skill 的 finding。
check-skill 不寫 MD report，那次的報告只在對話裡，所以重點都寫在第 3 章的表裡；行號是 commit `69e6788` 的。
[[Task 115]] 2026-11-15 的兩次沙盒測試又看到 5 個 checker 缺陷，也併進本 task，記在第 3 章的表 2。

## 2. 結論

- 表 1 與表 2 的 7 個 checker 缺陷都修好了，修法見表 4，commit 成 `3e0fcbb`，只在本機。
- 重新檢查（run 261118.1）對 check-skill、compile-skill 與 gen-skill 6 個 check 全做：7 個缺陷都沒再出現；check-skill 全部 ✅，gen-skill 0 個 issue、4 個 recommendation，compile-skill 4 個 issue、4 個 recommendation，見表 5。
- Step 6 照使用者的決定修了 11 個 item；gen-skill 的 6.1 不必改，那條箭頭本來就是黑色。
- 重新檢查新找到 3 個 checker 缺陷：第 1 個是本 task 漏改的 README，已修好；另 2 個交給 [[Task 138]]。
- Skills Dashboard 上三個 skill 的 needs check 都清掉了。
- 留下的問題：asd-ste、c4 與 check-rsdc 的 README 記錄的 chinese/SKILL.md 是 CHANGED，原因是 [[Task 70]] 改了 chinese，不在本 task 的範圍。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 1：run 261115.4 找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | check 2，checking-criteria.md:111 到 :112 | check 2 說 `config.yaml` 是 `wikiDir` 與 `skillGroups` 唯一的來源，卻沒有準則判叫 agent 去改 `config.yaml` 的 step | gen-skill SKILL.md:148 要把新的 group 加進 `config.yaml` 的 `skillGroups`；`AGENTS.md:18` 卻說不要改 `config.yaml`，要改 `config.shared.yaml` 或 `config.local.yaml` |

- `gen_config.py` 從 `config.shared.yaml` 與 `config.local.yaml` 產生 `config.yaml`，所以直接改 `config.yaml`，下次產生時就被蓋掉。
- 那次只因為它和 gen-skill 5.1 在同一行才報出來；gen-skill 這一行本身的寫法由 [[Task 115]] 修。

#### Task 115 的沙盒測試

- [[Task 115]] 以改過的 gen-skill 在沙盒寫出拋棄式 skill `count-md-words`，再以 check-skill（沙盒的 run 261115.1）6 個 check 全做；報告列出 4 個 checker 缺陷，見表 2。
- 使用者決定：併進本 task。

**表 2：Task 115 與 Task 135 的沙盒測試看到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | check 1 的 1.16，`scan_skill.py` 的 `MD_LINK` | 只比對 `.github` 或 `skill-groups` 開頭的連結目標，所以完全不檢查 `{skillGroups.…}` 形式的連結，打錯也會通過 | SKILL-tmp.md 現在的 `[run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)` 不在任何 fact 裡；check-skill 自己的 SKILL.md 也還寫 `skill-groups/common/...` 的連結 |
| 2 | check 1 對照的 README-tmp.md 與準則 6.3 | README-tmp.md 的範例 Dataflow 沒畫 Step 0 傳給後面 step 的值，照它畫的 skill 都會得到 6.2 這類 finding | template 這一半由 [[Task 115]] 的表 7 第 d 項修；修完之後，看準則 6.3 還要不要補一句 |
| 3 | check 1 的 1.16 與準則 6.5 | 沒有準則會報出 script stub：1.16 看到檔案在就通過，6.5 只能記 `unknown` | 剛由 gen-skill 寫出、還不能執行的 skill，check 1 與 check 5 都是 ✅ |
| 4 | check 4 的掃描與準則 4.3 | 把 MD report 的段落名稱列成 term 的變體；4.3 只對標題的 title case 不算 | `count-md-words` 的段落名稱 **Long Sections** 被列成 **long section** 的 `variants` |
| 5 | check 2 的準則 2.6，checking-criteria.md:132 | 要求與專案無關的 skill 放 `common`，沒有 Forge 的例外；gen-skill 現在在 common 位於 workspace 外時，改為提議 workspace 自己的 group | 第二次沙盒測試照 gen-skill 把 `count-md-words` 放在 `sandbox`，2.6 就報一個 recommendation |
| 6 | check 4 的掃描，`scan_skill.py` 找名稱的那一段 | 把句首的 In 與 Prompt 連成名稱 In Prompt，列成 term 的變體 | [[Task 135]] 第三次沙盒測試的 `count-md-words` 寫「In Prompt 1 and Prompt 2, …」 |

- 第 1、3、4 項在第二次沙盒測試（沙盒的 run 261115.1）也還在；第 2 項的 template 那一半已由 [[Task 115]] 修好，該次檢查不再報它；第 5 項是該次新看到的，使用者決定也併進本 task。

#### 使用者的決定

- 開始修改之前，分兩輪問了使用者 6 個問題，每一題都選建議的做法，見表 3。
- 表 2 第 6 項是之後併進來的，修法沒有另外問：找名稱時，不把句首的介系詞與連接詞算進名稱。

**表 3：使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 表 1 第 1 項 | 新增準則 2.9，由 agent 閱讀判斷 |
| 2 | 表 2 第 1 項 | 掃描器以 `config.yaml` 的值解析 `{skillGroups.…}` 連結；準則 1.16 與 check 2 開頭那一句跟著改；check-skill 自己寫死的連結改成 `{skillGroups.common}/...` |
| 3 | 表 2 第 3 項 | 掃描器列出 stub，準則 1.16 判成 issue |
| 4 | 表 2 第 2、4、5 項 | 4.3 加一句；2.6 加上 Forge 的例外；第 2 項已由 [[Task 135]] 改 template 解決，準則不動 |
| 5 | 重新檢查 | 一次 run 檢查 check-skill、compile-skill 與 gen-skill，6 個 check 全做；由 subagent 跑 Step 0 到 5，使用者再選 Step 6 要修的項目 |
| 6 | commit | 分兩次：先 commit checker 的修改，再 commit 重新檢查、Step 6 與結案 |

#### 修改

- 照表 3 改了 checking-criteria.md、`scan_skill.py`、check-skill 的 SKILL.md 與 README.md，以及三份中文版；每個缺陷的修法見表 4。
- [[Task 70]] 已經把 check-skill MUST FOLLOW 的 run-data-rules.md 連結改成 `{skillGroups.common}`，所以寫死的連結只剩 2 個。
- 在 scratchpad 建一個測試 workspace，common 指向真的 `skill-groups/common`，放一個測試 skill：一個找不到檔的 `{skillGroups.common}` 連結、一支 stub，與一句「In Prompt 1 and Prompt 2」。
  新的掃描器找到那個連結、列出那支 stub，facts 裡也不再有 In Prompt；舊的掃描器三項都沒抓到，In Prompt 出現 3 次。
- 第一版的 stub 規則只比對「not written yet」，連 `scan_skill.py` 自己的註解也算進去；改成要在 `sys.exit` 或 `raise` 的訊息裡才算之後，就只抓到測試的 stub。
- README 的檢查都通過：`scan_skill.py` 掃 asd-ste、gen-skill 與 check-skill，都沒有缺少的標題、沒有漏列 Purpose 的 step、沒有斷掉的連結與 stub；中文版以 chinese 的 run 261118.7 到 261118.9 更新，`check_parity.py` 與 `--verify` 都通過；`depends_on.py check` 是 UNCHANGED；md-style 沒有要改的地方。
- CHANGES.md 在 2026-11-18 的最上面加了一筆。

**表 4：每個缺陷的修法**

| 缺陷 | 修法 | 改的地方 |
| --- | --- | --- |
| 表 1 第 1 項 | 新增準則 2.9 Generated configuration；check 2 的輸入多讀整份 SKILL.md 與 step 遵循的 reference；Step 1 對 check 2 的說明也提到它 | checking-criteria.md、SKILL.md |
| 表 2 第 1 項 | `MD_LINK` 也比對 `{skillGroups.…}` 開頭的連結，以 depends_on.py 的 `lookup` 解析；準則 1.16、check 2 開頭那一句、Step 2 的 leftovers 說明跟著改；check-skill 自己的兩個連結改成 `{skillGroups.common}/...` | `scan_skill.py`、checking-criteria.md、SKILL.md、README.md |
| 表 2 第 2 項 | 不用改：[[Task 135]] 已把 README-tmp.md 範例的箭頭改成藍色，準則 6.2 本來就寫清楚 | — |
| 表 2 第 3 項 | 新增 fact `scripts_that_are_stubs`；準則 1.16 把 step 執行的 stub 判成 issue | `scan_skill.py`、checking-criteria.md、SKILL.md |
| 表 2 第 4 項 | 準則 4.3 加一句：step 以粗體給報告段落的名稱，不算 term 的變體 | checking-criteria.md |
| 表 2 第 5 項 | 準則 2.6 加上 Forge 的例外 | checking-criteria.md |
| 表 2 第 6 項 | 找名稱時，句首的介系詞與連接詞不算進名稱，「Prompt 1」也像「Step 1」一樣不算 | `scan_skill.py` |

#### 重新檢查

- 由 subagent 以 check-skill run 261118.1 檢查 check-skill、compile-skill 與 gen-skill，6 個 check 全做，只做 Step 0 到 5。
- 7 個缺陷都沒再出現：2.9 對三個 skill 都沒有 finding；8 個 `{skillGroups.…}` 連結都解析得到；In Prompt 不再進 `undefined_names`；stub、報告段落名稱與 Forge 的 2.6，這次三個 skill 都沒有實例可驗證。
- check-skill 全部 ✅；Skills Dashboard 上三個 skill 的 needs check 都清掉了。
- compile-skill 的 4.1 到 4.6 同一個原因：準則 4.4 涵蓋 reference 之後第一次檢查 compile-skill，查出 step 與 glossary 重抄 compile SOP 的地方。
- 新找到 3 個 checker 缺陷：check-skill README 的 Files Each Step Uses 沒列 2.9 讀的檔；字面的 `skill-groups/...` 連結在 Forge 會斷，這裡卻不報；stub 偵測只認同一行。
- 使用者決定：12 個 item 都照建議修；第 1 個缺陷在本 task 修，另 2 個另開 [[Task 138]]；只重記這次檢查的兩個 README；改完不再重新檢查，結案。

**表 5：重新檢查的 item 與處理**

| Skill | Item | 準則 | 處理 |
| --- | --- | --- | --- |
| compile-skill | 1.1 | 1.13 | 重記 README 與中文版的 chinese/SKILL.md 那一行 |
| compile-skill | 1.2 | 1.4 | 選 (a)：MUST FOLLOW 寫明每次執行，`run step N` 也算，都先做 Step 0、取自己的 Run Number |
| compile-skill | 4.1 | 4.4 | 重新編譯的預設改成「推薦 compile SOP Step 1 給的預設」 |
| compile-skill | 4.2 | 4.4 | 改成「修正的是 **Compiled Script**。」 |
| compile-skill | 4.3 | 4.4 | stale 時停止，說明 Skill Source 已改，接下來照 SOP 的 *Terms and Rules* |
| compile-skill | 4.4 | 4.4 | side-effect-free input 的條目只留「compile SOP Step 4 為 Deterministic step 選的那種輸入」 |
| compile-skill | 4.5 | 4.4 | chore 的條目改成「取同一意義。」 |
| compile-skill | 4.6 | 4.4 | 選 (a)：skill 還在修改時說明後停止，README 的 Answers 那一句跟著改 |
| gen-skill | 1.1 | 1.13 | 重記 README 與中文版的 chinese/SKILL.md 那一行 |
| gen-skill | 4.1 | 4.4 | 刪掉 TW twins 條目重述的預設 |
| gen-skill | 4.2 | 4.6 | 選 (a)：Step 4 改名為 Create the stubs，兩份 SKILL 與兩份 README 一起改 |
| gen-skill | 6.1 | 6.2 | 不改：`INPUTS --> S7` 是第 44 條箭頭，linkStyle 的藍色清單本來就沒有 44 |

#### Step 6

- 照表 5 改了 compile-skill 與 gen-skill 的 SKILL.md、README.md 與中文版，也在 check-skill README 的 Step 3 寫出準則 2.9 讀的檔。
- chinese/SKILL.md 是 [[Task 70]] 的 `dc7328f` 改的，只換成 template 的共用句子，不影響這兩個 skill 依賴它的地方，所以讀過後重記。
- 中文版以 chinese 的 run 261118.11 到 261118.15 更新，`check_parity.py` 與 `--verify` 都通過；三份 README 的 `depends_on.py check` 都是 UNCHANGED；md-style 沒有要改的地方。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 先讀 check-skill 的 [README.md](../skill-groups/common/skills/check-skill/README.md)，照 When the Skill Is Changed 一起改；中文版照 [chinese](../skill-groups/common/skills/chinese/SKILL.md) skill 更新。
  2026-11-18 做完。
- ✅ Step 2 - 修表 1 的缺陷，例如在 check 2 加一條準則，判叫 agent 改 `config.yaml` 的 step 或 script；也修表 2 的缺陷，第 2 項等 [[Task 115]] 改好 README-tmp.md 再看。
  2026-11-18 做完，見表 4。
  準則的措辭改動會影響每個 Forge 的檢查結果，先列出要改的文字請使用者確認。
- ✅ Step 3 - 改完之後，以 `/check-skill check-skill, compile-skill, gen-skill` 6 個 check 全做，確認這些缺陷不再出現；這次檢查也清掉 [[Task 124]] 結案時留下的 needs check。
  2026-11-18 做完，見「重新檢查」與「Step 6」兩節。
  gen-skill 的這次檢查也涵蓋 [[Task 115]] 的修改：gen-skill 的 README 要求的 `/check-skill gen-skill`，使用者決定留到這裡做。

## 5. 驗證

- check-skill README 列的檢查都通過：掃描 asd-ste、gen-skill、check-skill，`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 與表 2 的缺陷。

## 6. 知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 提出：[[Task 124]] 重新檢查（run 261115.4）時找到，使用者決定另開 task。
- 併入 Task 115 的缺陷
  - 併入 [[Task 115]] 沙盒測試看到的 4 個 checker 缺陷，記在表 2；標題從「1 個」改成「5 個」checker 缺陷。
  - 併入 [[Task 115]] 第二次沙盒測試看到的準則 2.6 缺陷，記在表 2 第 5 項；標題改成「6 個」；第 4 章第 3 項的檢查也涵蓋 Task 115 對 gen-skill 的修改。

#### 當天成果

- 狀態：尚未開始——check-skill run 261115.4 找到的 1 個 checker 缺陷，與 [[Task 115]] 兩次沙盒測試看到的 5 個，都還沒改。

### 2026-11-16

#### 當天摘要

- 併入 Task 135 的缺陷
  - 併入 [[Task 135]] 第三次沙盒測試看到的 In Prompt 缺陷，記在表 2 第 6 項；標題改成「7 個」。

#### 當天成果

- 狀態：尚未開始——check-skill run 261115.4 找到的 1 個 checker 缺陷，與 [[Task 115]] 兩次沙盒測試看到的 5 個，都還沒改。

### 2026-11-18

#### 當天摘要

- 改好 7 個缺陷
  - 照表 3 改好 7 個缺陷，見表 4；README 的檢查都通過；見第 3 章。
- 結案
  - 結案：重新檢查（run 261118.1）沒再看到 7 個缺陷；Step 6 照表 5 修了 compile-skill 與 gen-skill；新的 2 個缺陷另開 [[Task 138]]；見第 2 章。

#### 當天成果

- 狀態：完成——7 個 checker 缺陷都修好了，重新檢查（run 261118.1）沒再看到它們；Step 6 改了 compile-skill 與 gen-skill，新找到的 2 個 checker 缺陷交給 [[Task 138]]。

### 2026-12-13

#### 當天摘要

- 改 Related 的標題
  - [[Task 54]] 的標題把 Chore 3 改成 chore recheck-skills，Related 表跟著改；意思沒有改。

#### 當天成果

- 狀態：完成——7 個 checker 缺陷都修好了，重新檢查（run 261118.1）沒再看到它們；Step 6 改了 compile-skill 與 gen-skill，新找到的 2 個 checker 缺陷交給 [[Task 138]]。

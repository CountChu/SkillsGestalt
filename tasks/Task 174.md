# Task 174 - 釐清 imp-app run 261127.1 記下的 10 個不清楚之處

**Status**：
- 完成——10 個不清楚之處都已決定，要改的都已改好；Step 7 的 check-skill 驗證找到本 task 帶來的缺口，也已修好，其餘交給別的 task 或留在 check-skill 的 run 裡。

**Goal**：
- 表 1 的 10 個不清楚之處，每一個都決定改不改，要改的就改。

**Raised**：
- 2026-11-27，[[Task 173]] Step 7 的驗證（imp-app run 261127.1）由一個只讀 SKILL.md 的 subagent 跑，它又記下一些不清楚之處；使用者決定跟 [[Task 173]] 改的項目有關的由 [[Task 173]] Step 8 修，其餘的與 keep-English 稽核找到的「組件」另開本 task；收集資料之後，第 1、4 點與 11a 交給別的 task，第 11 點拆成兩點，剩 10 個。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 173]] - 釐清 imp-app run 261126.2 記下的 16 個不清楚之處 | 本 task 的不清楚之處來自它 Step 7 的驗證。 |
| [[Task 169]] - 檢討 run record 的欄位，每一步的時間拿掉或由 script 記 | 第 1 點（run record 的 `prompt` 被蓋掉）交給它。 |
| [[Task 158.9]] - run record 的共用 script | 第 4 點（gen-rsdc-app 與 c4 沒有 session resolver）交給它。 |
| [[Task 156]] - check-skill 比對 MUST FOLLOW 與 Workflow 開頭跟 step 的動作 | 11a（沒有準則比對 step file 的 key 與寫出的檔）交給它。 |
| [[Task 161.4]] - gen-rsdc-app 與 gen-rsdc-skill 寫出 STE 的 RSDC | 第 3、6、10 點改同一組 SKILL pair；本 task 先改，它從改好的版本開始。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 第 2 點改 vibe 的測試，與它重新定義的歷史同檔。 |
| [[Task 158.8]] - chinese 與 keep-English 的檢查 | 第 5、6 點的共用句子與 parity 檢查，可以改由 script 做。 |
| [[Task 140]] - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | 還開著的 check-skill checker task；第 11.1、11.2 點與它同類。 |

## 1. 背景

- 驗證 run 的 Working Dir 是 `checkpoints/imp-app/261127.1`，app 在 `experiment/UnitConv173`，依序跑了 vibe（一次兩條 requirement）、reverse、update 與 doc；# 是開 task 時的編號。
- 第 10 點來自同一天 keep-English 稽核的第二次（清單 261127 版加上 component、guard 與 kernel）；第 11 點來自 check-skill run 261127.3 到 261127.6。
- 不在範圍：第 1 點交給 [[Task 169]]，第 4 點交給 [[Task 158.9]]，11a 交給 [[Task 156]]，各在它們的日誌加一項。

**表 1：10 個不清楚之處的現況、建議與決定**

| # | 不清楚之處 | 現況 | run 261127.1 怎麼做 | 建議 | 決定 |
| --- | --- | --- | --- | --- | --- |
| 2 | vibe 沒有 test runner 的輸出檔；README.txt 的測試指令沒有規定 | 規則缺：imp-app SKILL.md 534–535 行的 Test 只說寫測試，沒說跑 test runner；285 行的 `unit-tests-{K}.json` 只列 Step 3、4、7；76 行只說有 README.txt；Node 22 上 `node --test tests/` 會失敗，`node --test` 與 `node --test tests/*.test.js` 都通過，`run_tests.py` 221–231 行已逐檔處理 | 手動跑測試；README.txt 改寫 `node --test tests/*.test.js` | Test 加「用 test runner 跑，寫出 `unit-tests-{K}.json`」，285 行加 vibe，`step_1.yaml` 加 `unitTestsFile`；README.txt 的指令選 A：`node --test`（Node 20、22 都可，但也跑 `*-test.js`），或 B：`node --test "tests/*.test.js"`（Node 21 以上） | 照建議：vibe 用 test runner 跑、寫出 `unit-tests-{K}.json`，`step_1.yaml` 加 `unitTestsFile`；README.txt 選 A，`node --test` |
| 3 | gen-rsdc-app 沒開過頁面，卻寫出頁面的 verification obligation 已證明 | 規則清楚、run 沒照做：gen-rsdc-app SKILL.md 137 行「it never starts it」、301 行未證明的寫 *not verified*，RSDC-Standard.md 425 行要有人看過；但 imp-app Step 2 先跑 gen-rsdc-app 再掃描頁面，順序讓人容易犯 | `rsdc-draft.md` 572 行寫「−300 °C showed the message」由使用頁面的人證明，當時沒有瀏覽器跑過；留在 RSDC 735 行 | A：gen-rsdc-app 301 行加一句「要靠頁面證明的，除非 requirement 紀錄引用了觀察，否則寫 *not verified*」，到 doc 才補；B：imp-app Step 2 先掃描頁面，把 snapshot 路徑傳給 gen-rsdc-app，兩個 SKILL pair 都要改 | A：gen-rsdc-app 301 行加一句，要靠頁面證明的，沒有引用觀察就寫 *not verified* |
| 5 | glossary 的 term 要留英文 `User`，template twin 的共用句子寫「使用者」 | 規則衝突：chinese SKILL.md 93–96 行照抄共用句子、97–100 行 glossary term 留英文，gen-rsdc-app 297 行要逐字照 template，沒說哪條優先 | RSDC 77 行定義 **User**；twin 有 19 行共用句子寫「使用者」，來自 `RSDC-App-tmp-tw.md` 59–67、94–95、338–365 行 | A：chinese 96 行後加「共用句子優先於 glossary 的規則」，最省，但 twin 一個東西兩種寫法；B：template twin 的共用句子把 user 留英文，或 template 改用 `{THE_USER}`，每個 app 的 twin 都會變 | A：chinese 96 行後加「共用句子優先於 glossary 的規則」 |
| 6 | inline-code span：`check_parity.py` 比集合、`check_rsdc.py --tw` 比個數；gen-rsdc-app 不跑 `--tw` | script 不一致加上缺一步：`check_parity.py` 190–202 行用 `set()`，`check_rsdc.py` 1354–1362 行用 `Counter`；gen-rsdc-app Step 4 只跑 chinese，318 行的 `check_rsdc.py` 沒有 `--tw` | reverse 的 twin 通過 parity，doc 的 `--tw` 才 FAIL 在 2.7 多一個 `python` span | A：gen-rsdc-app Step 4 加跑 `check_rsdc.py --tw`（一行）；B：`check_parity.py` 改用 Counter，較好，但現有的 twin 可能多出 FAIL，要全部掃一次 | A：gen-rsdc-app Step 4 加跑 `check_rsdc.py --tw`；B 記到 [[Task 158.8]] |
| 7 | Wireframe-tmp 沒有 twin template，每個 app 重譯 template 的句子 | 設計如此：Wireframe-tmp.md 8 行「There is no `-tw` template.」，chinese 96 行沒有 template twin 就每行都譯 | Wireframe.md 照抄 template 的 10、30、55 行，重新翻譯 | A：加 `Wireframe-tmp-tw.md` 與 `> [[Wireframe-tmp]]`，imp-app Step 2、7 加 depends_on record，README 的 tree 也要改；B：不改，每個 app 約重譯 8 行 | B：不改 |
| 8 | Wireframe-tmp 第 6 章提到 design document，imp-app 說兩份文件不互相提名 | 規則衝突：Wireframe-tmp.md 69 行「the same defect is written into the design document's Defects」，72–74 行的欄位值 `{THIS_ONE_OR_THE_RSDC}`；imp-app SKILL.md 903 行「Neither document may name the other」，904 行的原因是章號會失效 | Wireframe.md 56 行照抄這句 | A：imp-app 903 行縮成「不以檔名或章號提到另一份」，一行，欄位也跟著成立；B：拿掉 template 69 行那一句，改在 imp-app Step 2、7 說，template 與 twin 都要改 | A：imp-app 903 行縮成「不以檔名或章號提到另一份」 |
| 9 | `code_hashes.py --record` 在 app 的檔不在 git 時也記 HEAD | 有說明的行為：`code_hashes.py` 101–110 行記 `git_head()`，不查 code 檔有沒有被 track 或乾淨；`write_diff` 113–134 行回 `diffNote`，docstring 13–15 行與 imp-app SKILL.md 880–882 行都寫了；潛在的缺陷是記下的 commit 不一定是 hash 的那個狀態 | `.imp-app.json` 的 `codeHashesCommit` 是 247b3326，`step_7.yaml` 寫 git 沒追蹤，整個檔都讀 | A：`--record` 在 `git status --porcelain -- <code files>` 不是空的時寫 `codeHashesCommit: null`，約 3 行，加測 diffNote；B：不改 | A：`--record` 在 code 檔不在 git 或有沒 commit 的改動時，`codeHashesCommit` 寫 `null`，加測試 |
| 10 | gen-rsdc-skill 的 `SKILL-tw.md` 有 3 行用「組件」指 component | 規則清楚，twin 比清單早：twin 41、361、370 行，英文是 SKILL.md 48、368、377 行；tw-keep-english.md 84 行留 component、標記「組件」 | — | 三行經 chinese 改回 component，再跑 parity | 照建議：三行經 chinese 改回 component |
| 11.1 | check-skill 的 `has_own_config` 只看根目錄；`undefined_names` 誤報 | script 缺陷：`scan_skill.py` 1099 行只查 `skill_dir/config.yaml`，1029–1036 行把 `assets/config.yaml` 當 other，imp-app 的 config 在 `assets/`，從 run 261118.16 起報了 15 次，沒有 task 記錄；`undefined_names`（488–494 行）把 design template 的章名與句首的「Two Chinese」當成沒定義的名稱 | — | `has_own_config` 也接受 `assets/config.yaml`（兩行），並改 checking-criteria.md 168 行與 check-skill SKILL.md 265 行；`heading_names` 加上 `assets/*-tmp.md` 的標題；句首數字詞開頭的不算，或不改 | 照建議：`has_own_config` 也接受 `assets/config.yaml`，準則與 SKILL 同步；`heading_names` 加 `assets/*-tmp.md` 的標題；句首選 A，數字詞開頭的不算 |
| 11.2 | checking-criteria 的例子引用 c4 現在還在的缺陷 | 例子會過時：checking-criteria.md 104、126、233、236、338 行（準則 1.4、1.15、1.19、4.4、6.5）；`open_viewer.py` 2 行仍寫 Step 5，c4 的 Open 是 Step 6；[[Task 145]] 160 行記過 | — | c4 的 entry 修好時一起更新例子；在那之前例子仍成立 | 交給 [[Task 140]]：c4 的 entry 修好時一起更新例子；本 task 不等 |

- 行號是 2026-11-27 的檔的行號；原本的第 1、4 點與 11a 移出，第 11 點的 b、c 合成 11.1、d 成為 11.2。

## 2. 結論

- 表 1 的 10 個不清楚之處都照「決定」處理：第 7 項不改，其餘 9 項由 Step 1 到 Step 6 按檔改好，見「日誌」的 2026-11-27。
- check-skill run 261127.7 到 261127.11 確認 `has_own_config` 與 `undefined_names` 的誤報不再出現；它們也找到本 task 帶來的缺口：chinese 的共用行與 `[WARN]` 相反、gen-rsdc-app 與 imp-app 的 doc 手改 twin、gen-rsdc-app 沒列 `rsdc-check-tw.txt`、imp-app 的 `README.txt` 指令與 test runner 不同、沒跑到測試與沒記 commit 時怎麼做，這些在 Step 7 修好。
- 11 個 skill 的 README pair 重記 chinese/SKILL.md，imp-app 的重記 gen-rsdc-app/SKILL.md，gen-skill 的重記 gen_config.py；CHANGES.md 加一筆。
- 留下的問題：
  - 交給別的 task：第 1 點給 [[Task 169]]、第 4 點給 [[Task 158.9]]、11a 給 [[Task 156]]、第 6 項的 B 給 [[Task 158.8]]、第 11.2 項給 [[Task 140]]；4 組 RSDC pair 對 template 與 RSDC-Standard.md 的 CHANGED 留給 [[Task 161.5]]，imp-app README pair 對 RSDC-Standard.md 的 CHANGED 留給 [[Task 161.4]]。
  - check-skill run 261127.7 到 261127.11 的其餘約 20 個 finding 是本 task 之前就有的，沒有改，記在那 5 個 run 裡。

**表 2：改過的檔**

| 檔 | 第幾項 | Step |
| --- | --- | --- |
| imp-app 的 SKILL pair 與 README pair | 2、8，以及 Step 7 的 `README.txt`、沒跑到測試、沒記 commit 與 twin 的 `[FAIL]` | 1、2、7 |
| imp-app 的 `code_hashes.py` 與 `test_code_hashes.py` | 9 | 2 |
| gen-rsdc-app 的 SKILL pair 與 README pair | 3、6，以及 Step 7 的 twin 的 `[FAIL]` 與 `rsdc-check-tw.txt` | 3、7 |
| chinese 的 SKILL pair | 5，以及 Step 7 的共用行的 `[WARN]` | 4、7 |
| gen-rsdc-skill 的 `SKILL-tw.md` | 10 | 5 |
| check-skill 的 `scan_skill.py`、SKILL pair 與 `checking-criteria.md` pair | 11.1 | 6 |
| 記錄 chinese/SKILL.md、gen-rsdc-app/SKILL.md 或 gen_config.py 的 README pair、CHANGES.md | header quote 與 Forge 要做的 | 7 |

**表 3：驗證**

| 檢查 | 結果 |
| --- | --- |
| `test_code_hashes.py` | 7 個 case 通過，拿掉檢查時失敗 |
| 改前與改後的 `scan_skill.py`，19 個 common skill | 只有 imp-app、chinese、gen-rsdc-app、gen-rsdc-skill 的誤報消失，與 check-skill 自己的行號 |
| check-skill run 261127.7 到 261127.11 | 誤報不再出現；本 task 帶來的缺口在 Step 7 修好 |
| 各 pair 的 `check_parity.py --keep` 與 `diff_md.py --verify` | 0 failure，PASS |
| `depends_on.py check` | 只剩留給 [[Task 161.4]] 與 [[Task 161.5]] 的 CHANGED |
| git hook | 每個 commit 都沒有 FAIL |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 11 個不清楚之處，每一個在現在的檔裡怎麼寫、缺了什麼，以及建議。
- ✅ 要改的檔有沒有其他 task 正在改。

### 收集的資料

- 每一點的現況、run 261127.1 的做法與建議見表 1。
- 類型：
  - 規則缺或衝突：第 2、5、8 點。
  - 規則清楚、run 沒照做：第 3 點（順序讓人容易犯）、第 10 點（twin 比清單早）。
  - script 的缺陷或不一致：第 6、11.1 點；第 9 點是有說明的行為，有潛在缺陷。
  - 設計如此：第 7 點；第 11.2 點等 c4 修好。
- 要選做法的：第 2、3、5、6、7、8、9 點。
- 重疊：
  - [[Task 161.4]] 改 gen-rsdc-app 與 gen-rsdc-skill 的 SKILL pair，與第 3、6、10 點同檔。
  - [[Task 162]] 改 imp-app 的歷史，與第 2 點同檔。
  - [[Task 158.8]] 與第 5、6 點同主題，[[Task 158.7]] 與第 6 點、[[Task 158.3]] 與第 9 點同主題。
  - [[Task 140]] 是還開著的 check-skill checker task，與第 11.1、11.2 點同類。
- 2026-11-27 時，要改的檔都沒有還沒 commit 的改動。

### 要問使用者的問題

- ✅ 第 1、4 點與 11a 移不移出、第 7、9 點留不留、第 11 點怎麼分，以及表 1 的欄位、與 [[Task 161.4]] 怎麼錯開、狀態。
- ✅ 表 1 的每一個不清楚之處改不改、怎麼改，逐項問。
- ✅ 寫進本 task 的方式：Step 怎麼分、交給別的 task 的記錄時機、與 [[Task 162]] 的順序、驗證、commit。

### 使用者的回答

- 收集資料之後問了 6 個問題：第 1 點交給 [[Task 169]]、第 4 點交給 [[Task 158.9]]、11a 交給 [[Task 156]]，各在日誌記一筆；第 7、9 點留著，逐項問時再決定；第 11 點拆成 11.1（b、c）與 11.2（d）；表 1 照 [[Task 173]] 的欄位，逐項問完再加「決定」欄；第 3、6、10 點由本 task 先改，[[Task 161.4]] 從改好的版本開始；狀態改成 🔄，一個 commit。
- 10 項逐項白話說明後，使用者都照建議：第 2 項 README.txt 選 A、第 3、5、6、8、9 項選 A、第 7 項選 B 不改、第 11.1 項句首選 A、第 11.2 項交給 [[Task 140]]；決定記在表 1。
- 寫入前問了 6 個問題：Step 按檔分 6 個再加驗證；第 6 項的 B 與第 11.2 項和決定同一個 commit 記到 [[Task 158.8]] 與 [[Task 140]]；第 11.2 項本 task 不等；imp-app 的 SKILL pair 由本 task 先改，[[Task 162]] 從改好的版本開始；驗證跑各 Step 的檢查與 check-skill，不再跑完整的 app run；先一個寫決定的 commit，之後每個 Step 各自 commit。

## 4. 要做的

- ✅ Step 1 - imp-app 的 SKILL pair 與 README pair：第 2、8 項；先讀 imp-app 的 README，照「When the Skill Is Changed」做，動手前看 `git status`。
- ✅ Step 2 - imp-app 的 `code_hashes.py` 與它的測試：第 9 項；SKILL pair 描述 `--record` 的地方一起改。
- ✅ Step 3 - gen-rsdc-app 的 SKILL pair：第 3、6 項；先讀 gen-rsdc-app 的 README。
- ✅ Step 4 - chinese 的 SKILL pair：第 5 項；先讀 chinese 的 README。
- ✅ Step 5 - gen-rsdc-skill 的 `SKILL-tw.md`：第 10 項，經 chinese 的流程。
- ✅ Step 6 - check-skill 的 `scan_skill.py`、`checking-criteria.md` pair 與 SKILL pair：第 11.1 項；先讀 check-skill 的 README。
- ✅ Step 7 - 驗證：每個 Step 跑那個 skill 的 README 給的檢查；對改過的 skill 跑 check-skill，`has_own_config` 與 `undefined_names` 的誤報不再出現；記錄改過的檔的 header quote 一起重記，CHANGES.md 加一筆。

## 5. 驗證

- 10 個不清楚之處各有決定，要改的都已改，結果記在「日誌」。
- 改過的 pair 走 chinese 的流程，parity 0 failure，`--verify` 與 md-style 通過。
- `check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 改一條規則之前，先查它會不會與同一份 SKILL.md 的 MUST FOLLOW、別的 step 或檢查它的 script 相反：Step 3 與 Step 4 的新句子各與一條既有規則相反，到 Step 7 的 check-skill 才找到；這是本 repo 改 skill 的做法，不寫成 topic。

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 開 task 與收集資料
  - 從 [[Task 173]] Step 7 的驗證 run 261127.1 開出，收其餘的點、keep-English 稽核的「組件」與 check-skill 的 checker 缺陷。
  - 一個只讀的 subagent 核對每一點的現況與 run 的做法，寫成表 1；第 1、4 點與 11a 交給 [[Task 169]]、[[Task 158.9]] 與 [[Task 156]]，剩 10 個。
- 逐項問
  - 10 項逐項白話說明，使用者都照建議，第 7 項不改、第 11.2 項交給 [[Task 140]]；決定記在表 1，Step 按檔分成 6 個再加驗證。
- Step 1 到 Step 6
  - 依序改 imp-app、`code_hashes.py`、gen-rsdc-app、chinese、gen-rsdc-skill 的 twin 與 check-skill 的 `scan_skill.py`；每個 Step 動手前分兩輪問問題。
  - commit 照新的 hook 寫 `No change:` 與 `No Forge change:`，先試跑 hook。
- Step 7：驗證
  - 一個 subagent 跑 5 個 skill 的 check-skill；RSDC pair 因為還不是 STE，不重記。
  - 又問了 7 個問題後修掉本 task 帶來的缺口，重記 header quote，CHANGES.md 加一筆。

#### 當天成果

- 狀態：完成——10 個不清楚之處都已決定，要改的都已改好；Step 7 的 check-skill 驗證找到本 task 帶來的缺口，也已修好，其餘交給別的 task 或留在 check-skill 的 run 裡。
- 改過的檔見表 2，驗證見表 3。
- commit：`e71014e3` 收集資料、`68fb553e` 決定、`458108f7` Step 1、`46400194` Step 2、`b49dc2fb` Step 3、`023f30e7` Step 4、`2ea6c7da` Step 5、`d78f2bce` Step 6、`665fa6f6` Step 7；都只在本地。

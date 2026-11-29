# Task 161.4 - gen-rsdc-app 與 gen-rsdc-skill 寫出 STE 的 RSDC

**Status**：
- 完成——gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 doc 照 STE rules 寫英文 RSDC，並處理 STE 檢查的結果；兩次試跑寫出的 RSDC 都通過 `check_ste.py --ste`，試跑與 check-skill 找到的問題也已修好。

**Goal**：
- gen-rsdc-app 與 gen-rsdc-skill 寫 RSDC 時，以及 imp-app 的 doc 改 RSDC 時，自己寫的文字也用 STE，寫完以 `check_ste.py` 檢查。
- 三個 skill 的 SKILL.md、README 與中文版跟著改，照各自 README 的 When the Skill Is Changed 改並跑它的檢查；imp-app 的 README pair 對 RSDC-Standard.md 的 CHANGED 在本 task 重記。

**Raised**：
- 2026-11-21，[[Task 161]] 的評估之後，使用者選了做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。

**Depends on**：
- [[Task 161.2]]
- [[Task 161.3]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | 以 asd-ste 產生草稿、審核、取代原檔的做法。 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它改 gen-rsdc-skill 的連結與 MD report 的位置；兩邊改同一個 SKILL pair 時錯開。 |

## 1. 背景

- template 改成 STE 之後，填出來的 RSDC 只有共用句子是 STE；其餘文字由這兩個 skill 自己寫（[[Task 161]] 的表 4）。
- 所以要這兩個 skill 也照 STE 寫，填出來的 RSDC 才整份是 STE。
- imp-app 的 update 與 doc 指令也會改 RSDC；它的 README 與中文版在 [[Task 161.2]] 之後對 RSDC-Standard.md 報 CHANGED，等本 task 決定它們怎麼寫 STE 之後再重記。
  - gen-imp-app 的 README 也報 CHANGED，但 [[Task 163]] 把 gen-imp-app 移到 archived，本 task 不再重記它。

## 2. 結論

- 三個 skill 不用 asd-ste skill，寫英文 RSDC 時直接照 **STE rules**（asd-ste 的 `ste-rules.md`）寫，再讀 `check_rsdc.py` 的 STE 結果 `ste/<RSDC 名稱>.txt`，關掉 `[FAIL]`、換掉或改寫未核准的字，留下的連同原因記成 `steLeft`；imp-app 的 update 不寫文件，只改 doc，doc 只修它寫的句子。
- 兩次試跑（gen-rsdc-app run 261127.2、gen-rsdc-skill run 261127.1 的 Step 0 到 9）寫出的 RSDC 都通過 `check_ste.py --ste`；它們與 check-skill run 261127.12 到 261127.14 找到本 task 帶來的問題，由 Step 4 修好。
- imp-app 的 README pair 對 RSDC-Standard.md 的 CHANGED 在 Step 3 重記；CHANGES.md 加一筆。
- 留下的問題：
  - 試跑記下、跟 STE 無關的 15 個不清楚之處交給 [[Task 175]]；twin 的一個 `[WARN]` 也要整份重建交給 [[Task 158.8]]。
  - [[Task 161.5]] 可以開始了：4 份 RSDC 改成 STE 之後才重記。
  - 三個 skill 的 description 沒提 STE（rec 3.3），因為都已接近 1024 字元，不改；check-skill 這 3 個 run 的其餘 finding 是本 task 之前就有的，沒有改。

**表 1：改過的檔**

| 檔 | 改了什麼 | Step |
| --- | --- | --- |
| gen-rsdc-app 的 SKILL pair 與 README pair | MUST FOLLOW、term **STE rules**、Step 0 的檢查、Step 3 的寫法與 STE 結果、`steLeft`、記下兩個 STE 連結；Dataflow 畫 STE rules 與 `ste/` | 1、4 |
| gen-rsdc-skill 的 SKILL pair 與 README pair | 同上，在 Step 7 與 Step 9；Step 7 照 template 所說刪 `>` 的行；`step_9.yaml` 的 `ste`、`steLeft` 與 `runs`；MD report 的 RSDC Check | 2、4 |
| imp-app 的 SKILL pair 與 README pair | MUST FOLLOW、term、Step 0 的檢查、Step 7 的寫法與 STE 結果、`rsdcCheck` 的 `ste` 與 `steLeft`；README pair 重記 RSDC-Standard.md 與 gen-rsdc-app/SKILL.md | 1、3、4 |
| CHANGES.md | 一筆 Task 161.4 | 4 |

**表 2：驗證**

| 檢查 | 結果 |
| --- | --- |
| gen-rsdc-app run 261127.2（UnitConv173 的副本） | `check_ste.py --ste` PASS；RSDC Checker、parity 與 `--tw` PASS |
| gen-rsdc-skill run 261127.1（clean-checkpoints，Step 0 到 9） | `check_ste.py --ste` PASS；RSDC Checker PASS；STE 連結與 header note 保留 |
| check-skill run 261127.12 到 261127.14 | 本 task 帶來的 finding 由 Step 4 修好 |
| 六組 pair 的 `check_parity.py --keep` 與 `diff_md.py --verify` | 0 failure |
| 三份 README 的 `depends_on.py check` | UNCHANGED |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 兩個 skill 寫 RSDC 的 step，以及在哪一個 step 跑 `check_ste.py`。

### 收集的資料

- 三個 SKILL.md 都沒有提到 STE；它們都已經跑 `check_rsdc.py --rsdc`，而 [[Task 161.2]] 之後它會跑 `check_ste.py --ste`，結果是 `[WARN]`（`STE_FAILS` 是 `False`），全文存在 Working Dir 的 `ste/<RSDC 名稱>.txt`。
  - gen-rsdc-app：Step 3 寫英文半邊，同一步跑 `check_rsdc.py --rsdc`。
  - gen-rsdc-skill：Step 7 寫 RSDC，Step 9 與 Step 11 跑 `check_rsdc.py --rsdc`。
  - imp-app：Step 7 的 doc 跑 `check_rsdc.py --rsdc`，update 也改 RSDC。
- template 已是 STE（[[Task 161.3]]），所以照抄的共用句子已是 STE，header note 也有 STE 的宣告與 `Technical words:` 行，由 skill 填。
- 最近的 `experiment/UnitConv173/docs/UnitConv173-RSDC.md`（750 行）已接近 STE：`check_ste.py --ste` 只有 2 項 FAIL，20 句超過字數上限、22 行不只一句；另有未核准的字的警告，例如 convert 出現 15 次，建議 CHANGE。
- 寫 STE 的規則在 asd-ste 的 `references/ste-rules.md`；asd-ste skill 本身是產生草稿、使用者在審核頁審核、再取代原檔，適合一次改一份已有的檔。

### 要問使用者的問題

- ✅ STE 檢查沒過時，skill 自己改寫，或列給使用者。

### 使用者的回答

- 做法：[[Task 161]] 選了表 5 的做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。
- 改成 STE 的方法：三個 skill 不用 asd-ste skill，寫英文 RSDC 時直接照 ste-rules.md 寫，再關掉 `check_rsdc.py --rsdc` 的 STE 結果裡的每一個 FAIL；每次 run 不開審核頁。
- 未核准的字換成 `check_ste.py` 建議的核准字；app 或 skill 自己的技術用語列在 header note 的 `Technical words:` 行，不改 ste-custom.md。
- 改不到 PASS 時，skill 自己改寫，剩下的連同原因寫進 step file 與 handoff，列給使用者；`STE_FAILS` 仍是 `False`，不擋 run。
- imp-app 的 update 與 doc 也納入本 task。
- 驗證保留：用 experiment/ 的測試 app 與一個小 skill，由只讀 SKILL.md 的 subagent 各跑一次。
- 中文版：改完英文，同一次以 chinese skill 改中文版。

## 4. 要做的

- ✅ Step 1 - gen-rsdc-app 的 SKILL pair 與 README pair：Step 3 照 ste-rules.md 寫英文半邊、填 `Technical words:` 行，關掉 STE 結果的 FAIL、換掉未核准的字，剩下的寫進 `step_3.yaml` 與 handoff；先讀 gen-rsdc-app 的 README。
- ✅ Step 2 - gen-rsdc-skill 的 SKILL pair 與 README pair：Step 7 與 Step 9 同樣；先讀 gen-rsdc-skill 的 README。
- ✅ Step 3 - imp-app 的 SKILL pair 與 README pair：doc 同樣（update 不寫文件），README pair 重記 RSDC-Standard.md；先讀 imp-app 的 README。
- ✅ Step 4 - 驗證：gen-rsdc-app 對 UnitConv173 的副本、gen-rsdc-skill 對一個小 skill 各跑一次，`check_ste.py --ste` 是 PASS；對三個 skill 跑 check-skill；記錄改過的檔的 header quote 一起重記，CHANGES.md 加一筆。

## 5. 驗證

- 用 gen-rsdc-app 與 gen-rsdc-skill 各寫一份測試的 RSDC，`check_ste.py --ste` 是 PASS，check-rsdc 沒有 STE 的 FAIL。
- 改過的 pair 走 chinese 的流程，parity 0 failure，`--verify` 與 md-style 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- skill 要求一份 reference 的規則時，只指向它、不複製：Step 4 前的 Technical words 規則複製了 ste-rules.md 的 House Rule 6，結果漏了動詞；這是本 repo 寫 skill 的做法，不寫成 topic。

## 7. 日誌

### 2026-11-21

#### 當天摘要

- 提出
  - [[Task 161]] 選了做法 A，拆成 5 個 sub task，本檔是其中之一。

#### 當天成果

- 狀態：尚未開始——[[Task 161]] 選了做法 A，本 sub task 還沒開始。
- 還沒改任何檔。

### 2026-11-27

#### 當天摘要

- gen-imp-app 移出範圍與跟 [[Task 174]] 錯開
  - [[Task 163]] 把 gen-imp-app 移到 archived，本 task 不再重記它的 README；[[Task 174]] 先改 gen-rsdc-app 的 SKILL pair，本 task 從改好的版本開始。
- 收集資料與決定
  - 三個 SKILL.md 都沒提 STE，但都已跑 `check_rsdc.py --rsdc`，它的 STE 檢查是 `[WARN]`；問了 6 個問題，決定直接照 ste-rules.md 寫、不用 asd-ste skill，imp-app 納入。
- Step 1 到 Step 3
  - 依序改 gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 SKILL pair 與 README pair，每個 Step 動手前分兩輪問問題；imp-app 只改 doc，README pair 重記 RSDC-Standard.md。
  - `check_parity.py` 要用 `--en`/`--tw` 給參數，[[Task 174]] Step 7 回報的 parity 其實沒有跑；補跑 8 組 pair 都是 0 failure。
  - Step 1 的日誌被 [[Task 158.4]] 的 commit `15d776a1` 一起帶進去。
- Step 4：驗證
  - 兩個 subagent 並行試跑，兩份 RSDC 的 `check_ste.py --ste` 都 PASS；修了試跑與 check-skill 找到的問題，開 [[Task 175]]，在 [[Task 158.8]] 的日誌加一項。

#### 當天成果

- 狀態：完成——gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 doc 照 STE rules 寫英文 RSDC，並處理 STE 檢查的結果；兩次試跑寫出的 RSDC 都通過 `check_ste.py --ste`，試跑與 check-skill 找到的問題也已修好。
- 改過的檔見表 1，驗證見表 2。
- commit：`89a64de2` 與 [[Task 174]] 錯開、`bf1a70d4` 收集資料與決定、`f37108b3` Step 1（日誌在 `15d776a1`）、`abaefa36` Step 2、`9aadd27f` Step 3、`987d35d9` Step 4；都只在本地。

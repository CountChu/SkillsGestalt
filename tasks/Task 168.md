# Task 168 - check_parity.py 比對中文版的技術用字與英文版的 Technical words

**Status**：
- 完成——`check_parity.py` 比對中文版的技術用字與英文版的 Technical words，19 對都 PASS；check-skill 找到的既有問題留給 [[Task 170]]

**Goal**：
- chinese skill 的 `check_parity.py` 比對中文版 `技術用字：` 行與英文版 `Technical words:` 行的字：
  - 兩邊的字不同時，報出只在一邊的字。
- chinese skill 照它的 README 的 When the Skill Is Changed 改，並通過它列出的檢查。
- 本 repo 每一對 STE 檔與中文版都通過新的比對。

**Raised**：
- 2026-11-26，[[Task 161.6]] 補做時發現：DFD-tw.md、RSDC-Standard-tw.md、tw-keep-english-tw.md 多列了 12 個 2026-11-02 就收進 ste-custom.md 的字，英文版早已拿掉，卻沒有任何檢查報出來。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 161.6]] - 整理各 STE 檔的 Technical words 與 ste-custom | 發現這個缺口，並以人工拿掉那 12 個字。 |
| [[Task 170]] - 修正 check-skill run 261126.2 在 chinese 找到的 5 個既有問題 | 本 task 跑 check-skill 時找到、168 之前就有的問題。 |
| [[Task 57]] - 擴充 Chore 1：列出已是核准詞的技術用字，並在拼法清單改了之後重查 | 處理英文版的同一類問題：`check_ste.py` 只以 INFO 說出已核准的技術用字。 |

## 1. 背景

- 英文 STE 檔的 `Technical words:` 行由 `check_ste.py` 檢查；中文版的 `技術用字：` 行應該列同樣的字，但中文版不跑 `check_ste.py`。
- `check_parity.py` 比對中文版與英文版的結構，卻不比對這一行的字；`diff_md.py --verify` 只看英文版改了哪些行。
- 所以英文版拿掉一個字時，中文版若沒有跟著拿掉，就一直留著：[[Task 161.6]] 查到 3 份中文版多列的 12 個字，從 2026-11-02 留到 2026-11-26。

## 2. 結論

- `check_parity.py` 新增一項 FAIL 的比對：英文版 fence 外第一行 `> Technical words:` 與中文版第一行 `> 技術用字：`，字、順序與大小寫都要相同，中文版以 `、` 分隔、以 `。` 結尾；只有一邊有這一行也是 FAIL，兩邊都沒有時不檢查。
- chinese 的 SKILL.md 與中文版：Step 2 加上「照抄技術用字」的規則，Step 3 的清單加上第 12 項。
- 本 repo 19 對 STE 檔與中文版都 PASS；副本上多一個字、換順序或大小寫、缺一邊的行、少了 `。`，都 FAIL。
- 記錄 chinese/SKILL.md 的 22 份 README 都重記；也補上 [[Task 161.6]] Step 6 漏掉的 229 組 header quote 紀錄。
- `/check-skill chinese` 找到的 5 個既有問題留給 [[Task 170]]；兩個 checker 盲點記在 170 的背景，沒有另開 task。
- CHANGES.md 加一筆：Forge 的中文版若和英文版的技術用字不同，parity check 會 FAIL。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `check_parity.py` 怎麼讀中文版的檔頭，新的比對放在哪一項檢查。
- ✅ 本 repo 與 InvestForge 有哪些中文版的 `技術用字：` 行，和英文版的字是否都相同；有沒有刻意不同的情形。
- ✅ chinese skill 的 README 的 When the Skill Is Changed 要求的改動與檢查。

### 收集的資料

- `check_parity.py` 的 `main()` 依序做各項比對，以 `check()` 印 PASS 或 FAIL；新的比對放在 glossary term 那一項之後、line for line 之前，SKILL.md Step 3 的清單也依這個順序。
- 本 repo 有 19 份中文版有 `技術用字：` 行，每一份的字與英文版完全相同，順序與大小寫也相同；InvestForge 沒有這樣的中文版，也沒有刻意不同的情形。
- chinese skill 的 README 要求：SKILL.md 與 README 各跑 `check_parity.py`、README 跑 `depends_on.py check`、跑 `/check-skill chinese`；記錄 chinese/SKILL.md 的各 skill README 會報 CHANGED，要讀過再重記。

### 要問使用者的問題

- ✅ 字不同時報 FAIL 或 WARN。
- ✅ 比對時是否不分大小寫，順序是否要相同。
- ✅ 改了之後要不要在 CHANGES.md 告訴各 Forge。
- ✅ 要不要跑 `/check-skill chinese`。

### 使用者的回答

- 2026-11-26，另開本 task，不併進 [[Task 57]]：它改的是 chinese skill，與 asd-ste、chore 無關。
- 2026-11-26，字不同時報 FAIL。
- 2026-11-26，字、順序與大小寫都要相同。
- 2026-11-26，只有一邊有這一行時，也報 FAIL；兩邊都沒有時不檢查。
- 2026-11-26，在 CHANGES.md 告訴各 Forge。
- 2026-11-26，跑 `/check-skill chinese`。

## 4. 要做的

- ✅ Step 1 - `check_parity.py` 加上技術用字的比對，模組說明寫出它；本 repo 19 對都 PASS，副本上的多一個字、換順序與大小寫、缺中文版的行、缺英文版的行四種情形都 FAIL。
- ✅ Step 2 - chinese 的 SKILL.md 與中文版，Step 3 的清單加上第 12 項，原本的 12、13 改成 13、14；兩份的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。
- ✅ Step 3 - 記錄 chinese/SKILL.md 的 README 重記；同時補上 [[Task 161.6]] Step 6 漏掉的 header quote。
- ✅ Step 4 - 跑 `/check-skill chinese`（run 261126.2），處理它的結果：
  - 與本 task 有關的照使用者的決定修：第 12 項不用 header note；Step 2 加上「照抄技術用字」；script 要求 `。` 結尾；新 regex 放回 `SECTION_CITE_RE` 的註解之前。
  - 168 之前就有的 1.1、4.1、4.3、5.1、6.1 另開 [[Task 170]]。
- ✅ Step 5 - CHANGES.md 加一筆；commit。

## 5. 驗證

- 在 workspace 以外的副本上，讓中文版多列一個字：`check_parity.py` 報出它。
- 本 repo 每一對 STE 檔與中文版，`check_parity.py` 都沒有新的 FAIL。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-26

#### 當天摘要

- 提出
  - [[Task 161.6]] 補做時發現中文版的 `技術用字：` 行沒有任何檢查，使用者決定另開本 task。
- 收集資料與問使用者
  - 19 份中文版的 `技術用字：` 行與英文版完全相同；InvestForge 沒有這樣的中文版。
  - 使用者決定：報 FAIL、字順序大小寫都要相同、缺一邊的行也 FAIL、寫 CHANGES.md、跑 `/check-skill chinese`。
- 實作
  - `check_parity.py` 加上比對，SKILL.md 與中文版的 Step 2、Step 3 寫明。
  - 22 份 README 重記 chinese/SKILL.md，並補上 [[Task 161.6]] Step 6 漏掉的 229 組紀錄。
- check-skill
  - run 261126.2：與本 task 有關的 4.2 與兩個盲點照使用者的決定修；5 個既有問題另開 [[Task 170]]。

#### 當天成果

- 狀態：完成——`check_parity.py` 比對中文版的技術用字與英文版的 Technical words，19 對都 PASS；check-skill 找到的既有問題留給 [[Task 170]]
- 結果見「2. 結論」。
- 這天的 commit 只在本機的 repository。

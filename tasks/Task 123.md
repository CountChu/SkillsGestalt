# Task 123 - 改寫 STE 檔裡的 reader

**Status**：
- 完成——7 個 STE 檔的 37 處 reader 都已改寫，`draft.py recheck` 33 份全部通過。

**Goal**：
- ste-custom.md 拿掉 reader 之後，照 reader 所指的 role 改寫每個 STE 檔裡的 reader（表 2）。
  - 每個檔案改完，`check_ste.py --ste` 沒有 `[FAIL]`，也不再有 reader 的 `[WARN]`。
  - 有 twin 的以 chinese skill 一起改，parity check 沒有 failure。
  - 依賴改過的檔的文件讀過後重新記錄，`depends_on.py check` 為 UNCHANGED。
- 最後跑一次 `draft.py recheck`，verdict PASS。

**Raised**：
- 2026-11-15，[[Task 119]] 審閱 check-rsdc 的 SKILL.md 的 STE draft 時，使用者決定從 ste-custom.md 的核准字拿掉 reader，其他 STE 檔另開 task 改寫。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 119]] - 新增 check-rsdc skill：對照 RSDC-Standard.md 檢查一份 RSDC | 在那裡決定不核准 reader，並改了 ste-custom.md 與 check-rsdc 的 SKILL.md 的 STE draft。 |

## 1. 背景

- asd-ste run 261114.2 把 check-rsdc 的 SKILL.md 改寫成 STE 時，reader 在同一份 draft 裡指了兩個不同的 role：Step 3 的 reader 是執行 skill 的 agent，Step 4 的 reader 是讀報告的使用者。
- 在 RSDC 的情境裡還有第三種：讀設計文件的人。
  一個字指三個 role，違反 STE 規則 1.11。
- 使用者決定把 reader 從 ste-custom.md 的 Words 表拿掉，放進新的一節「Words Not Approved」，寫明改用哪些詞。
- 拿掉之後，`check_ste.py` 會把 reader 當成 Issue 9 不核准的字，在每個用到它的 STE 檔報 `[WARN]`；這是警告，不是 `[FAIL]`，所以 `draft.py recheck` 仍會通過，但每個 STE 檔都該改寫。

## 2. 結論

- ste-custom.md 的 Words Not Approved 多了一種寫法：人或 agent 都可能讀的文件，寫 the person or the agent that reads the document。
- 表 2 的 7 個檔案都改寫了，每個檔案一個 commit；有 twin 的一起改，依賴它們的文件都重新記錄。
- 用到 agent 的 STE 檔，把 agent 加進 Technical words：字典核准的 agent 不是 AI agent 的意思（STE 規則 1.3）。
- 只剩 ste-custom.md 的 Words Not Approved 那一列還有 reader，那一列就是在說不要用它。

**表 1：每個檔案的改法**

| 檔案 | reader 指的是 | 改成 | commit |
| --- | --- | --- | --- |
| ste-custom.md | — | Words Not Approved 加上 the person or the agent that reads the document | 162abbd |
| RSDC-Standard.md | 讀文件的人或 agent；讀值的程式 | the person or the agent that reads the document；the program that reads it | 481f63f、9200439 |
| tw-keep-english.md | 讀文件的人或 agent；收到警告的人 | the person or the agent that reads the document；the user or the agent | 494df97 |
| ste-rules.md | 讀文件的人或 agent；例句 | the person or the agent that reads the document；the user | 4e39a40 |
| check-rsdc 的 README.md | 讀文件的人或 agent；做判斷的 agent | the person or the agent that reads the document；the agent | 9200439 |
| DFD.md | 讀 DFD 的人或 agent | the person or the agent that reads the DFD | 30d7672 |
| README-tmp.md，以及照抄它的 clean-checkpoints、compile-skill 的 README | 讀文件的人或 agent | the person or the agent that reads the document | d64ff4f |
| asd-ste 的 SKILL.md | 判斷 `[WARN]` 的 agent | the agent | 5ad47e1 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 開始時的決定

- 使用者決定：RSDC-Standard.md 的 Changes in This Version 也改；讀文件的人寫「人與 agent 都寫」，在 Words Not Approved 與 the person who reads the document 並列；讀資料的程式寫 the program that reads it；照抄 README-tmp 那一句的 README 一起改；每個檔案一個 commit。
- RSDC-Standard.md 與 tw-keep-english.md 只換用字、不改規則，所以版本不變。
- ste-rules.md 雖在 header quote 宣告 STE 規格，本文並不是 STE（原本就有 23 句超過長度），所以只換掉 reader，不改寫整句。

#### 拿掉核准時的盤點

依 git 追蹤的 STE 檔，在 header quote 以外的文字中數 reader 與 readers：

**表 2：用到 reader 的 STE 檔**

| 檔案 | 處數 | twin |
| --- | --- | --- |
| `skill-groups/common/references/RSDC-Standard.md` | 24 | 有 |
| `skill-groups/common/references/tw-keep-english.md` | 5 | 有 |
| `skill-groups/common/skills/asd-ste/references/ste-rules.md` | 3 | 無 |
| `skill-groups/common/skills/check-rsdc/README.md` | 2 | 有 |
| `skill-groups/common/references/DFD.md` | 1 | 有 |
| `skill-groups/common/templates/README-tmp.md` | 1 | 有 |
| `skill-groups/common/skills/asd-ste/SKILL.md` | 1 | 有 |

ste-custom.md 自己的 2 處已在 [[Task 119]] 改掉：reader 那一列移到 Words Not Approved，雙重否定那條規則的 Why 改成「the person who reads the document」。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 依 ste-custom.md 的 Words Not Approved，照 reader 所指的 role 改寫表 2 每一處：
  - 執行 skill 的 agent：the agent。
  - 讀報告的人：the user。
  - 讀文件的人：the person who reads the document。
  - 讀資料的程式：the program that reads it。
- ✅ Step 2 - 每個檔案改完後跑 `check_ste.py --ste`，沒有 `[FAIL]`，也不再有 reader 的 `[WARN]`。
- ✅ Step 3 - 有 twin 的檔案以 chinese skill 更新 twin，parity check 沒有 failure。
- ✅ Step 4 - 改到被別的文件記錄的檔案時，讀過依賴它的文件，再以 `depends_on.py record` 重新記錄；RSDC-Standard.md 只改用字，不換版本。
- ✅ Step 5 - README-tmp.md 是 gen-skill 的 template，改完後新的 README 會跟著用新的詞；既有 skill 的 README 若照抄了那一句，也一起看。
- ✅ Step 6 - 最後跑一次 `draft.py recheck`。

## 5. 驗證

- 每個 STE 檔改完都跑 `check_ste.py --ste`：沒有 `[FAIL]`，也沒有 reader 的 `[WARN]`。
- 每個 twin 的 parity check 沒有 failure。
- 依賴 RSDC-Standard.md（14 份）、tw-keep-english.md（2 份）、ste-rules.md（2 份）、DFD.md（23 份）、README-tmp.md（13 份）的文件都重新記錄，`depends_on.py check` 為 UNCHANGED。
- `draft.py recheck --root .`：33 份 STE 檔與 twin 全部重新記錄，verdict PASS。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 建立：[[Task 119]] 審閱 check-rsdc 的 SKILL.md 的 STE draft 時，使用者決定不核准 reader，其他 STE 檔在本 task 改寫。
- 改寫 reader
  - 完成：改寫 7 個 STE 檔的 reader，並以 `draft.py recheck` 重新記錄 ste-custom.md。

#### 當天成果

- 狀態：完成——7 個 STE 檔的 37 處 reader 都已改寫，`draft.py recheck` 33 份全部通過。

### 2026-11-27

#### 當天摘要

- 改格式
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——7 個 STE 檔的 37 處 reader 都已改寫，`draft.py recheck` 33 份全部通過。

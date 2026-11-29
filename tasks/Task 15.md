# Task 15 - 把其餘 template 與 skill 的 placeholder 改成大括號寫法

**Status**：
- 完成——2026-10-11 其餘 template、規則與 skill 都改成 `{UPPER_SNAKE}`，兩件待決定的事也已決定並做完。

**Goal**：
- 把兩份 RSDC template 之外的其餘 template、規則與 skill 裡的 placeholder 從 `___UPPER_SNAKE___` 改成 `{UPPER_SNAKE}`，EN 與 twin 一起改，在 Obsidian 不再顯示成粗斜體。
  - 檢查 placeholder 的 script 認得新寫法。
  - 決定反引號裡的 placeholder 算不算沒寫完，並確認 mermaid 圖裡的 placeholder 顯示正常。

**Raised**：
- 2026-10-10，使用者在 Obsidian 看 template 時，發現 `___PLACEHOLDER___` 被顯示成粗斜體。

**Depends on**：
- —

**Related**：

- —

## 1. 背景

背景：`___UPPER_SNAKE___` 在 Markdown 裡就是粗斜體的標記。
2026-10-10 決定改用 `{UPPER_SNAKE}`：
- Obsidian 照字面顯示，不會變成斜體。
- 反引號維持原本的兩種意思：placeholder 的值本身是程式碼（例如 `` `{FILE_1}` ``），或只是「提到」一個 placeholder 而不是留下沒填的。
- repo 原本就用大括號表示要代換的值；大寫底線（寫文件時填）與小寫駝峰（例如 `{skillGroups.common}`，執行時解析）以大小寫區分。

沒有採用「加反引號」：會和上面兩種反引號的用法混在一起，連結目標與 mermaid 圖裡也加不了，tw 裡黏著中文的 placeholder 還得逐一補空格。

## 2. 結論

- 兩份 RSDC template、`check_rsdc.py` 與 gen-rsdc-skill 先改；其餘的由一支 script 換掉 332 個 `___X___`，涵蓋 SKILL template、README template、`Wireframe-tmp.md`、兩份 report 規則，以及 gen-skill、check-skill、synch-two-mds。
- 兩件待決定的事：
  - 任何大寫的 `{…}` 都算沒寫完，不論在不在反引號裡；說明時一律寫 `{PLACEHOLDER}`，這個名稱永遠豁免。
  - mermaid 圖用 mermaid 10.9.1 在瀏覽器實際渲染，4 張圖都沒有錯誤，placeholder 照字面顯示。
- gen-skill、check-skill、chinese 與 asd-ste 說明 placeholder 的句子人工改寫；`scan_skill.py` 與 `check_rsdc.py` 認兩種寫法，舊寫法當作沒填。
- 驗證通過：10 組 twin 的 `check_parity.py` 沒有新的失敗，`depends_on.py check` 六份 README 全部 UNCHANGED。
- 留下的問題：
  - SKILL template 的 `name: {SKILL_NAME}` 在 YAML 裡會被讀成物件；有 4 處大括號套大括號。
  - 沒有用 gen-skill 寫拋棄式 skill 再以 check-skill 檢查，也沒有跑完整的 `/check-skill`。
  - `tasks/` 裡舊 task 的 `___X___` 是歷史紀錄，不改。
- 來源：Status、「收集的資料」的「已完成」與「做了什麼」、「要問使用者的問題」、「使用者的回答」、「要做的」的「留下的」、「驗證」；commit 是以 `task 15:` 開頭的 1 個，`cd3021e`（只在本地的 tag `archive/master`）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

**已完成**：
- 兩份 RSDC template，EN 與 tw：Skill-System 每份 182 個（tw 183 個——第 32 行把 EN 的 it 寫成 `{THE_SYSTEM}`），App 每份 96 個。
  template 區塊的說明改成「一份填好的文件若還留著任何一個，就有一部分沒有人寫」。
- `check_rsdc.py` 的 `PLACEHOLDER_RE` 同時認 `{UPPER_SNAKE}` 與舊的 `___UPPER_SNAKE___`，不認小寫的 `{skillGroups.common}`。
- gen-rsdc-skill 的 `SKILL.md` 與 tw 提到 placeholder 的那一句。

**做了什麼**

使用者先選定的做法：
- 沒填的 placeholder：任何大寫的 `{…}` 都算沒寫完，不論在不在反引號裡。
- 說明 placeholder 時一律寫 `{PLACEHOLDER}`，這個名稱本身永遠豁免。
- 舊寫法：檢查 script 繼續認 `___X___`，當作沒填。
- README template 一併納入（它在 Task 22 才建立，原本不在清單上）。
- mermaid 圖：實際渲染確認。

轉換：一支 script 把 332 個 `___X___` 換成 `{X}`，EN 與 tw 同時。
- SKILL template 與 tw 各 72 個，README template 與 tw 各 52 個，`Wireframe-tmp.md` 27 個，`report-md-rules.md` 13 個，`report-yaml-rules.md` 1 個。
- gen-skill 的 `SKILL.md` 與 tw 各 19 個，check-skill 的 `SKILL.md` 與 tw 各 2 個，synch-two-mds 1 個。

人工改寫的說明句（EN 與 tw 同步）：
- gen-skill：glossary 的 placeholder 定義、兩處「收尾前掃描」，以及 `{STEP_N_*}`。
- check-skill：`SKILL.md` 的 leftovers 與 readme-shape 兩處，`checking-criteria.md` 第 8 項。
- chinese：kept-English span 的定義，以及 Step 的第 6、9 項。
- asd-ste：kept span 的定義。
- chinese、asd-ste、check-skill 的工具都還認舊寫法，所以這些句子寫成「`{PLACEHOLDER}`，或舊檔寫成的 `___PLACEHOLDER___`」。

script：
- check-skill 的 `scan_skill.py`：`PLACEHOLDER` 認兩種寫法，並豁免 `{PLACEHOLDER}` 與 `___PLACEHOLDER___`。
- `check_rsdc.py`：`PLACEHOLDER_RE` 同樣豁免。

依賴：gen-skill、check-skill、asd-ste 的 `README.md` 與 tw 追蹤了 SKILL template、README template 與 chinese 的 `SKILL.md`（asd-ste 另有 `report-yaml-rules.md`）。
這些改動不影響 README 的內容，所以用 `depends_on.py record --target` 只重新記錄這幾項。

### 要問使用者的問題

- ✅ gen-skill 的規則是「placeholder 留在反引號外面才算沒寫完」，可是 SKILL template 有 36 個 placeholder 本來就在反引號裡（例如 `` `___SCRIPT_PATH_1___` ``），沒填也不會被抓到。
  改寫法時，要不要一併改成「任何大寫的 `{…}` 都算沒寫完，說明 placeholder 的句子除外」。
- ✅ 兩份 RSDC template 的 mermaid 圖裡也有 placeholder（放在引號裡，例如 `CALLER{{"{THE_CALLER}"}}`）。
  RSDC Checker 的形狀檢查通過，但還沒有在 Obsidian 實際看過圖是否正常。

### 使用者的回答

- 任何大寫的 `{…}` 都算沒寫完，不論在不在反引號裡；說明時一律寫 `{PLACEHOLDER}`，這個名稱永遠豁免。
- mermaid 圖用 mermaid 10.9.1 在瀏覽器實際渲染，4 張圖都沒有錯誤，placeholder 照字面顯示。

## 4. 要做的

照同一方式改其餘的檔：

- ✅ Step 1 - SKILL template：`.github/common/templates/SKILL-tmp.md` 與 tw，各 90 個，其中 36 個在反引號裡。
- ✅ Step 2 - `imp-app/assets/Wireframe-tmp.md`，27 個。
- ✅ Step 3 - `rules/report-md-rules.md`，13 個；`rules/report-yaml-rules.md` 提到 `___USER_PROMPT___`。
- ✅ Step 4 - 說明或引用 placeholder 的 skill：gen-skill（glossary 的 placeholder 定義、逐一列出的 placeholder、「掃描 `___`」那一句）、check-skill（`SKILL.md` 與 `checking-criteria.md` 第 8 項，各有 tw）、synch-two-mds（`___REPORT_FILENAME___`）、chinese（列出要原樣保留的 token，`{placeholder}` 已涵蓋新寫法，可能只需改例子）。
- ✅ Step 5 - script：check-skill 的 `scan_skill.py`（`PLACEHOLDER`）。
  chinese 的 `scan_md.py` 的 `TOKEN_RE` 已經兩種都認，不必改。

**留下的**：
- SKILL template 的 frontmatter `name: {SKILL_NAME}` 在 YAML 裡會被讀成物件，不是字串。
  目前沒有工具把 template 的 frontmatter 當字串讀，parity 檢查也通過；gen-skill 填完之後就是字串。
- SKILL template 有 4 處 `{skillGroups.{SKILL_GROUP}}`，是大括號套大括號；填完之後就是 `{skillGroups.common}` 這類執行時的值。
- 沒有跑 gen-skill README 列的最後一項：用 gen-skill 寫一個拋棄式的 skill，再用 check-skill 檢查。
  也沒有跑完整的 `/check-skill`；只跑了它們的 script。
- `tasks/` 裡的舊 task 仍寫著 `___X___`，那是歷史紀錄，不改。

## 5. 驗證

驗證：
- `check_parity.py`：10 組 twin（兩份 template、gen-skill 與 check-skill 的 `SKILL.md` 與 README、`checking-criteria.md`、chinese 與 asd-ste 的 `SKILL.md`、asd-ste 的 README）與改動前相同，沒有新的失敗；gen-skill 原本的一個警告消失了。
- `scan_skill.py`：新寫法被抓到，`{PLACEHOLDER}` 不再被當成沒填。
- `depends_on.py check`：六份 README 全部 UNCHANGED。
- mermaid：README template 與 tw、兩份 RSDC template 的 4 張圖，用 mermaid 10.9.1 在瀏覽器實際渲染，都沒有錯誤，每個 placeholder 都照字面顯示在節點裡。

## 6. 知識

—

## 7. 日誌

### 2026-10-10

#### 當天摘要

- 提出
  - 提出：在 Obsidian 看範本時，發現 `___PLACEHOLDER___` 被顯示成粗斜體。
- 先改兩份 RSDC template
  - 決定改用 `{UPPER_SNAKE}`；兩份 RSDC 範本、`check_rsdc.py` 與 gen-rsdc-skill 先改。

#### 當天成果

- 狀態：進行中——兩份 RSDC template、`check_rsdc.py` 與 gen-rsdc-skill 先改成 `{UPPER_SNAKE}`，其餘的還沒改。

### 2026-10-11

#### 當天摘要

- 其餘的改寫
  - 其餘範本、規則與 skill 都改成 `{UPPER_SNAKE}`。
- 決定待決定的事
  - 兩件待決定的事也已決定並做完。

#### 當天成果

- 狀態：完成——其餘 template、規則與 skill 都改成 `{UPPER_SNAKE}`，兩件待決定的事也已決定並做完。

### 2026-10-16

#### 當天摘要

- 重排格式
  - 依 `tasks/CLAUDE.md` 的格式重排成六章，內容沒有改。

#### 當天成果

- 狀態：完成——2026-10-11 其餘範本、規則與 skill 都改成 `{UPPER_SNAKE}`，兩件待決定的事也已決定並做完。

### 2026-10-18

#### 當天摘要

- 改連結
  - 2026-10-16 那一行連到的 `tasks/CLAUDE.md` 已刪除，連結改成 inline code，字句沒有改（[[Task 62.1]]）。

#### 當天成果

- 狀態：完成——2026-10-11 其餘範本、規則與 skill 都改成 `{UPPER_SNAKE}`，兩件待決定的事也已決定並做完。

### 2026-11-27

#### 當天摘要

- 改格式
  - 拿掉 `3. 規劃` 的 2 個 date stamp，日期已在日誌的 day section 裡，意思沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——2026-10-11 其餘 template、規則與 skill 都改成 `{UPPER_SNAKE}`，兩件待決定的事也已決定並做完。

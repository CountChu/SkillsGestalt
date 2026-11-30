# Task 162.1 - imp-app 拿掉 MD report 之後，實跑 vibe 到 doc 並跑 check-skill

**Status**：
- 尚未開始——[[Task 162]] 已結案，可以開始收集資料。

**Goal**：
- 在一個暫存的 app dir 依序跑 imp-app 的 vibe、reverse、update、test 與 doc，確認 [[Task 162]] 改的 History.md 照 SKILL.md 寫與讀。
  - 除了 start 之外每個 command 一筆，標題是 `## {n} {command} - run {yymmdd}.{N}, {yyyy-mm-dd}`，最後一行指向 step file。
  - 讀的 step 照標題的 command 讀到對的那幾筆；結尾顯示 History.md，並說它沒有 commit。
  - 跑 `/check-skill imp-app`，每個結果沒有問題，或對每個結果做出決定。

**Raised**：
- 2026-11-29，[[Task 162]] 的 Step 4 只跑程式的檢查，使用者選擇把完整的實跑與 `/check-skill` 另開成 sub task。

**Depends on**：
- [[Task 162]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 本 task 做它的「5. 驗證」裡的實跑與 `/check-skill`。 |
| [[Task 158.16]] - imp-app 的 lifecycle record 與 {K} 編號由 script 寫 | 已結案：lifecycle record 由 `lifecycle.py` 寫，step file 以 step saver 的 `--append` 累加，`{K}` 由 `--next-k` 給；它只在暫存 workspace 模擬，實跑由本 task 驗。 |

## 1. 背景

- [[Task 162]] 改了 imp-app 的 SKILL pair 與 README pair：不寫 MD report，prompt log 改成 `{appDir}\docs\History.md`，test 與 deploy 也寫一筆，start 不寫。
- 它的 Step 4 跑了程式的檢查：`run_skill_checks.py imp-app gen-rsdc-app` 與 `lint_skill.py` 沒有 failure，parity 0 failure，`resolve_session.py --dry-run` 不再印 `mdReport`。
- 沒有跑的是實跑與 `/check-skill`：要開瀏覽器，跑 gen-rsdc-app、c4、chinese 與 STE，約 1 到 2 小時。
- imp-app 的 README 的 When the Skill Is Changed 也要求一次實跑：vibe 在 reverse 之後被擋，reverse 在第一次 update 之後被擋。
- [[Task 158.16]] 之後，imp-app 以 `lifecycle.py` 寫 lifecycle record，以 step saver 的 `--append` 與 `--next-k` 寫 step file 與取 `{K}`：實跑也驗這些。

### 白話說明

這個 task（一項記錄在案、可以跨多次工作接著做的待辦工作）要實際跑一次 imp-app，它是一份 skill（給 AI agent 照著做的一份操作說明），用來一步步做出並維護一個網頁 app。
上一個 task 改了 imp-app 記錄歷史的方式，把每次執行的經過改記在 app 裡的 History.md 這份檔案，但當時只跑了程式的自動檢查，沒有真的從頭跑一遍。
所以這裡要在一個暫時的資料夾，依序跑建立、反推、更新、測試與寫文件這幾個 command（imp-app 的子指令），看歷史紀錄寫得對不對、不該跑的順序有沒有被擋下。
最後再用 check-skill（檢查一份 skill 寫得對不對的 skill）檢查 imp-app，對每個結果做出決定。
目前還沒開始，只是上一個 task 已經結案，可以動手收集資料。
下一步先決定暫時的資料夾放在哪裡、跑完要不要清掉，再問使用者要用什麼需求來建 app、要不要也跑部署。
一句話：真的從頭跑一遍 imp-app，確認它新的歷史紀錄方式與檢查都沒有問題。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 暫存的 app dir 放在哪裡：app dir 要相對於 workspace 的根，在 report 目錄之外；實跑留下的 Checkpoint Dir、run record 與 handoff file 要不要清掉。

### 收集的資料

—

### 要問使用者的問題

- ⬜ vibe 用什麼需求；要不要也跑 deploy，它要一個 target。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料，問完「要問使用者的問題」。

## 5. 驗證

- History.md 依時間有 vibe、reverse、update、test 與 doc 各一筆，start 沒有。
- doc 之後 `check_rsdc.py --c4` 沒有 `[FAIL]`。
- vibe 在 reverse 之後被擋，reverse 在第一次 update 之後被擋。
- `/check-skill imp-app` 沒有新的 issue，或對每個結果做出決定。
- 同一個 command 跑兩次（例如 update）時，step file 有兩筆、`{K}` 檔有兩份，lifecycle record 每個 command 一筆。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-29

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 提出

- [[Task 162]] 的 Step 4 只跑程式的檢查；使用者選擇把實跑與 `/check-skill` 另開成本 task。

#### [[Task 158.16]] 結案

- [[Task 158.16]] 把它的實跑交給本 task：Related、背景與驗證各加一項。

# imp-dodo-ctl

> [save_step.py]({skillGroups.common}/scripts/save_step.py)  `2026-12-04`  `5eba048898fe`
> [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)  `2026-12-04`  `52daef7b135d`

擁有 **DodoCtl** 的 skill；DodoCtl 是一個 workspace 的 dodo 任務的控制介面。
每個 workspace 以它的設定給的名稱組裝自己的一份：InvestForge 的 InvForgeCtl、InvestTrade 的 InvTradeCtl、InvestFeed 的 InvFeedCtl。

原始碼放在這裡。
`dodoCtl.appDir` 指名的 app dir（例如 `apps/InvForgeCtl/`）是 build product——由 [build_app.py](build_app.py) 組裝，每次它執行時都會被覆寫，**但不包括** `node_modules/` 與 `.doit-db/`，組裝從不碰它們。
請在這裡編輯各 component；在 app 目錄裡的編輯會在下一次組裝時消失，而且沒有 diff 能說明失去了什麼。

- app 必須是什麼：[references/DodoCtl-RSDC.md](references/DodoCtl-RSDC.md)
- 頁面包含什麼：[references/Wireframe.md](references/Wireframe.md)
- 如何修改它：[SKILL.md](SKILL.md)
- app 讀取的每一個值：workspace 的 `config.shared.yaml` 的 `dodoCtl` 區塊，`gen_config.py` 把它複製進 `config.yaml`

# Overview

這個 skill 是修改 DodoCtl、並在修改之後組裝其 app 目錄的 SOP。
每一項對 DodoCtl 的修改都用它：換一個 dodo 檔、改變任務卡片顯示的內容、修正解析器、新增 endpoint，或改變一次執行的串流方式。
app 必須是什麼寫在 design document 裡，頁面包含什麼寫在 wireframe 裡；這個 skill 說明每個 step 依照哪一節建造哪一個 component，以及每項修改如何被證明與記錄。

[SKILL.md](SKILL.md) 中 Workflow 的每個 step，名稱與其標題相同。

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 把 prompt 轉成要修改的 component 與各自的 contract 章節，並取得 Run Number | config.yaml、skill config、design document、wireframe | step file：step_0.yaml、run record |
| Step 1 - The app config | 建造或修改 app config，並依 design document 4.4 節中它的那一列證明它 | design document、`config.shared.yaml` 的 `dodoCtl.config` 區塊 | `config.shared.yaml` 的 `dodoCtl.config` 區塊、step file：step_1.yaml、MD report：Changes |
| Step 2 - The interpreter resolver | 建造或修改 interpreter resolver，並依 design document 4.4 節中它的那一列證明它 | design document、`server/app.js` | `server/app.js`、step file：step_2.yaml、MD report：Changes |
| Step 3 - The task parser | 建造或修改 task parser，並依 design document 4.4 節中它的那一列證明它 | design document、`server/app.js` | `server/app.js`、step file：step_3.yaml、MD report：Changes |
| Step 4 - The task runner | 建造或修改 task runner，並依 design document 4.4 節中它的那一列證明它 | design document、`server/app.js` | `server/app.js`、step file：step_4.yaml、MD report：Changes |
| Step 5 - The stdin relay | 建造或修改 stdin relay，並依 design document 4.4 節中它的那一列證明它 | design document、`server/app.js` | `server/app.js`、step file：step_5.yaml、MD report：Changes |
| Step 6 - The run database allocator | 建造或修改 run database allocator，並依 design document 4.4 節中它的那一列證明它 | design document、`server/app.js` | `server/app.js`、step file：step_6.yaml、MD report：Changes |
| Step 7 - The request handler | 建造或修改 handler，並依 design document 4.4 節中它的那一列證明它 | design document、`server/app.js` | `server/app.js`、step file：step_7.yaml、MD report：Changes |
| Step 8 - The server entry | 建造或修改 server entry，並依 design document 4.4 節中它的那一列證明它 | design document、`server/server.js` | `server/server.js`、step file：step_8.yaml、MD report：Changes |
| Step 9 - The page shell | 建造或修改 page shell，並依 design document 4.4 節中它的那一列證明它 | design document、`server/public/index.html` | `server/public/index.html`、step file：step_9.yaml、MD report：Changes |
| Step 10 - The page behaviour | 建造或修改 page behaviour，並依 design document 4.4 節中它的那一列證明它 | design document、`server/public/index.html` | `server/public/index.html`、step file：step_10.yaml、MD report：Changes |
| Step 11 - Assemble and prove the folder | 執行 build_app.py，它把每個 component 複製進 app dir，並證明組裝出來的資料夾 | skill root、skill config | app dir、step file：step_11.yaml、MD report：Assembly、run record |

每個 step 以 `save_step.py` 寫出它的 step file 並更新 run record，Step 0 也以它取得 Run Number。
[run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) 給出一次執行的 Working Dir。

step 使用的、skill 目錄中 SKILL.md 以外的檔案：

- `build_app.py` —— Step 11 執行它，把各 component 複製進 app dir
- `references/DodoCtl-RSDC.md` —— design document：app 必須是什麼
- `references/Wireframe.md` —— wireframe：頁面包含什麼
- `server/` —— Step 1 到 10 建造、並由 build_app.py 複製的 component

每個 step 的 Purpose 寫在 SKILL.md 中它的那一節。

# Prompts

**這個 app 沒有 vibe-coding 歷史。**
DodoCtl 起源於 InvCtl，也就是 InvestForge 的 skill imp-inv-ctl 裡 InvestForge 的控制介面。
2026-12-04 它移到 `common` 群組成為 imp-dodo-ctl，讓 InvestTrade 與 InvestFeed 組裝自己的一份（Task 218）。
InvCtl 是手寫的，在這個 skill 建立時就已經每天在用；它是被接手的，而不是由 prompt 建造出來的，所以這裡沒有可呈現的 prompt 日誌，它背後也沒有初版或迭代的 record。

取而代之的，是放在 app 自己目錄裡、手寫的 `RSDC.md`，它只帶有 Requirements 與 Specification。
它被移進 `references/`，並擴充成設計文件組：它的兩節保留了下來，而 1.4、2.3 以後、3 與 4 是讀原始碼推導出來的。
它的 git 歷史跟著這次移動。

design 2.10 中的缺陷是掃描找到的，不是有人回報的。
缺陷 1 與 2，以及一個失效的 `EventSource`，來自那次推導期間對執行中頁面的掃描；缺陷 1 與 `EventSource` 之後已經消失。
缺陷 3 來自證明 2026-10-07 的樹狀結構修改：關閉頁面會終止 `doit`，但不會終止 action 啟動的東西。

**這個 app 並未通過每一項 workspace 標準 app 檢查**，這一點被記錄下來，而不是被修正：剩下的兩項偏離以及各自的代價，見 design 4.3。
DodoCtl 早於那項標準——它使用 Express 並帶有 `node_modules/`，而它的頁面放在一個檔案裡。
它的設定，包括埠，都在 `app.config.json` 裡。

2026-09-16 它成為可掛載的，這是同一個決定：`app.js` 公開 `createApp()`，`server.js` 只在直接執行時才綁定埠，而頁面以相對於自身的位址找到 server。
現在一個 host 可以在它自己的前綴下服務它：

```js
const express = require("express");
const { createApp } = require("./InvForgeCtl/app");
express().use("/ctl", createApp({ root: "./InvForgeCtl" })).listen(4000);
```

# Running the pieces by hand

組裝 app 目錄：

```
python ~/GitHub2027/SkillsGestalt/skill-groups/common/skills/imp-dodo-ctl/build_app.py --workspace .
python ~/GitHub2027/SkillsGestalt/skill-groups/common/skills/imp-dodo-ctl/build_app.py --workspace . --dry-run   # read, don't write
```

啟動它：

```
cd apps/InvForgeCtl && node server.js        # then http://localhost:3200/
```

在任何沒有 `node_modules/` 的資料夾裡，都要先執行 `npm install`。

列出一個 dodo 檔提供什麼，而不啟動任何東西：

```
curl -s 'http://localhost:3200/api/dodo-files'   # the port is serverPort in app.config.json
curl -s 'http://localhost:3200/api/tasks?file=..%2FInv%2Fdodo.py'
```

## Verifying a run without running anything real

每個設定好的任務都會做真正的工作，而 `task_test` 會開啟一個程式並執行八個 pytest 套件。
**絕不要為了檢查 UI 而在真正的任務上按 Run。**
改用 probe：把組裝好的 `server.js` 與 `public/` 複製到這次執行的 Working Dir 中的一個目錄，`checkpoints/imp-dodo-ctl/{yymmdd}.{N}/`，以 symlink 連上 `node_modules`，並寫出它的 `app.config.json`，帶一個空閒的 `serverPort`，以及一個為此而寫的 dodo 檔：

```python
def task_ok():    return {"actions": ["echo ok"], "verbosity": 2}
def task_fails(): return {"actions": ["exit 3"], "verbosity": 2}
def task_asks():  return {"actions": ["python3 -c \"input('press any key: ')\""], "verbosity": 2}
```

然後直接操作 API：

```
curl -s -N -X POST 'http://127.0.0.1:3298/api/run/ok?file=.%2Fprobe%2Fdodo.py'
curl -s -N -X POST 'http://127.0.0.1:3298/api/run/ok?file=.%2Fprobe%2Fdodo.py&action=0'   # one action alone
curl -s -X POST -H 'Content-Type: application/json' -d '{"text":"x\n"}' \
     'http://127.0.0.1:3298/api/input/asks'
curl -s -X POST -H 'Content-Type: application/json' -d '{"text":"x\n"}' \
     'http://127.0.0.1:3298/api/input/asks?action=0'                                    # that action's stdin
```

要測樹狀結構的 probe，還需要一個有相依的任務、一個以 `doit -f` 執行第二個已設定 probe 檔的 action 與一個執行未設定檔案的 action，以及兩個互相依賴的任務。
絕不要執行最後兩個——doit 會拒絕這個循環，但沒有理由去驗證這一點。

停止 probe server 要**依它的埠**，絕不依命令列的 pattern：

```
kill $(lsof -nP -iTCP:3298 -sTCP:LISTEN -t)
```

`pkill -f "node server.js"` 會比對到這個 workspace 裡其他每一個 app——AppDock、InvTechRank、InvFinSight——並且會把它們全部停掉。

要到達某個頁面狀態，而不是一個 API 結果，必須先驅動頁面，再向它要它自己的 DOM：headless dump 會和串流競速，抓到的是 `Running` 而不是 verdict。

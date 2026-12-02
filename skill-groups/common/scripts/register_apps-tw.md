# Register Apps Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：app、AppDock、body、button、conflict、control port、digit、dock、Forge、letter、mapping、mount、port、register、registration、rule doc、rule script。

這些規則說明 `register_apps.py` 怎麼把一個 Forge 的 dock 與 app 註冊到 AppDock。
`register_apps.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_register_apps.py`：它照本檔的例子檢查 script。

AppDock 是一個程式，可以開好幾個 dock。
dock 是一個 port，有一頁按鈕，dock 的每個 app 一個按鈕。
AppDock 不知道一台電腦有哪些 Forge。
每個 Forge 把自己的 dock 與 app 送到 AppDock 的 control port，AppDock 保留它們，直到那個 Forge 再註冊一次。

Forge 在自己的 `config.shared.yaml` 寫 `docks:` 與 `apps:`，`gen_config.py` 把它們寫進 `config.yaml`：

```yaml
docks:
  home:
    title: Home
    port: 8791
apps:
  ctl:
    dock: home
    label: Ctl
    href: /ctl/
    appDir: apps/Ctl
    note: the control page
  wiki:
    dock: home
    label: Wiki
    href: https://example.org/
```

每次改了 `docks:` 或 `apps:` 之後，在 Forge 的根目錄執行 script：

```bash
python skill-groups/common/scripts/register_apps.py
```

`--forge` 給 Forge 的名稱，`--url` 給 AppDock 的 control port。
`--remove` 移除註冊；加上 `--dry-run` 時，script 不送出。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 停下來時，會寫出規則的編號，以及怎麼繼續。
每個結果都是 FAIL：script 不送出，或 AppDock 保留它最後接受的那次註冊。

## 1. The Name of the Forge Is a Name

- **規則**：Forge 的名稱只有字母、數字、`_`、`.` 與 `-`，而且以字母或數字開頭。
  它最多 64 個字元。
  沒給 `--forge` 時，名稱是根目錄的名稱。
- **原因**：名稱放進 request 的路徑，AppDock 以這個名稱保留註冊。
- **例外**：沒有。
- **結果**：FAIL。
- **對**：根目錄是 `InvestForge/`，名稱是 `InvestForge`。
- **錯**：`--forge ../etc`。
- **訊息**：`[FAIL] rule 1: the Forge name '../etc' is not a name - letters, digits, _ . - only, up to 64 characters: give a different name with --forge`。

## 2. config.yaml Has docks: and apps:

- **規則**：Forge 的根目錄有 `config.yaml`，裡面有一個 `docks:` mapping 與一個 `apps:` mapping。
  每個 mapping 至少有一項。
- **原因**：script 送出 Forge 的 dock 與 app，而它們在 `config.yaml` 裡。
- **例外**：`--remove` 不讀 `config.yaml`。
- **結果**：FAIL。
- **對**：`config.yaml` 有上面例子的 `docks:` 與 `apps:`。
- **錯**：`config.shared.yaml` 有 `docks:`，但沒有 `apps:`。
- **訊息**：`[FAIL] rule 2: config.yaml has no apps: - write them in config.shared.yaml, and run gen_config.py`。

## 3. Each Dock and Each App Has the Correct Shape

- **規則**：每個 dock 有 `title`，以及 1 到 65535 的 `port`。
  每個 app 有 `docks:` 裡的一個 `dock`、一個 `label` 與一個 `href`，也可以有 `appDir` 與 `note`。
  script 把每個 `appDir` 從根目錄換成絕對路徑，那個目錄裡要有 `app.js`。
  dock 與 app 沒有別的 key。
- **原因**：AppDock 從 app 的 `appDir` 裡的 `app.js` 掛上它，掛在它 `href` 的路徑。
  沒有 `appDir` 的 app 只是一個帶連結的按鈕。
  script 在送出前找到錯誤時，你在 Forge 裡改正它，AppDock 保留它最後接受的那次註冊。
- **例外**：`--dry-run` 檢查形狀並顯示 body，但不送出 body。
- **結果**：FAIL，每個問題一行。
- **對**：app `ctl` 有 `appDir: apps/Ctl`，而 `apps/Ctl/app.js` 存在。
- **錯**：dock `home` 有 `port: high`，app `wiki` 有 `dock: lab`。
- **訊息**：`[FAIL] rule 3: config.yaml has docks or apps of the wrong shape:`，接著每個問題一行，例如 `  dock home has no port from 1 to 65535`。

## 4. AppDock Answers

- **規則**：AppDock 在 `--url` 給的 control port 回應。
  沒給 `--url` 時，control port 是 `http://127.0.0.1:8780`。
- **原因**：註冊是送給 AppDock 的 request，而 AppDock 不是每台電腦隨時都在執行。
- **例外**：加上 `--dry-run` 時，script 不送出。
- **結果**：FAIL。
- **對**：AppDock 在執行，script 為每個 dock 印一行。
- **錯**：AppDock 沒有在執行。
- **訊息**：`[FAIL] rule 4: AppDock does not answer at http://127.0.0.1:8780/api/forges/InvestForge - [Errno 61] Connection refused: start AppDock, or give its control port with --url`。

## 5. AppDock Accepts the Registration

- **規則**：AppDock 接受這次註冊。
  形狀不對，或與別的 Forge 的註冊有 conflict 時，AppDock 不接受。
  這些是 conflict：
  - 一個 `appDir` 在兩個 dock。
  - 同一個 dock 的兩個 app 用同一個 mount 路徑。
  - 一個 dock 有兩個 port。
  - 兩個 dock 用同一個 port。
- **原因**：AppDock 知道這台電腦的所有 Forge，script 只知道一個 Forge。
  所以由 AppDock 找出 conflict，script 照 AppDock 給的原文印出每個問題與每個 conflict。
- **例外**：沒有。
- **結果**：FAIL，AppDock 保留這個 Forge 最後被接受的那次註冊。
- **對**：兩個 Forge 給 dock `home` 同一個 port。
- **錯**：Forge `InvestForge` 給 dock `home` 的 port 是 8791，Forge `BiosForge` 給它的是 3100。
- **訊息**：`[FAIL] rule 5: AppDock refused the request with 409:`，接著每個 conflict 一行，例如 `  dock port: dock home has port 3100 in Forge BiosForge, and port 8791 in Forge InvestForge`。

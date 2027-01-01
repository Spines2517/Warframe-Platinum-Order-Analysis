# 操作說明（不再需要 Google 試算表）

## 整體流程

```
GitHub Actions 每 12 小時自動執行
   └─ WFM_Searcher.py   抓 warframe.market → 存快照 data/snapshots/*.json.gz、官方商品資料 data/items.json、商品變動紀錄 data/item_changes.csv
   └─ scripts/build_site.py   快照 + manual/ 的手動表 → site/data.js、site/history.js、site/prev.js
   └─ 打包成 artifact「wfm-site」(保留 14 天) 供下載，並發布到 GitHub Pages
```
紫卡的成交資料由 `WFM_Rivens.py` 在每次建站前更新（→ `data/riven/`）：DE 官方每週一台灣 08:00 公布前一週的成交，只要幾秒。

紫卡詞條占比由 `.github/workflows/riven-stats.yml` 執行 `WFM_RivenStats.py`，每週一輪（台灣週六起算，凌晨 03:35 跑，兩晚抓完）。沒跑、中斷、查詢失敗或沒抓齊的武器，隔天會自動補抓；補到週一還有缺會通知 Discord，也會列在待處理清單。

## 每週看網站
最簡單：直接打開線上網站 https://spines2517.github.io/Warframe-Platinum-Order-Analysis/ （由 GitHub Pages 發布，每次 Actions 執行後自動更新；第一次使用需在倉庫 Settings → Pages 把來源設為 GitHub Actions）。

也可以下載產物自己開：
1. 到 GitHub 專案的 **Actions** 分頁，點最新一次成功的 **Run WFM_Script**。
2. 拉到最下面的 **Artifacts**，下載 **wfm-site**，解壓縮。
3. 用瀏覽器開啟 `index.html` (資料檔 `data.js`、`history.js`、`prev.js` 和資料夾 `snaps` 要和它放在同一個資料夾)。
4. 同一個壓縮檔裡的 `待處理清單.txt` 會告訴你有哪些商品需要補資料 (見下方)。

## 手動維護的表 (manual/ 資料夾)
這些是原本試算表裡「需要自己打的欄位」，現在都是 CSV，直接在 GitHub 網頁上改：
1. 在 GitHub 專案裡點進 `manual/` 的檔案，按右上角的鉛筆圖示 (Edit this file)。
2. 修改後按右上角綠色的 **Commit changes…**，再按一次確認即可。
3. 下一次 Actions 執行 (或手動按 **Run workflow**) 就會用新的表。

| 檔案 | 內容 |
|---|---|
| reputation.csv | 各聲望來源的商品、聲望值、最高等級額外倍數 (只有第一欄有字的列是來源標題) |
| source_class.csv | 每個商品的標籤與入手方式 1~9 |
| arcane_list.csv / arcane_convert.csv | 豆卡名單 (最高等級、稀有度) 與核心換算表 |
| ayatan_endo.csv | 阿耶檀識塑像鑲不同星星可兌換的核心 (空白=不能這樣鑲)。不鑲星當 0 等、全部鑲滿當滿等；不用投入 |
| arcane_special.csv | 特殊 MOD (安魂／防毒／效價) 的專用換算：每一級可兌換的核心。名單上的商品先照這張表算，沒列的才用稀有度；這些是消耗品，不算投入量 |
| rep_sources.csv | 集團聲望排行與概覽只保留這裡列出的入手方式 (一行一個)；刪掉檔案或清空則不過濾 |
| plains.csv | 平原資源商品 |
| exchange.csv / exchange_resource.csv | 兌換商品與所需兌換數、各兌換物的資源效率 |
| augment.csv / augment_sources.csv、vault.csv / vault_sources.csv | 商品、抽取機率、需兌換數、期望值來源清單 (儲藏箱頁只用抽取機率與期望值，不使用需兌換數) |
| rounds.csv / rounds_sources.csv | 任務獎勵頁：商品、該輪抽取機率 (官方掉落表)、期望值來源清單。沒有固定機率的來源 (賞金、入侵等) 機率留空，也不列入期望值 |
| enemies.csv / enemies_sources.csv | 敵人掉落頁：商品、打倒一隻的掉落機率與掉落敵人 (官方掉落表的英文名)；enemies_sources.csv 決定歸在一般敵人或特殊敵人，期望值欄填 Y 才計算期望值 |
| nightwave_baro.csv | 午夜電波與 Baro 的商品與花費 (來源欄決定放哪一頁) |
| baro_last.csv | Baro 上次帶來每樣商品的日期，由 `python scripts/update_baro.py` 從 WIKI 產生；較新的日期會自動取自 `picks/baro/` 的清單 |
| lang_table.csv | 語言對照表 (繁／簡／英)，**唯一依據**：建置時不再自動翻譯或用 OpenCC 轉換商品名。新商品上架後要自己補一列；表上沒有的商品會列在 `待處理清單.txt`，簡體與英文暫時顯示繁體原文 |
| src_names.csv | 來源、陣營、任務等名稱的繁／簡／英 |
| name_aliases.csv | 舊名稱 → 新名稱 (遊戲改名時，讓舊資料接到新商品) |

注意：商品名稱必須和遊戲 API 的繁體名稱**完全一致**。不一致的會列在 `待處理清單.txt`。

## 待處理清單.txt
- 「尚未分類入手方式的新商品」：新上架的商品，請到 `manual/source_class.csv` 補一列 (商品名、標籤、入手方式)。
- 「○○.csv 裡找不到的商品名」：該商品已改名或下架。改名的話修改 CSV，或在 `name_aliases.csv` 加一列「舊名稱,新名稱」。

## 在自己的電腦上產生網站
```
pip install -r requirements.txt
python scripts/build_site.py      # 需要先 git pull 取得最新快照
```
產生的檔案在 `site/`。

## 歷史資料
- `legacy/` 是 2026-12-07 以前從試算表匯出的歷史價格 (每次抓取一欄)。之後的資料全部來自 `data/snapshots/`。
- 兩者接在一起使用，不需要再動 `legacy/`。

## Actions 設定 (Secrets)
- `GOOGLE_CREDENTIALS`（可選）：有設才會把每輪資料另外寫進名為 `WFM` 的 Google 試算表；沒設、或試算表寫入失敗，都只會略過試算表並在執行頁面留警告，快照與網站照常更新。
- `DISCORD_WEBHOOK_URL`（可選）：爬蟲、建置、快照提交或 GitHub Pages 發布失敗時，傳一則附執行連結的訊息到這個 Discord 頻道。設定方式：Discord 頻道設定 → 整合 → Webhook → 新 Webhook → 複製網址，貼到倉庫 Settings → Secrets and variables → Actions → New repository secret。
- 排程是每天台灣 09:05、21:05（UTC 1:05、13:05），配合每天 08:00 (UTC+8) 的聲望刷新。GitHub 的排程不保證準時，延遲是正常的。

## 週中位數的算法
價格的「週」= 近 7 天的加權中位數，越近期越重，每往前 3 天權重減半。某天手動多跑幾輪，那天合計也只算一天的份量。買賣單數不加權，是每天中位數的中位數。交易機會榜的「近7天中位數」也用同樣的權重，但每天只取最後一份快照。
2027-01-01 起改用這個算法（之前每天一樣重），平均誤差少約 5%，所以和更早的週價相比會有一點差異。

沒人掛單的那次會記成 0。大多數時間有人掛單的商品，價格與價差只取有掛單的那幾次，不會被 0 拉低；大多數時間沒人掛單的商品照舊顯示 0，不進排行。掛單總數一律包含 0。集團聲望排行以最高買價計算，也就是馬上賣給收購者的價格，並在旁邊列出最低賣價供對照。

「日」仍是最新一輪。

## 每週／大更新的固定流程
**先看 Actions 摘要（不用開電腦建置）**：到 GitHub 的 Actions 分頁點最近一輪 Run WFM_Script，Summary 會列出最新快照時間、成功抓取比例、近 7 天每天的快照份數和待處理清單；有問題時頁面上方會有黃色警告。待處理清單是空的、也不需要改網站，就不必在本機建置。

**本機一鍵跑完**：`python scripts/weekly.py`（= `git pull --rebase` → `build_site.py` → 摘要與待處理清單），加 `--check` 會接著跑 `check_site.py`，加 `--new` 會接著跑 `check_new_items.py`。任何一步失敗就會停下並說是哪一步。

1. **遊戲大更新後**：`python scripts/check_new_items.py [公告名單.txt]`，列出市場網站上有、但 `manual/source_class.csv` 還沒分類的商品，補上標籤與入手方式。加 `--csv 新商品.csv` 會另外輸出 `source_class.csv` 格式的草稿列：商品名與標籤 (API 的 tags) 已填好，入手方式留空，確認後再貼進去 (草稿檔不要提交)。新賦能另外補 `manual/arcane_list.csv` (最高等級、稀有度)；新來源名稱補 `manual/src_names.csv`。
2. **商品入庫／出庫**：把 `source_class.csv` 裡該商品的入手方式 `出庫核桃` ⇄ `入庫核桃` 對調 (Prime 重生期間另加 `Prime重生`)。
3. **產生網站後、錄影前**：`python scripts/check_site.py`，逐頁檢查 console 錯誤、NaN、空表、超出畫面，截圖在 `check_shots/` 供目視確認。
4. 看 `site/待處理清單.txt` 是否為「沒有待處理項目」。

# Warframe Platinum Order Analysis


<p align="center"><b>Warframe 掛單白金分析 · Warframe Platinum Order Analysis</b></p>

<p align="center"><a href="#english">English</a> · <a href="#繁體中文">繁體中文</a> · <a href="#简体中文">简体中文</a></p>

## English

Every 12 hours it fetches all tradable items' buy and sell orders from [warframe.market](https://warframe.market) and turns them into a website you can open in your browser, to help you decide "what is worth farming this week and what sells best".

[![License: MIT](https://img.shields.io/github/license/Spines2517/Warframe-Platinum-Order-Analysis)](LICENSE) [![Update](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml/badge.svg)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml) [![Last commit](https://img.shields.io/github/last-commit/Spines2517/Warframe-Platinum-Order-Analysis)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/commits/main) ![Unofficial](https://img.shields.io/badge/Warframe-unofficial%20fan%20tool-52d6ea)

### 🚀 [Open the live site](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/)

![Cover](docs/img/cover-en-v2.jpg)
![Syndicate Standing page](docs/img/page-en-v2.jpg)

**Features**

- Auto-updated every 12 hours (8 AM and 8 PM Taiwan time); nothing to download or install.
- Buy orders, sell orders and spread in one view, with both rank 0 and max rank prices.
- Calculations built for farming: standing per plat, mod / endo conversion, storage container expected value, exchange profit per hour.
- Traditional / Simplified Chinese and English, and items can be searched in any of them.
- Reorderable pages and sub-pages and a pickable "This Week" list.
- Data comes only from warframe.market's public API, fetched below the official rate limit, and includes cross-platform (crossplay) orders.

> Author: Howard Lin / 小刺 Spines

---

### Disclaimer

- This is an **unofficial**, fan-made tool. It has **no affiliation, license or endorsement** from Digital Extremes Ltd. (DE) or warframe.market.
- Warframe and related names and images are trademarks or property of Digital Extremes Ltd. This project does not use DE or Warframe logos, images or game music.
- Price data comes from warframe.market's public API and is an **order snapshot**, for reference only: it is not guaranteed to be real-time, complete or correct, and is **not trading or investment advice**. Always check the game and warframe.market for actual prices.
- This project follows warframe.market's API rules: it fetches below the official limit (about 3 requests per second or less) and uses an identifiable User-Agent. The site only shows pre-fetched snapshots; visitors' browsers never send requests to warframe.market.
- Released under the [MIT License](LICENSE). Use at your own risk.

---

### How to use the site

#### Ways to open it

| Method | Description |
|---|---|
| **Click the URL (recommended)** | Open the live site above. It updates twice a day and needs no download or install. |
| Download the Actions artifact | In the GitHub **Actions** tab, open the latest successful **Run WFM_Script**, download `wfm-site` from **Artifacts** at the bottom, unzip it and open `index.html` (keep `data.js`, `history.js`, `prev.js` and `snaps` in the same folder). Kept for 14 days. |
| Build on your own computer | `git pull` for the latest snapshots, run `python scripts/build_site.py`, then open `site/index.html`. See [docs/usage.md](docs/usage.md). |

A desktop browser (Edge / Chrome) is recommended. The layout is designed for 1920×1080 and scales proportionally to the window.

#### Basic controls

<details><summary>Controls table (click to open)</summary>

| Feature | How to use |
|---|---|
| **Change page** | Move the mouse to the **far left** of the screen (small gold arrow) and the menu slides out; click a page name. |
| **Next / previous page** | Small blue arrows sit at the **bottom centre** (next page, skipping hidden pages; on the last page it returns to the cover) and the **top centre** (previous page; on the cover it goes to the last page). They grow when the mouse gets there; click to turn the page. |
| **Search** | The search box at the top accepts Traditional, Simplified or English item names. |
| **Min buy / min sell orders** | Show only items with at least this many buy / sell orders, to filter out things nobody buys or sells. |
| **Min Expected Value** | The number box next to the title of tables with expected values (Stashes, Mission Rewards, Enemy Drops, arcane packs). Rows whose four expected values are all below it are hidden, as are rows with no expected value; 0 shows everything. Each table remembers its own number. |
| **Week / Day** | Switch between the "last week's median" and "latest day" prices. The weekly price is a median of the past 7 days in which newer days count more (the weight halves every 3 days). Weekly prices are steadier; daily prices follow short-term moves. On pages with tabs (Standing, Mod/Endo, Exchange) the matching week / day tabs are shown; by default only week is shown, and lighting both shows all. |
| **Sort** | Click a column header to sort; click again to reverse. |
| **Language** | Move the mouse to the **right edge** (small gold arrow) to open Settings, then pick **繁 / 简 / EN**. In the mobile version, tap Settings. Item links also open warframe.market in that language. |
| **Font size** | Also in Settings: **A− / A+**, 80% to 140%. |
| **Mobile / desktop version** | One button switches between them, on every page: at the top right in both versions. Phones start in the mobile version; your choice is remembered on that device. In the mobile version, the page menu, previous, next and settings buttons always stay on screen. The page itself does not scroll, only the tabs and the table do; filters and pick lists are under Options, and pages with several tables show one at a time. To avoid sideways scrolling, the spread, trade opportunity and riven pages show key columns only; switch to desktop for all of them. |
| **Open an item on warframe.market** | Click an item name. On rankings based on buy or sell orders, and on buy or sell prices in tables, the link opens that side of the orders. On both riven pages, a weapon name opens its riven search (cheapest first); on Riven Stats, clicking a stat adds that positive or negative stat to the search. |
| **Hide a row** | Move the mouse to the far left of a table row and click the "×" that appears. On the price-change and Trade Opportunities pages, a hidden item disappears from every ranking on that page. |
| **Hide columns** | Click "Columns" next to a table title and untick what you do not want to see; "Show all columns" brings everything back. The name column always stays. Weekly and daily columns with the same name are hidden together. Each table remembers its own choice; the four per-weapon Riven Prices tabs share one, and so do the two tables shown side by side on Weekly/Daily Spread and Trade Opportunities. In the overview, tables with several lists hide a whole list. On mobile, open "Options" first. Tables with only one value column have no such button. |
| **Hidden-items panel** | Move the mouse to the **far right** of the screen. The panel slides out, lists all hidden items (restore them one by one), and holds the mouse-cursor picker, and backup export / import. |
| **Rank 0 / Max rank** | Prices for items not yet upgraded (rank 0) and fully upgraded (max rank). For relics, rank 0 = Intact and max rank = Radiant; for Ayatan sculptures, rank 0 = no stars and max rank = all stars socketed. Nightwave and Baro items have no rank; there it only means whether the item was upgraded after purchase. |

</details>


#### Page order, sub-pages and modes

- **Reorder pages**: **drag** page names in the left menu. The order is saved in your browser.
- **Page groups**: the menu is grouped into This week / Farming / Exchange / Rivens / Trading / Lookup. Pages can only be dragged within their own group.
- **Hide a page**: the "×" on the right of a menu entry. "Show all pages" at the bottom restores them at once. The mobile version has the "×" too; for tabs it is on the tab you are viewing.
- **Sub-pages**: the tabs at the top of a page (e.g. each Standing ranking), the blocks on Overview, the tabs on Trade Opportunities, and the gainers / losers on the price-change page can all be **dragged to reorder**, and show an "×" on hover to hide them. The buttons at the top of pick pages (This Week, Nightwave, Baro) can be hidden too. Once something is hidden, "Show all sub-pages of this page" appears at the bottom of the menu.
- **Reset everything**: "↺ Reset all pages and sub-pages" at the bottom of the menu restores page order and all hidden pages and sub-pages (your hidden rows, checklists and language are untouched).
- **Mouse cursor**: pick one of six site-styled cursors in the right panel. It replaces your native cursor on the page only, and its glow follows the "Cursor" slider.

> All of these settings live in **your own browser**; they return to default on another computer or after clearing browser data.

---

### Page guide

Every page has a circled **i** left of its title. Point at it (or tap it on mobile) to see how to read the page and which columns and prices matter for buyers and for sellers. What each page is for:

| Page | Purpose and how to read it |
|---|---|
| **Cover** | Shows this week's date range, the disclaimer and credit. The **User Guide** button opens a guide: basic operation first, then reading prices, filters, customizing and what each page does. |
| **This Week's Highlights** | Lists **all items**. Use "Pick Items" to tick what you want to talk about or track this week, then switch to "This Week" to see only your picks in the order you ticked them. "Paste List" lets you paste a long list of names at once (see below). Ticks are saved in the browser. "Author's picks" shows what the author picked for the week's video; past weeks can be selected from the menu next to it (also on Prime Resurgence, Nightwave and Baro Ki'Teer). |
| **New Items** | Items whose first data point is **no more than a week old** (just listed or just got orders); prices are usually unsettled. |
| **Overview** | The most important rankings (standing, plains resources, mod / endo, exchange, void dust…) side by side on one page. |
| **All Items** | First see how many items each source has, then look up how a single item is obtained, and compare buy / sell orders and spread to judge how well it sells. Type any text to find the sources containing it and pick one; use "Columns" to temporarily hide columns. "Search tags" takes several tags or sources and can exclude them too; click a small box in the table to add it. |
| **Syndicate Standing** | Standing items for each syndicate. "Standing per Plat" = standing spent to get 1 platinum, **smaller is better**. Has rank 0 / max rank rankings and the best item per source. |
| **Mods For Dissolution** | Mods / Arcanes converted to endo. "Endo per plat" is for **buyers** (endo gained per 1 plat spent, matching the highest buy price); "endo invested per plat" is for **sellers** (endo to invest in upgrading to earn 1 plat, matching the lowest sell price). Daily / weekly, max-rank-only and other tables, plus an endo conversion table. |
| **Plains Resources** | Mining and fishing on the plains (Earth, Venus, Deimos), Orb Vallis fishing, conservation and other resource prices. Only high-priced items with many buy orders actually sell. |
| **Storage Containers** | Drop chances, buy / sell prices and expected value for each storage container. Expected value = average platinum you can sell per opening. |
| **Mission Rewards** | Rewards from missions, rotations, bounties and Invasions: official drop chance (blank where it is not fixed, such as bounties), buy / sell prices and expected value per reward (excluding endo, credits and relics). |
| **Riven Prices** | Official weekly riven trade medians (published by Digital Extremes), unrolled and rolled, compared with 1 to N weeks ago (default 4); tabs for popular, rising, falling and gaining popularity, plus By Weapon Type: what all rivens of a type (rifle, melee, pistol...) sell for, veiled, unrolled and rolled. Each weapon has a small trend line; filter by weapon type and set your own change and rolled-price limits for the rising and falling tabs. |
| **Riven Stats** | For each weapon, the share of riven listings on warframe.market carrying each stat, counted once a week. Positive (green cells) and negative (red cells) stats are counted apart; the colours can be changed in Settings; choose how many to show (default 5 each). Only weapons with at least 1,000 listings are shown by default; lower "Min listings" to see more. A plain count, not a rating. |
| **Exchange** | "Price per exchange" and "price per hour" rankings for exchange items; higher earns more. Weekly and daily baselines. |
| **Vosfor Packs** | Expected value of Vosfor packs and platinum value per exchange. |
| **Nightwave** | Nightwave credits items. Use Pick mode to estimate the total cost of "what to buy this season"; columns include "plat per credit". Ticks are saved in your browser; click "Clear" when the rotation changes. |
| **Baro Ki'Teer** | Baro Ki'Teer's items; columns include "plat per ducat" and "Last brought" (date of the latest visit with that item and days since; TennoCon specials not counted; from the author's lists and the [Warframe Wiki](https://wiki.warframe.com/w/Baro_Ki%27Teer)). Tick items to estimate total cost. Ticks are saved in your browser; click "Clear" when the rotation changes. |
| **Weekly/Daily Spread** | Compares today with N days ago (or the median of the previous N days) to find big movers, with small trend charts. |
| **Trade Opportunities** | Advanced: upgrade-profit, supply-demand imbalance, flip-profit, price-range position and stability rankings. For reference only; **re-check buy / sell orders before you trade**. |
| **Snapshots** | Every item from each crawl, exactly as listed at that moment. Opens on the latest; pick an earlier one from the list: no medians, no cleanup. Extreme joke prices are included; 0 means no orders. |

#### How to use "Paste List"

On This Week's Highlights, Nightwave or Baro Ki'Teer, click "Paste List" and paste item names:

- Separators: **new lines, commas, periods, enumeration commas, semicolons**, in Chinese or English punctuation.
- Names must match the site's names; Traditional, Simplified and English names are all recognised.
- Click "Apply and show list" to tick every item in the list; names that can't be found are listed for you to check.
- One name per line is safest (some names may contain a period).

---

### FAQ

**Why do prices differ from the game?**
The site shows an **order snapshot** fetched every 12 hours; weekly prices are last week's median, not live trade prices. For actual trading, check the game and warframe.market.

**Why does an item have no source, or an odd name?**
Sources and multilingual names live in hand-maintained tables (`manual/`), and new items may not be filled in yet. Please report it with an Issue template, or edit the table on GitHub and submit the change.

**Why do some items have no price?**
Items with no buy or sell orders, or too little data after just being listed, show blank or 0. Use "min buy / min sell orders" to filter them out.

**Do my settings follow me?**
Page order, hidden items, ticked lists, language and cursor are stored in your own browser, so they reset on another computer or after clearing data. Use backup export / import in the right panel to move them.

### How the project works

```
GitHub Actions (runs automatically every 12 hours)
 ├─ WFM_Searcher.py        fetch orders for all tradable items on warframe.market, save as data/snapshots/*.json.gz
 ├─ WFM_Rivens.py          official weekly riven trade medians → data/riven/
 ├─ WFM_RivenStats.py      how often each stat appears on riven listings, once a week → data/riven/stats.json
 ├─ scripts/build_site.py  snapshots + hand-kept tables in manual/ → site/data.js, site/history.js
 ├─ Deploy to GitHub Pages the live site updates automatically
 └─ Commit the new snapshot back to the repository
```

- Folders: `data/snapshots/` holds the raw snapshots; `legacy/` holds historical prices exported from the spreadsheet before 2026-12-07; `manual/` holds hand-maintained lookup tables (item sources, standing, endo conversion, exchange, language table, all CSV and editable right on GitHub); `scripts/` holds build and check scripts.
- Item names and source names always follow `manual/lang_table.csv` and `manual/src_names.csv`; nothing is auto-translated at build time. New items missing from the tables are listed in `待處理清單.txt`.
- For the format of the hand-kept tables, the routine after big game updates and building on your own computer, see **[docs/usage.md](docs/usage.md)**.

### Progress

- [x] Import the API from WFM, parse and filter all tradable items.
- [x] Highest buyer bids and lowest seller asks, rank 0 / max rank prices for mods and arcanes.
- [x] Keep a snapshot every run to track price movement and history.
- [x] Generate the website directly, with no Google Sheets dependency (2026/12).
- [x] Website: multi-page market analysis, Traditional / Simplified / English switching, custom page order and hiding.
- [x] Public URL through GitHub Pages.
- [ ] Keep filling in sources and language entries for new items.
- [ ] Improve pages and calculations based on feedback.

An early version presented the data in a Google Sheet; the sample sheet is still here (updated by hand by the author, irregularly):
https://docs.google.com/spreadsheets/d/1TZPekd6nKtRvn-XKJZZuaH5CjNNGzfw1nH9nnqYwtzo/edit?usp=sharing

### Contributing

- **Report a problem**: open an **Issue** and pick a template (wrong item data, bug, feature request).
- **Fix the tables**: the CSVs in `manual/` can be edited right on GitHub; submit a Pull Request. Item and source names must follow `manual/lang_table.csv` and `manual/src_names.csv`; please don't translate them yourself.
- **Security issues**: see [SECURITY.md](SECURITY.md) and report privately.

### Acknowledgements

Data comes from the public API of [warframe.market](https://warframe.market). Warframe is a trademark of Digital Extremes Ltd.; this project is not affiliated with it.

### License

[MIT License](LICENSE) © 2026 小刺 Spines (Howard Lin)

---

## 繁體中文

每 12 小時自動抓取 [warframe.market](https://warframe.market) 所有可交易商品的買賣掛單，整理成可以直接在瀏覽器查看的網站，幫你判斷「這週什麼最值得刷、什麼最好賣」。

[![License: MIT](https://img.shields.io/github/license/Spines2517/Warframe-Platinum-Order-Analysis)](LICENSE) [![Update](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml/badge.svg)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml) [![Last commit](https://img.shields.io/github/last-commit/Spines2517/Warframe-Platinum-Order-Analysis)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/commits/main) ![Unofficial](https://img.shields.io/badge/Warframe-unofficial%20fan%20tool-52d6ea)

### 🚀 [打開線上網站](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/)

![封面](docs/img/cover-tc-v2.jpg)
![集團聲望頁面](docs/img/page-tc-v2.jpg)

**特色**

- 每 12 小時自動更新（台灣時間早上 8 點、晚上 8 點），不用下載或安裝。
- 買單、賣單、價差一次看，並提供 0 等／滿等兩種價格。
- 針對刷取玩法的換算：每白金聲望、豆卡（endo）換算、儲藏箱期望值、兌換每小時收益。
- 繁體／簡體／英文切換，商品可用任一語言搜尋。
- 可自訂頁面與小頁面順序、挑選「本週重點」。
- 資料只來自 warframe.market 公開 API，抓取頻率低於官方上限，並包含可跨平台交易的掛單。

> 作者：Howard Lin ／ 小刺 Spines

---

### 免責聲明

- 本專案為玩家自製的**非官方**工具，與 Digital Extremes Ltd.（DE）及 warframe.market **沒有任何隸屬、授權或背書關係**。
- Warframe 及相關名稱、圖像為 Digital Extremes Ltd. 的商標或財產。本專案不使用 DE 或 Warframe 的標誌、圖像與遊戲音樂。
- 價格資料取自 warframe.market 的公開 API，是**掛單快照**，僅供參考：不保證即時、完整或正確，也**不構成任何交易或投資建議**。實際行情請以遊戲內與 warframe.market 為準。
- 本專案遵守 warframe.market 的 API 使用規則：抓取頻率低於官方上限（約每秒 3 次以內），並使用可辨識的 User-Agent。網站只展示已抓好的快照，訪客的瀏覽器不會直接向 warframe.market 發出請求。
- 本專案以 [MIT 授權](LICENSE) 釋出，使用風險由使用者自行承擔。

---

### 怎麼使用網站

#### 開啟方式

| 方式 | 說明 |
|---|---|
| **直接點網址（推薦）** | 打開上方的線上網站網址即可，每天兩次自動更新，不需要下載或安裝任何東西。 |
| 下載 Actions 產物 | 到 GitHub 的 **Actions** 分頁，點最新一次成功的 **Run WFM_Script**，在最下面的 **Artifacts** 下載 `wfm-site` 解壓縮後打開 `index.html`（`data.js`、`history.js`、`prev.js`、`snaps` 要放在同一個資料夾）。保留 14 天。 |
| 在自己的電腦建置 | `git pull` 取得最新快照後執行 `python scripts/build_site.py`，再開啟 `site/index.html`。詳見 [docs/usage.md](docs/usage.md)。 |

建議使用電腦版瀏覽器（Edge／Chrome）。畫面以 1920×1080 為基準，會依視窗大小等比縮放。

#### 基本操作

<details><summary>基本操作表（點開）</summary>

| 功能 | 怎麼用 |
|---|---|
| **換頁** | 滑鼠移到畫面**最左邊**（金色小箭頭），選單會滑出來，點頁名切換。 |
| **下一頁／上一頁** | 畫面**正下方中間**有藍色小箭頭，滑鼠移過去會變大，點一下到下一頁（略過已隱藏的頁面，最後一頁會回到封面）；**正上方中間**的箭頭回上一頁（封面會到最後一頁）。 |
| **搜尋** | 上方搜尋框，可以輸入繁體、簡體或英文商品名。 |
| **最少買單／最少賣單** | 只顯示買單數、賣單數達到門檻的商品，用來濾掉沒人買、賣不掉的東西。 |
| **最低期望值** | 有期望值的表（儲藏箱、任務獎勵、敵人掉落、虛空塵）標題旁的數字框。週、日的 0 等和滿等四項都低於這個數字的列不顯示，沒有期望值的列也不顯示；設 0 就全部顯示。每張表分開記。 |
| **週／日** | 切換顯示「上週中位數」和「最新一天」的價格。週價是近 7 天的中位數，越近期的價格份量越重（每往前 3 天減半）。週價較穩，日價反應短期行情。有分頁的頁面（集團聲望、豆卡、兌換）會依此顯示對應的週／日分頁，預設只顯示週；兩個都按亮就全部顯示。 |
| **比較** | 在週、日旁邊，按亮後直接在原本的表格標出和上週的差別：數字左邊的小字是漲跌，排行會寫名次與升降（「#6 ▲4」是第 6 名，比上週進步 4 名），並標出新進榜（「增」）和掉出（「減」）的商品；「減」的列寫的是現在的數字，沒有人掛單就是 0。表格標題列的「增」「減」可以只看那幾項。紫卡行情也有這個按鈕，預設開著，和幾週前比可以自己選，價格寫漲跌幅、排名寫升降幾名。週/日價差比較本來就在比較，所以沒有這個按鈕；紫卡詞條和快照紀錄沒有上週可比。 |
| **排序** | 點欄位標題排序，再點一次反向。 |
| **語言** | 滑鼠移到畫面**最右邊**（金色小箭頭），在「設定」裡切換 **繁／简／EN**；手機版按下方的「設定」。商品連結也會開對應語言的 warframe.market。 |
| **字體大小** | 同樣在「設定」，**A−／A+**，80% 到 140%。 |
| **手機版／電腦版** | 每一頁都有同一個切換按鈕：在畫面右上角，兩種版本都一樣。手機第一次開會自動用手機版，之後記住你選的（只記在這台裝置）。手機版的頁面選單、上一頁、下一頁、設定都固定在畫面上，不會隱藏；整個畫面不會滑動，只有分頁列和表格可以滑，篩選和清單按「選項」展開，有好幾張表的頁面一次看一張；為了不用左右滑，價差比較、交易機會榜和紫卡兩頁只列重點欄位，要看全部欄位請切到電腦版。 |
| **打開 warframe.market 商品頁** | 點商品名。只看買單或賣單的排行，以及表格裡的買價、賣價，會直接開在那一邊的掛單。紫卡兩頁點武器名會開該武器的紫卡搜尋（便宜的排前面）；紫卡詞條頁點詞條，會再加上那個正面或負面詞條當條件。 |
| **隱藏商品列** | 滑鼠移到表格某一列最左邊，會出現「×」，點了就隱藏該列。在價差比較和交易機會榜隱藏的商品，該頁所有排行都不會再列。 |
| **隱藏欄位** | 按表格標題旁的「欄位」，取消勾選不想看的欄；按「顯示全部欄位」就全部恢復。名稱欄固定顯示，週、日的同名欄位會一起隱藏。每張表分開記；紫卡行情依武器列的四個分頁共用一份設定，價差比較和交易機會榜左右兩張表也共用。概覽裡並排好幾組清單的表，是整組隱藏。手機版先按「選項」。只有一欄數字的表沒有這個按鈕。 |
| **設定面板** | 滑鼠移到畫面**最右邊**，面板滑出，最上面是語言和字體大小，接著列出所有隱藏的項目，可逐筆還原，下方有滑鼠圖示選擇與備份匯出／匯入。 |
| **0等／滿等** | 商品尚未升級（0 等）與升到最高等（滿等）的兩種價格。遺物的 0 等是完整、滿等是光輝；阿耶檀識塑像的 0 等是不鑲星、滿等是全部鑲滿。電波幣、Baro 的商品沒有等級，0 等／滿等只代表買來後有沒有升級。 |

</details>


#### 頁面順序、小頁面與模式

- **頁面分類**：選單依「本週／刷取／兌換／紫卡／倒賣／查詢」分組。
- **調整頁面順序**：在左邊選單裡直接**拖曳**頁名即可，順序會記在你的瀏覽器裡。拖曳只能在同一類裡換位置。
- **隱藏頁面**：選單項目右邊的「×」。最下方的「顯示全部頁面」可以一次復原。手機版也有「×」。
- **小頁面**：頁面上方的分頁（例如集團聲望的各個排行）、概覽的各個區塊、交易機會榜的分頁、價差比較的漲幅／跌幅榜，都可以**拖曳換位置**。要隱藏或復原，點上方列右側的「小頁面 ▾」（每一頁都在同一個位置），取消勾選就隱藏，勾回來就出現。挑選頁（本週重點、午夜電波、虛空商人）的按鈕也在這裡隱藏。
- **還原預設**：頁面的順序和隱藏在選單最下方還原；小頁面的順序和隱藏在「小頁面 ▾」裡，可以選「此頁還原預設」或「每一頁都還原預設」（不會動你的隱藏列、勾選清單與語言設定）。

- **滑鼠圖示**：右側面板可選 6 款網站風格的滑鼠，只在網頁內取代原生滑鼠，背光跟「滑鼠」滑桿連動。

> 以上設定都存在**你自己的瀏覽器**，不同電腦或清除瀏覽器資料後會回到預設。

---

### 各頁面說明

每個頁面標題左邊都有一個圓圈 **i**：電腦版滑鼠移上去、手機版點一下，就會說明這一頁怎麼看，以及買家和賣家各該看哪一欄、哪個價格。以下是各頁的用途：

| 頁面 | 用途與看法 |
|---|---|
| **封面** | 顯示本週日期範圍，以及免責聲明與署名。中間的「**使用指南**」按鈕會打開說明，第一頁是基本操作，後面是看懂價格、週價的算式、篩選、整理畫面和各頁用途。電腦版在任何一頁點左上角的放大鏡，都會回到封面。 |
| **本週重點** | 列出**全部商品**，用「挑選模式」勾選這週想講／想追蹤的商品，再切到「本週清單」只看你挑的，並依你勾選的順序排列。可用「貼上名單」一次貼上一長串商品名（見下）。勾選會保存在瀏覽器。「作者清單」可看作者這週影片選了哪些商品，旁邊的選單可切換到過去幾週（Prime重生、午夜電波、虛空商人也有）。 |
| **新商品** | 第一筆資料距今**不超過一週**的商品（剛上架或剛有人掛單），價格通常還不穩定。 |
| **Prime重生** | 入庫、出庫核桃與 Prime 戰甲、武器（含一套與各部件），欄位同新商品，可用「挑選模式」勾出本期要看的，切到「本期清單」只看你挑的。位置在虛空塵與午夜電波之間。 |
| **概覽** | 把聲望、平原資源、豆卡、兌換、虛空塵等最重要的排行並排放在一頁，一頁看完。 |
| **商品總覽** | 先看每種入手方式有多少商品，再查單一商品怎麼取得，對照買賣單數與價差判斷好不好賣。輸入文字就能找到含有該字的入手方式再點選，並可用「欄位」暫時隱藏不看的欄。「搜尋標籤」可以加多個標籤或入手方式，也可以排除；點表格裡的小方框就會加進去。 |
| **集團聲望** | 各集團聲望商品。「每白金/聲望」＝換到 1 白金要花多少聲望，**越小越划算**。有 0 等／滿等排行與各入手方式最佳項。 |
| **豆卡** | MOD／賦能與核心（endo）的換算。「每白金換豆子」給**買家**看（每花 1 白金可換到多少豆子，按最低賣價買）；「每白金投入豆子」給**賣家**看（賺 1 白金需先投入多少豆子升級，按最高買價賣）。分每日／每週、僅十等等多種表，另有核心換算表。 |
| **平原資源** | 各平原（地球、金星、火衛二）的挖礦與捕魚、渡域捕魚，以及保育活動等資源行情。價格高且買單多的，才賣得掉。 |
| **儲藏箱** | 各儲藏箱的抽取機率、買賣價與期望值。期望值＝開一次平均能賣到的白金。 |
| **任務獎勵** | 各種任務、輪次、賞金與入侵的獎勵：官方掉落機率（賞金等機率不固定的留空）、買賣價與期望值。期望值＝拿到一次該輪獎勵平均能賣到的白金，未計入核心、信用點與遺物。 |
| **敵人掉落** | 分成一般敵人與特殊敵人（頭目等）：打倒一隻的掉落機率、掉落的敵人、買賣價與期望值。同一商品有多種敵人會掉時列出機率最高的那種，查不到機率的留空。 |
| **紫卡行情** | 官方每週公布的紫卡成交中位數，分未洗與已洗，和 1～N 週前比（預設 4 週）；分頁有熱門武器、已洗漲價、已洗跌價、熱度上升，以及「各類開出價」：把同一類（步槍、近戰、手槍等）所有武器合在一起，看未開、未洗和已洗的紫卡大概值多少。每把武器有走勢小圖；可依武器類型篩選，漲跌榜的漲跌幅與已洗價門檻可以自己調。 |
| **紫卡詞條** | 每把武器在市場網站的紫卡掛單上，各種詞條出現的比例，每週統計一次；正面（綠底）、負面（紅底）分開算，顏色可在「設定」改，各自選要顯示幾項（預設 5）。預設只列掛單數至少 1000 的武器，「最少掛單」可以調低。只是統計，不代表好壞。 |
| **兌換** | 各種兌換商品的「價格/兌換」與「價格/每小時」排行，越高越賺；有週與日兩種基準。 |
| **虛空塵** | 賦能組合包（Vosfor Packs）的期望值與每兌換數的白金價值。 |
| **午夜電波** | 電波幣商品。可用挑選模式算出「這一期要換的東西」的預估總花費，欄位含「白金/每電波幣」。勾選會保存在瀏覽器，換期時按「清空本期」。 |
| **虛空商人** | Baro Ki'Teer 的商品，欄位含「白金/每杜卡德金幣」與「上次帶來」（最近一次帶來的日期與距今天數，不含 TennoCon 特別場；資料來自作者清單與 [Warframe WIKI](https://wiki.warframe.com/w/Baro_Ki%27Teer)），可勾選並預估總花費。勾選會保存在瀏覽器，換期時按「清空本期」。 |
| **週/日價差比較** | 比較今天與 N 天前（或前 N 天中位數）的價格，找漲跌特別大的商品，並附走勢小圖。 |
| **交易機會榜** | 進階：升級利潤榜、供需失衡榜、轉手利潤榜、價格區間位置、穩定度榜。數字僅供參考，**下單前請再核對買賣單數**。 |
| **快照紀錄** | 每一次抓到的全部商品，直接列出當時的掛單。預設是最新一次，可以從清單選更早的紀錄；沒有取中位數也沒有整理，所以會看到亂掛的極端價格；0 代表沒有掛單。 |

#### 「貼上名單」怎麼用

在本週重點、Prime重生、午夜電波、虛空商人點「貼上名單」，把商品名貼進去：

- 分隔方式：**換行、逗號、句號、頓號、分號**都可以，中英文符號皆可。
- 商品名要和網站上的名稱一致，繁體、簡體、英文名都認得。
- 按「套用並顯示清單」就會把名單裡的商品全部勾選，找不到的名稱會列出讓你檢查。
- 每行一個名稱最保險（有些名稱可能含句號）。

---

### 常見問題

**價格為什麼和遊戲內不一樣？**
網站顯示的是每 12 小時抓一次的**掛單快照**，週價是上週的中位數，不是即時成交價。實際交易請以遊戲內與 warframe.market 為準。

**某個商品為什麼沒有入手方式或名稱怪怪的？**
入手方式與多語言名稱是人工維護的對照表（`manual/`），新商品可能還沒補上。歡迎用 Issue 範本回報，或直接在 GitHub 上編輯對照表送出修改。

**為什麼有些商品沒有價格？**
沒有買單或賣單、或剛上架資料太少的商品，會顯示空白或 0。可以用「最少買單／最少賣單」把這類商品濾掉。

**設定會跟著我走嗎？**
頁面順序、隱藏項目、勾選清單、語言和滑鼠圖示都存在你自己的瀏覽器，換電腦或清除資料就會回到預設。可以用右側面板的備份匯出／匯入搬移。備份內容：隱藏的項目、隱藏的欄位、隱藏的頁面與小頁面、頁面順序、勾選的名單、最少買賣單與最低值、週日開關、封面設定（不含語言和滑鼠圖示）。

### 專案如何運作

```
GitHub Actions（每 12 小時自動執行）
 ├─ WFM_Searcher.py        抓 warframe.market 所有可交易商品的掛單，存成 data/snapshots/*.json.gz
 ├─ WFM_Rivens.py          官方每週公布的紫卡成交 → data/riven/
 ├─ WFM_RivenStats.py      每週統計一次紫卡掛單的詞條占比 → data/riven/stats.json
 ├─ scripts/build_site.py  快照 + manual/ 的手動表 → site/data.js、site/history.js
 ├─ 發布到 GitHub Pages     線上網站自動更新
 └─ 把新快照提交回倉庫
```

- 資料夾：`data/snapshots/` 是原始快照；`legacy/` 是 2026-12-07 以前從試算表匯出的歷史價格；`manual/` 是需要人工維護的對照表（商品入手方式、聲望、豆卡換算、兌換、語言對照等，皆為 CSV，可直接在 GitHub 網頁上編輯）；`scripts/` 是建置與檢查腳本。
- 商品名稱、入手方式名稱一律依 `manual/lang_table.csv` 與 `manual/src_names.csv`，建置時不自動翻譯。表上沒有的新商品會列在 `待處理清單.txt`。
- 手動維護表的格式、遊戲大更新後的固定流程、在自己電腦上建置，請看 **[docs/usage.md](docs/usage.md)**。

### 開發進度

- [x] 自 WFM 匯入 API 並解析、篩選所有可交易商品。
- [x] 買家最高出價、賣家最低出價，MOD 與賦能的 0 級／滿級價格。
- [x] 每次抓取都留下快照，追蹤價格浮動與歷史。
- [x] 不依賴 Google 試算表，直接產生網站（2026/12）。
- [x] 網站：多頁面行情分析、繁／簡／英切換、可自訂頁面順序與隱藏。
- [x] 透過 GitHub Pages 提供公開網址。
- [ ] 持續補齊新商品的入手方式與語言對照。
- [ ] 依使用者回饋改進頁面與計算方式。

早期版本曾以 Google 試算表呈現資料，範例試算表仍保留在這裡（由作者手動更新，不定期）：
https://docs.google.com/spreadsheets/d/1TZPekd6nKtRvn-XKJZZuaH5CjNNGzfw1nH9nnqYwtzo/edit?usp=sharing

### 如何貢獻

- **回報錯誤**：到 **Issues** 選範本（商品資料有誤、程式錯誤、功能建議）。
- **補對照表**：`manual/` 裡的 CSV 可以直接在 GitHub 網頁編輯，改完送出 Pull Request。商品與入手方式名稱請依 `manual/lang_table.csv`、`manual/src_names.csv`，不要自行翻譯。
- **安全性問題**：請見 [SECURITY.md](SECURITY.md)，請私下回報。

### 致謝

資料來自 [warframe.market](https://warframe.market) 的公開 API。Warframe 為 Digital Extremes Ltd. 的商標，本專案與其無隸屬關係。

### 授權

[MIT License](LICENSE) © 2026 小刺 Spines（Howard Lin）

---

## 简体中文

每 12 小时自动抓取 [warframe.market](https://warframe.market) 所有可交易商品的买卖挂单，整理成可以直接在浏览器查看的网站，帮你判断「这周什么最值得刷、什么最好卖」。

[![License: MIT](https://img.shields.io/github/license/Spines2517/Warframe-Platinum-Order-Analysis)](LICENSE) [![Update](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml/badge.svg)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml) [![Last commit](https://img.shields.io/github/last-commit/Spines2517/Warframe-Platinum-Order-Analysis)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/commits/main) ![Unofficial](https://img.shields.io/badge/Warframe-unofficial%20fan%20tool-52d6ea)

### 🚀 [打开线上网站](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/)

![封面](docs/img/cover-sc-v2.jpg)
![集团声望页面](docs/img/page-sc-v2.jpg)

**特色**

- 每 12 小时自动更新（台湾时间早上 8 点、晚上 8 点），不用下载或安装。
- 买单、卖单、价差一次看，并提供 0 等／满等两种价格。
- 针对刷取玩法的换算：每白金声望、豆卡（endo）换算、储藏箱期望值、兑换每小时收益。
- 繁体／简体／英文切换，商品可用任一语言搜寻。
- 可自订页面与小页面顺序、挑选「本周重点」。
- 资料只来自 warframe.market 公开 API，抓取频率低于官方上限，并包含可跨平台交易的挂单。

> 作者：Howard Lin ／ 小刺 Spines

---

### 免责声明

- 本专案为玩家自制的**非官方**工具，与 Digital Extremes Ltd.（DE）及 warframe.market **没有任何隶属、授权或背书关系**。
- Warframe 及相关名称、图像为 Digital Extremes Ltd. 的商标或财产。本专案不使用 DE 或 Warframe 的标志、图像与游戏音乐。
- 价格资料取自 warframe.market 的公开 API，是**挂单快照**，仅供参考：不保证即时、完整或正确，也**不构成任何交易或投资建议**。实际行情请以游戏内与 warframe.market 为准。
- 本专案遵守 warframe.market 的 API 使用规则：抓取频率低于官方上限（约每秒 3 次以内），并使用可辨识的 User-Agent。网站只展示已抓好的快照，访客的浏览器不会直接向 warframe.market 发出请求。
- 本专案以 [MIT 授权](LICENSE) 释出，使用风险由使用者自行承担。

---

### 怎么使用网站

#### 开启方式

| 方式 | 说明 |
|---|---|
| **直接点网址（推荐）** | 打开上方的线上网站网址即可，每天两次自动更新，不需要下载或安装任何东西。 |
| 下载 Actions 产物 | 到 GitHub 的 **Actions** 分页，点最新一次成功的 **Run WFM_Script**，在最下面的 **Artifacts** 下载 `wfm-site` 解压缩后打开 `index.html`（`data.js`、`history.js`、`prev.js`、`snaps` 要放在同一个资料夹）。保留 14 天。 |
| 在自己的电脑建置 | `git pull` 取得最新快照后执行 `python scripts/build_site.py`，再开启 `site/index.html`。详见 [docs/usage.md](docs/usage.md)。 |

建议使用电脑版浏览器（Edge／Chrome）。画面以 1920×1080 为基准，会依视窗大小等比缩放。

#### 基本操作

<details><summary>基本操作表（点开）</summary>

| 功能 | 怎么用 |
|---|---|
| **换页** | 滑鼠移到画面**最左边**（金色小箭头），选单会滑出来，点页名切换。 |
| **下一页／上一页** | 画面**正下方中间**有蓝色小箭头，滑鼠移过去会变大，点一下到下一页（略过已隐藏的页面，最后一页会回到封面）；**正上方中间**的箭头回上一页（封面会到最后一页）。 |
| **搜寻** | 上方搜寻框，可以输入繁体、简体或英文商品名。 |
| **最少买单／最少卖单** | 只显示买单数、卖单数达到门槛的商品，用来滤掉没人买、卖不掉的东西。 |
| **最低期望值** | 有期望值的表（储藏箱、任务奖励、敌人掉落、虚空尘）标题旁的数字框。周、日的 0 级和满级四项都低于这个数字的列不显示，没有期望值的列也不显示；设 0 就全部显示。每张表分开记。 |
| **周／日** | 切换显示「上周中位数」和「最新一天」的价格。周价是近 7 天的中位数，越近期的价格份量越重（每往前 3 天减半）。周价较稳，日价反应短期行情。有分页的页面（集团声望、豆卡、兑换）会依此显示对应的周／日分页，预设只显示周；两个都按亮就全部显示。 |
| **比较** | 在周、日旁边，按亮后直接在原本的表格标出和上周的差别：数字左边的小字是涨跌，排行会写名次与升降（「#6 ▲4」是第 6 名，比上周进步 4 名），并标出新进榜（「增」）和掉出（「减」）的商品；「减」的列写的是现在的数字，没有人挂单就是 0。表格标题列的「增」「减」可以只看那几项。紫卡行情也有这个按钮，默认开着，和几周前比可以自己选，价格写涨跌幅、排名写升降几名。周/日价差比较本来就在比较，所以没有这个按钮；紫卡词条和快照记录没有上周可比。 |
| **排序** | 点栏位标题排序，再点一次反向。 |
| **语言** | 滑鼠移到画面**最右边**（金色小箭头），在「设定」里切换 **繁／简／EN**；手机版按下方的「设定」。商品链接也会开对应语言的 warframe.market。 |
| **字体大小** | 同样在「设定」，**A−／A+**，80% 到 140%。 |
| **手机版／电脑版** | 每一页都有同一个切换按钮：在画面右上角，两种版本都一样。手机第一次开会自动用手机版，之后记住你选的（只记在这台装置）。手机版的页面选单、上一页、下一页、设定都固定在画面上，不会隐藏；整个画面不会滑动，只有分页列和表格可以滑，筛选和清单按「选项」展开，有好几张表的页面一次看一张；为了不用左右滑，价差比较、交易机会榜和紫卡两页只列重点栏位，要看全部栏位请切到电脑版。 |
| **打开 warframe.market 商品页** | 点商品名。只看买单或卖单的排行，以及表格里的买价、卖价，会直接开在那一边的挂单。紫卡两页点武器名会打开该武器的紫卡搜索（便宜的排前面）；紫卡词条页点词条，会再加上那个正面或负面词条当条件。 |
| **隐藏商品列** | 滑鼠移到表格某一列最左边，会出现「×」，点了就隐藏该列。在价差比较和交易机会榜隐藏的商品，该页所有排行都不会再列。 |
| **隐藏栏位** | 按表格标题旁的「栏位」，取消勾选不想看的栏；按「显示全部栏位」就全部恢复。名称栏固定显示，周、日的同名栏位会一起隐藏。每张表分开记；紫卡行情依武器列的四个分页共用一份设定，价差比较和交易机会榜左右两张表也共用。概览里并排好几组清单的表，是整组隐藏。手机版先按「选项」。只有一栏数字的表没有这个按钮。 |
| **设定面板** | 滑鼠移到画面**最右边**，面板滑出，最上面是语言和字体大小，接着列出所有隐藏的项目，可逐笔还原，下方有滑鼠图示选择与备份汇出／汇入。 |
| **0等／满等** | 商品尚未升级（0 等）与升到最高等（满等）的两种价格。遗物的 0 等是完整、满等是光辉；阿耶檀识塑像的 0 等是不镶星、满等是全部镶满。电波币、Baro 的商品没有等级，0 等／满等只代表买来后有没有升级。 |

</details>


#### 页面顺序、小页面与模式

- **页面分类**：选单依「本周／刷取／兑换／紫卡／倒卖／查询」分组。
- **调整页面顺序**：在左边选单里直接**拖曳**页名即可，顺序会记在你的浏览器里。拖曳只能在同一类里换位置。
- **隐藏页面**：选单项目右边的「×」。最下方的「显示全部页面」可以一次复原。手机版也有「×」；分页的「×」在目前选到的那个分页上。
- **小页面**：页面上方的分页（例如集团声望的各个排行）、概览的各个区块、交易机会榜的分页、价差比较的涨幅／跌幅榜，都可以**拖曳换位置**，滑鼠移上去会出现「×」可以隐藏。挑选页（本周重点、午夜电波、虚空商人）上方的按钮也可以隐藏。隐藏后选单最下方会出现「显示此页全部小页面」。
- **全部还原预设**：选单最下方的「↺ 全部页面与小页面还原预设」，一次把页面顺序、隐藏的页面与小页面都还原（不会动你的隐藏列、勾选清单与语言设定）。

- **滑鼠图示**：右侧面板可选 6 款网站风格的滑鼠，只在网页内取代原生滑鼠，背光跟「滑鼠」滑杆连动。

> 以上设定都存在**你自己的浏览器**，不同电脑或清除浏览器资料后会回到预设。

---

### 各页面说明

每个页面标题左边都有一个圆圈 **i**：电脑版鼠标移上去、手机版点一下，就会说明这一页怎么看，以及买家和卖家各该看哪一栏、哪个价格。以下是各页的用途：

| 页面 | 用途与看法 |
|---|---|
| **封面** | 显示本周日期范围，以及免责声明与署名。中间的「**使用指南**」按钮会打开说明，第一页是基本操作，后面是看懂价格、周价的算式、筛选、整理画面和各页用途。电脑版在任何一页点左上角的放大镜，都会回到封面。 |
| **本周重点** | 列出**全部商品**，用「挑选模式」勾选这周想讲／想追踪的商品，再切到「本周清单」只看你挑的，并依你勾选的顺序排列。可用「贴上名单」一次贴上一长串商品名（见下）。勾选会保存在浏览器。「作者清单」可看作者这周影片选了哪些商品，旁边的选单可切换到过去几周（Prime重生、午夜电波、虚空商人也有）。 |
| **新商品** | 第一笔资料距今**不超过一周**的商品（刚上架或刚有人挂单），价格通常还不稳定。 |
| **Prime重生** | 入库、出库核桃与 Prime 战甲、武器（含一套与各部件），栏位同新商品，可用「挑选模式」勾出本期要看的，切到「本期清单」只看你挑的。位置在荧尘与午夜电波之间。 |
| **概览** | 把声望、平原资源、豆卡、兑换、荧尘等最重要的排行并排放在一页，一页看完。 |
| **商品总览** | 先看每种入手方式有多少商品，再查单一商品怎么取得，对照买卖单数与价差判断好不好卖。输入文字就能找到含有该字的入手方式再点选，并可用「栏位」暂时隐藏不看的栏。「搜寻标签」可以加多个标签或入手方式，也可以排除；点表格里的小方框就会加进去。 |
| **集团声望** | 各集团声望商品。「每白金/声望」＝换到 1 白金要花多少声望，**越小越划算**。有 0 等／满等排行与各入手方式最佳项。 |
| **豆卡** | MOD／赋能与核心（endo）的换算。「每白金换豆子」给**买家**看（每花 1 白金可换到多少豆子，按最低卖价买）；「每白金投入豆子」给**卖家**看（赚 1 白金需先投入多少豆子升级，按最高买价卖）。分每日／每周、仅十等等多种表，另有核心换算表。 |
| **平原资源** | 各平原（地球、金星、火卫二）的挖矿与捕鱼、渡域捕鱼，以及保育活动等资源行情。价格高且买单多的，才卖得掉。 |
| **储藏箱** | 各储藏箱的抽取机率、买卖价与期望值。期望值＝开一次平均能卖到的白金。 |
| **任务奖励** | 各种任务、轮次、赏金与入侵的奖励：官方掉落机率（赏金等机率不固定的留空）、买卖价与期望值。期望值＝拿到一次该轮奖励平均能卖到的白金，未计入核心、信用点与遗物。 |
| **紫卡行情** | 官方每周公布的紫卡成交中位数，分未洗与已洗，和 1～N 周前比（默认 4 周）；分页有热门武器、已洗涨价、已洗跌价、热度上升，以及「各类开出价」：把同一类（步枪、近战、手枪等）所有武器合在一起，看未开、未洗和已洗的紫卡大概值多少。每把武器有走势小图；可依武器类型筛选，涨跌榜的涨跌幅与已洗价门槛可以自己调。 |
| **紫卡词条** | 每把武器在市场网站的紫卡挂单上，各种词条出现的比例，每周统计一次；正面（绿底）、负面（红底）分开算，颜色可在「设定」改，各自选要显示几项（默认 5）。默认只列挂单数至少 1000 的武器，「最少挂单」可以调低。只是统计，不代表好坏。 |
| **兑换** | 各种兑换商品的「价格/兑换」与「价格/每小时」排行，越高越赚；有周与日两种基准。 |
| **荧尘** | 赋能组合包（Vosfor Packs）的期望值与每兑换数的白金价值。 |
| **午夜电波** | 电波币商品。可用挑选模式算出「这一期要换的东西」的预估总花费，栏位含「白金/每电波币」。勾选会保存在浏览器，换期时按「清空本期」。 |
| **虚空商人** | Baro Ki'Teer 的商品，栏位含「白金/每杜卡德金币」与「上次带来」（最近一次带来的日期与距今天数，不含 TennoCon 特别场；资料来自作者清单与 [Warframe WIKI](https://wiki.warframe.com/w/Baro_Ki%27Teer)），可勾选并预估总花费。勾选会保存在浏览器，换期时按「清空本期」。 |
| **周/日价差比较** | 比较今天与 N 天前（或前 N 天中位数）的价格，找涨跌特别大的商品，并附走势小图。 |
| **交易机会榜** | 进阶：升级利润榜、供需失衡榜、转手利润榜、价格区间位置、稳定度榜。数字仅供参考，**下单前请再核对买卖单数**。 |
| **快照纪录** | 每一次抓到的全部商品，直接列出当时的挂单。预设是最新一次，可以从清单选更早的纪录；没有取中位数也没有整理，所以会看到乱挂的极端价格；0 代表没有挂单。 |

#### 「贴上名单」怎么用

在本周重点、Prime重生、午夜电波、虚空商人点「贴上名单」，把商品名贴进去：

- 分隔方式：**换行、逗号、句号、顿号、分号**都可以，中英文符号皆可。
- 商品名要和网站上的名称一致，繁体、简体、英文名都认得。
- 按「套用并显示清单」就会把名单里的商品全部勾选，找不到的名称会列出让你检查。
- 每行一个名称最保险（有些名称可能含句号）。

---

### 常见问题

**价格为什么和游戏内不一样？**
网站显示的是每 12 小时抓一次的**挂单快照**，周价是上周的中位数，不是即时成交价。实际交易请以游戏内与 warframe.market 为准。

**某个商品为什么没有入手方式或名称怪怪的？**
入手方式与多语言名称是人工维护的对照表（`manual/`），新商品可能还没补上。欢迎用 Issue 范本回报，或直接在 GitHub 上编辑对照表送出修改。

**为什么有些商品没有价格？**
没有买单或卖单、或刚上架资料太少的商品，会显示空白或 0。可以用「最少买单／最少卖单」把这类商品滤掉。

**设定会跟著我走吗？**
页面顺序、隐藏项目、勾选清单、语言和滑鼠图示都存在你自己的浏览器，换电脑或清除资料就会回到预设。可以用右侧面板的备份汇出／汇入搬移。备份内容：隐藏的项目、隐藏的栏位、隐藏的页面与小页面、页面顺序、勾选的名单、最少买卖单与最低值、周日开关、封面设定（不含语言和鼠标图标）。

### 专案如何运作

```
GitHub Actions（每 12 小时自动执行）
 ├─ WFM_Searcher.py        抓 warframe.market 所有可交易商品的挂单，存成 data/snapshots/*.json.gz
 ├─ WFM_Rivens.py          官方每周公布的紫卡成交 → data/riven/
 ├─ WFM_RivenStats.py      每周统计一次紫卡挂单的词条占比 → data/riven/stats.json
 ├─ scripts/build_site.py  快照 + manual/ 的手动表 → site/data.js、site/history.js
 ├─ 发布到 GitHub Pages     线上网站自动更新
 └─ 把新快照提交回仓库
```

- 资料夹：`data/snapshots/` 是原始快照；`legacy/` 是 2026-12-07 以前从试算表汇出的历史价格；`manual/` 是需要人工维护的对照表（商品入手方式、声望、豆卡换算、兑换、语言对照等，皆为 CSV，可直接在 GitHub 网页上编辑）；`scripts/` 是建置与检查脚本。
- 商品名称、入手方式名称一律依 `manual/lang_table.csv` 与 `manual/src_names.csv`，建置时不自动翻译。表上没有的新商品会列在 `待处理清单.txt`。
- 手动维护表的格式、游戏大更新后的固定流程、在自己电脑上建置，请看 **[docs/usage.md](docs/usage.md)**。

### 开发进度

- [x] 自 WFM 汇入 API 并解析、筛选所有可交易商品。
- [x] 买家最高出价、卖家最低出价，MOD 与赋能的 0 级／满级价格。
- [x] 每次抓取都留下快照，追踪价格浮动与历史。
- [x] 不依赖 Google 试算表，直接产生网站（2026/12）。
- [x] 网站：多页面行情分析、繁／简／英切换、可自订页面顺序与隐藏。
- [x] 透过 GitHub Pages 提供公开网址。
- [ ] 持续补齐新商品的入手方式与语言对照。
- [ ] 依使用者回馈改进页面与计算方式。

早期版本曾以 Google 试算表呈现资料，范例试算表仍保留在这里（由作者手动更新，不定期）：
https://docs.google.com/spreadsheets/d/1TZPekd6nKtRvn-XKJZZuaH5CjNNGzfw1nH9nnqYwtzo/edit?usp=sharing

### 如何贡献

- **回报错误**：到 **Issues** 选范本（商品资料有误、程式错误、功能建议）。
- **补对照表**：`manual/` 里的 CSV 可以直接在 GitHub 网页编辑，改完送出 Pull Request。商品与入手方式名称请依 `manual/lang_table.csv`、`manual/src_names.csv`，不要自行翻译。
- **安全性问题**：请见 [SECURITY.md](SECURITY.md)，请私下回报。

### 致谢

资料来自 [warframe.market](https://warframe.market) 的公开 API。Warframe 为 Digital Extremes Ltd. 的商标，本专案与其无隶属关系。

### 授权

[MIT License](LICENSE) © 2026 小刺 Spines（Howard Lin）

# Warframe Platinum Order Analysis


<p align="center"><b>Warframe 掛單白金分析 · Warframe Platinum Order Analysis</b></p>

<p align="center"><a href="#english">English</a> · <a href="#繁體中文">繁體中文</a> · <a href="#简体中文">简体中文</a></p>

## English

Twice a day it fetches all tradable items' buy and sell orders from [warframe.market](https://warframe.market) and turns them into a website you can open in your browser, to help you decide "what is worth farming this week and what sells best".

[![License: MIT](https://img.shields.io/github/license/Spines2517/Warframe-Platinum-Order-Analysis)](LICENSE) [![Update](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml/badge.svg)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml) [![Last commit](https://img.shields.io/github/last-commit/Spines2517/Warframe-Platinum-Order-Analysis)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/commits/main) ![Unofficial](https://img.shields.io/badge/Warframe-unofficial%20fan%20tool-52d6ea)

### 🚀 [Open the live site](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/en/)

![Cover](docs/img/cover-en-v3.jpg)
![Syndicate Standing page](docs/img/page-en-v3.jpg)

**Features**

- Updated automatically twice a day (scheduled for 01:05 and 13:05 UTC, which is 8:05 PM and 8:05 AM EST, or 9:05 PM and 9:05 AM EDT; runs can start late); nothing to download or install.
- Buy orders, sell orders and spread in one view, with both rank 0 and max rank prices. Press Compare to see what changed since last week.
- Calculations built for farming: standing per plat, mod / endo conversion, expected value of containers and mission rewards, exchange profit per hour.
- Rivens: official weekly trade medians, plus how often each stat appears on listings for every weapon.
- Traditional Chinese, Simplified Chinese and English; items can be searched in any of them. Separate layouts for desktop and mobile.
- Pick the items you want to follow, reorder pages, and hide items and columns you do not need.
- Data comes from warframe.market's public API, fetched below the official rate limit, and includes cross-platform (crossplay) orders. Riven trade prices come from the weekly data published by Digital Extremes.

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

A five-step tour opens by itself on your first visit, and you can skip it. To see it again, press **User Guide** on the cover, then **Quick Tour** at the top right.

New here? Press **User Guide** on the cover: 9 pages that explain everything on the site. The numbers in this picture match the table below.

![Basic controls](docs/img/controls-en.jpg)

| No. | Where | How to use |
|:-:|---|---|
| 1 | **Page menu** | Click the gold button at the far left, then a page name. Click the pin to keep it open; otherwise it closes when you move away or press Esc. |
| 2 | **Settings** | Click the gold button at the far right: language, text size, colors, hidden items, backup and a report form. It has a pin too. |
| 3, 4 | **Previous, next page** | Click the blue buttons. Hidden pages are skipped, and after the last page comes the cover. |
| 5 | **Magnifier** | Returns to the cover. |
| 6 | **i** | Point at it to see how to read the page and which column buyers and sellers need. |
| 7 | **Weekly, Daily** | Show weekly prices, daily prices or both, on every page. Turning one off also hides the tabs that use it. |
| 8 | **Compare** | Marks what changed since last week in the same table; press again to turn it off. |
| 9 | **Search** | Type part of an item name in English or Chinese. Esc or changing pages clears it. |
| 10 | **Min Buy / Sell Orders** | Keep only items with enough orders. It applies to every page and is remembered. |
| 11 | **Sub-pages** | Untick the tabs or tables you do not need; tick them again to bring them back. |
| 12 | **Mobile / Desktop** | Switches the layout, at the top right of every page. |
| 13 | **Tabs** | Switch tables; drag them to reorder. If they do not fit, hold Shift and turn the wheel over them. |
| 14 | **Source menu** | Show one source, such as a single syndicate or container. Only some tables have it. |
| 15 | **Columns** | Untick the columns you do not need. The name column always stays. Each table remembers its own choice. |
| 16 | **Column headers** | Click to sort, again to reverse, and a third time to restore the original order. |
| 17 | **×** | Hides this item. Restore it in Settings. |
| 18 | **Item name** | Opens the item on warframe.market in the site's language. Clicking a bid or ask opens that side of the orders. |

Scroll tables with the wheel or the arrow keys: up and down move a whole page, left and right glide sideways.

<details><summary>Reading the prices (click to open)</summary>

| Name | Meaning |
|---|---|
| **Low Ask** | The lowest price a seller asks. To buy right now, you pay this. |
| **Top Bid** | The highest price a buyer offers. To sell right now, you get this. Most rankings use it. |
| **Buy Orders, Sell Orders** | The more buy orders, the easier to sell. 0 buy orders means nobody is buying now, so you can only list it and wait. |
| **Weekly** | A weighted median of the last 7 days. Recent days count more; the weight halves every 3 days back. Headers that say "Last Week Median" mean this price. |
| **Daily** | The latest crawl. It reacts faster but is affected more by a few odd orders. |
| **Rank 0, Max Rank** | Not upgraded, and fully upgraded. For relics max means Radiant; for Ayatan sculptures, all stars filled. The diamond next to a heading is hollow for rank 0 and solid for max rank. |
| **Expected value** | The average platinum from one opening, run, kill or pull. Items without a fixed or known chance only show prices. |
| **Latest data** | When the latest crawl started and finished, in UTC on the English site and UTC+8 on the Chinese ones. Riven Prices shows the week of the official data, and Riven Stats the date the listings were counted. |

</details>

<details><summary>Filters and Compare (click to open)</summary>

| Feature | How to use |
|---|---|
| **Min Value** | Hides rows below the number you enter. Each table keeps its own number. |
| **Min Expected Value** | On Storage Containers, Mission Rewards, Enemy Drops and Vosfor. Hides rows whose rank 0 and max rank expected values are all below it, and rows with no expected value; 0 shows everything. |
| **Days on New Items** | Lists items first listed within the last 7 days. Raise the number to see older ones. |
| **Search tags** | On All Items. Add as many tags or sources as you like; clicking the small boxes in the table adds them too. Click a condition to switch between include and exclude, and choose Match all or Match any. Example: type `mod rare -primary` and press Enter. |
| **Small ▲▼ figures** | Shown by Compare. Next to a number: how much it rose or fell since last week. In a ranking, "#6 ▲4" means 6th place, up 4 places. |
| **New, Out** | New means it was not there last week. Out means it dropped out; those rows show current prices. Click New or Out above the table to see only those. |
| **Compare on Riven Prices** | Starts switched on, and you choose how many weeks back to compare. |

Weekly/Daily Spread is already a comparison, and Riven Stats and Snapshots have no last week to compare with, so these three pages have no Compare button.

**Something missing?** Check in this order: the search box, Min Buy / Sell Orders, Min Value, whether Weekly or Daily is off, unticked Sub-pages, and Hidden Items in Settings.

</details>

#### Mobile version

Phones start in the mobile version; after that, the site remembers the layout you choose.

- Four buttons always stay at the bottom: Pages, Previous, Next and Settings. In landscape they move to the right side.
- Filters and extra buttons are under Options. Swipe the row of tabs sideways and the tables up and down.
- Pages with several tables show one at a time; tap a table name above it to switch.
- Weekly/Daily Spread, Trade Opportunities and both riven pages show key columns only. Switch to desktop for all of them.

#### Customizing the view

| What | How | How to restore |
|---|---|---|
| **Hide an item** | Click the × at the left end of its row. Pages with tick boxes use your list instead. | One by one in Settings, or Restore All |
| **Hide columns** | Click Columns next to the table title | "Show all columns" in the same menu |
| **Hide pages** | Click × in the page menu | Bottom of the page menu |
| **Hide sub-pages** | Click Sub-pages ▾ in the top bar | The same menu, for this page or every page |
| **Reorder** | On desktop, drag page names and tabs; pages move only within their group | Pages: bottom of the page menu. Tabs: Sub-pages ▾ |

#### Settings and backup

- **Language**: each language has its own address ([English](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/en/), [繁體中文](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/zh-hant/), [简体中文](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/zh-hans/)). Switching language changes the address, so a link you share opens in the same language.
- **Rise / fall colors**: red up or green up. They can follow the language (red up in Chinese, green up in English).
- **Riven stat colors**: three color pairs for positive and negative stats.
- **Edge arrows** (desktop): Buttons are solid and open a menu when you click. Hover uses small plain arrows, and menus slide out when the mouse reaches the left or right edge. Hidden hover keeps the arrows invisible until the mouse reaches an edge (only offered on devices with a mouse).
- **Mouse cursor**: choose a different cursor and set its glow with the slider. It only applies to this page.
- **Backup**: settings live only in this browser on this device. Use Export Backup and Import Backup to move them. The file covers hidden items, page order, your lists, filters, colors and arrow style. Language, text size, cursor, pins and the mobile / desktop choice must be set again.
- **Reset All Settings**: the button under User Guide on the cover. A confirmation opens, and Yes can only be pressed after 3 seconds. Everything returns to how it was on your first visit, except the language. Your lists are cleared too, so export a backup first to keep them.
- **Report a Problem or Idea**: at the bottom of Settings, no sign-in needed. The site version, data time and browser version are included. To add a picture, use the link under the form to open the Google Form (needs a Google sign-in).

---

### Page guide

Every page has a circled **i** left of its title. Point at it (or tap it on mobile) to see how to read the page and which columns and prices matter for buyers and for sellers. What each page is for:

| Page | Purpose and how to read it |
|---|---|
| **Cover** | Shows this week's date range, the disclaimer and credit. The **User Guide** button opens the full instructions, and **Reset All Settings** below it returns the site to its first-visit state. |
| **This Week's Highlights** | Lists **all items**. Use Pick Items to tick what you want to follow, then switch to This Week's List to see only your picks, in the order you ticked them. "Author's picks" shows what the author chose this week, and appears first until you tick something yourself; the menu next to it opens past weeks. |
| **New Items** | Items first listed within the last 7 days; you can change the number of days. Few listings and moving prices, so treat the numbers as rough. |
| **Overview** | The most important rankings (standing, plains resources, mod / endo, exchange, void dust…) side by side on one page. |
| **All Items** | First see how many items each source has, then look up how a single item is obtained, and compare buy / sell orders and spread to judge how well it sells. Type any text to find the sources containing it and pick one; use "Columns" to temporarily hide columns. "Search tags" takes several tags or sources and can exclude them too; click a small box in the table to add it. |
| **Syndicate Standing** | Standing items for each syndicate. "Standing per Plat" = standing spent to get 1 platinum, **smaller is better**. Has rank 0 / max rank rankings and the best item per source. |
| **Mods For Dissolution** | Mods / Arcanes converted to endo. "Endo per plat" is for **buyers** (endo gained per 1 plat spent, matching the highest buy price); "endo invested per plat" is for **sellers** (endo to invest in upgrading to earn 1 plat, matching the lowest sell price). Daily / weekly, max-rank-only and other tables, plus an endo conversion table. |
| **Plains Resources** | Mining and fishing on the plains (Earth, Venus, Deimos), Orb Vallis fishing, conservation and other resource prices. Only high-priced items with many buy orders actually sell. |
| **Storage Containers** | Drop chances, buy / sell prices and expected value for each storage container. Expected value = average platinum you can sell per opening. |
| **Mission Rewards** | Rewards from missions, rotations, bounties and Invasions: official drop chance (blank where it is not fixed, such as bounties), buy / sell prices and expected value per reward (excluding endo, credits and relics). |
| **Enemy Drops** | Regular enemies and special ones (bosses and so on): drop chance per kill, which enemy drops it, buy / sell prices and expected value. When several enemies drop the same item, the one with the highest chance is listed; unknown chances are blank. |
| **Riven Prices** | Official weekly medians of completed riven **trades** (published by Digital Extremes), unrolled and rolled, compared with 1 to N weeks ago (default 4). Tabs for popular, rising, falling and gaining popularity, plus By Weapon Type, which groups weapons to estimate what a veiled riven is worth once opened. Each weapon has a small trend line; filter by weapon type and set your own change and rolled-price limits for the rising and falling tabs. Click a weapon to open its riven listings, cheapest first. The data covers the previous week and is published every Monday; for reference only, not live prices. |
| **Riven Stats** | For each weapon, the share of riven listings on warframe.market carrying each stat, counted once a week. Positive and negative stats are counted apart, and you choose how many to show (default 5 each). Only weapons with at least 1,000 listings are shown; lower Min listings if yours is missing. Click a stat to search with that stat as well. These are market listing counts, not stat recommendations. |
| **Exchange** | "Price per exchange" and "price per hour" rankings for exchange items; higher earns more. Weekly and daily baselines. |
| **Vosfor** | Expected value of Vosfor packs and platinum value per exchange. |
| **Prime Resurgence** | Prime warframes, weapons and relics, as sets and parts. Tick what you want in Pick Items, then switch to This Rotation to see only those. |
| **Nightwave** | Items bought with Nightwave creds; the higher the plat per cred, the better. Tick what you want to see the total cost, and press Clear when the rotation changes. Author's picks here list what is on offer this week, not recommendations. |
| **Baro Ki'Teer** | Baro Ki'Teer's items; the higher the plat per ducat, the better. "Last brought" is the date of the latest visit with that item and the days since; TennoCon specials are not counted. Data comes from the author's lists and the [Warframe Wiki](https://wiki.warframe.com/w/Baro_Ki%27Teer). Tick items to see the total cost, and press Clear when the rotation changes. |
| **Weekly/Daily Spread** | Compares today with N days ago (or the median of those days) to find big movers, with small trend charts. Choose an item category, bids or asks, the number of days and a minimum base price. Each table lists the top 100. |
| **Trade Opportunities** | Upgrade Profit, Supply/Demand Imbalance, Flip Profit, Price Range Position and Stability rankings. Choose an item category, the data basis and a minimum price; each table lists the top 100. For reference only; **re-check buy / sell orders before you trade**. |
| **Snapshots** | Every item from each crawl, exactly as listed at that moment. Opens on the latest; pick an earlier one from the list: no medians, no cleanup. Extreme joke prices are included; 0 means no orders. |

#### How to use "Paste List"

On This Week's Highlights, Prime Resurgence, Nightwave or Baro Ki'Teer, switch to Pick Items, click "Paste List" and paste item names:

- Separators: **new lines, commas, periods, enumeration commas, semicolons**, in Chinese or English punctuation.
- Names must match the site's names; Traditional, Simplified and English names are all recognised.
- Click "Apply and show list" to tick every item in the list; names that can't be found are listed for you to check.
- One name per line is safest (some names may contain a period).

---

### FAQ

**Why do prices differ from the game?**
The site shows **listing prices** fetched twice a day, not completed trades (except Riven Prices), and only counts players who were in game at that moment. Weekly prices are a weighted median of the last 7 days in which recent days count more. For actual trading, check the game and warframe.market.

**Why do some prices look extreme?**
With only one or two orders, the price may be made up. The fewer the orders, the less reliable the number, so check Buy Orders and Sell Orders too. Snapshots shows raw orders with no cleanup, so you will see this most there.

**Why does an item have no source, or an odd name?**
Sources and multilingual names live in hand-maintained tables (`manual/`), and new items may not be filled in yet. Please report it with the form at the bottom of Settings or an Issue template, or edit the table on GitHub and submit the change.

**Why do some items have no price?**
Items with no buy or sell orders, or too little data after just being listed, show blank or 0. A 0 means no orders, not a price of 0 platinum. Use Min Buy Orders and Min Sell Orders to filter them out.

**Do my settings follow me?**
No. They are stored in your own browser and reset on another computer or after clearing data. Use the backup in Settings to move them; "Settings and backup" above lists what it covers.

**Something looks different from this page?**
You may have an old version open. When a new version is out, a notice appears; press Update to switch to it, or reload the page yourself. The version is near the bottom of Settings; a higher number after the r is newer.

### How the project works

![How the project works](docs/img/flow-en.png)

- `data.js` is the current data, `history.js` the price history, `prev.js` last week's data (for Compare), and `snaps/` every past crawl for the Snapshots page. Each new snapshot is committed back to the repository automatically.
- Folders: `data/snapshots/` holds the raw snapshots; `legacy/` holds historical prices exported from the spreadsheet before 2026-12-07; `manual/` holds hand-maintained lookup tables (item sources, standing, endo conversion, exchange, language table, all CSV and editable right on GitHub); `scripts/` holds build and check scripts.
- Item names and source names always follow `manual/lang_table.csv` and `manual/src_names.csv`; nothing is auto-translated at build time. New items missing from the tables are listed in `待處理清單.txt`.
- For the format of the hand-kept tables, the routine after big game updates and building on your own computer, see **[docs/usage.md](docs/usage.md)**.

### Progress

- [x] Import the API from WFM, parse and filter all tradable items.
- [x] Highest buyer bids and lowest seller asks, rank 0 / max rank prices for mods and arcanes.
- [x] Keep a snapshot every run to track price movement and history.
- [x] Generate the website directly, with no Google Sheets dependency (2026/12).
- [x] Website: multi-page market analysis, Traditional / Simplified / English switching, custom page order and hiding.
- [x] Mobile version, riven pages, week-on-week Compare, user guide and report form.
- [x] Public URL through GitHub Pages.
- [ ] Keep filling in sources and language entries for new items.
- [ ] Improve pages and calculations based on feedback.

An early version presented the data in a Google Sheet; the sample sheet is still here (updated by hand by the author, irregularly):
https://docs.google.com/spreadsheets/d/1TZPekd6nKtRvn-XKJZZuaH5CjNNGzfw1nH9nnqYwtzo/edit?usp=sharing

### Contributing

- **Report a problem or idea**: the quickest way is the form at the bottom of Settings on the site, with no sign-in. With a GitHub account you can also open an **Issue** and pick a template (wrong item data, bug, feature request).
- **Fix the tables**: the CSVs in `manual/` can be edited right on GitHub; submit a Pull Request. Item and source names must follow `manual/lang_table.csv` and `manual/src_names.csv`; please don't translate them yourself.
- **Security issues**: see [SECURITY.md](SECURITY.md) and report privately.

### Acknowledgements

Data comes from the public API of [warframe.market](https://warframe.market). Warframe is a trademark of Digital Extremes Ltd.; this project is not affiliated with it.

### License

[MIT License](LICENSE) © 2026 小刺 Spines (Howard Lin)

---

## 繁體中文

每天兩次自動抓取 [warframe.market](https://warframe.market) 所有可交易商品的買賣掛單，整理成可以直接在瀏覽器查看的網站，幫你判斷「這週什麼最值得刷、什麼最好賣」。

[![License: MIT](https://img.shields.io/github/license/Spines2517/Warframe-Platinum-Order-Analysis)](LICENSE) [![Update](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml/badge.svg)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml) [![Last commit](https://img.shields.io/github/last-commit/Spines2517/Warframe-Platinum-Order-Analysis)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/commits/main) ![Unofficial](https://img.shields.io/badge/Warframe-unofficial%20fan%20tool-52d6ea)

### 🚀 [打開線上網站](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/zh-hant/)

![封面](docs/img/cover-tc-v3.jpg)
![集團聲望頁面](docs/img/page-tc-v3.jpg)

**特色**

- 每天自動更新兩次（排定在台灣時間 UTC+8 的 09:05 和 21:05，有時會晚一點開始），不用下載或安裝。
- 買單、賣單、價差一次看，並提供 0 等／滿等兩種價格；按「比較」就能看出和上週的差別。
- 針對刷取玩法的換算：每白金聲望、豆卡（endo）換算、儲藏箱與任務獎勵期望值、兌換每小時收益。
- 紫卡：官方每週成交中位數，以及各武器掛單上的詞條比例。
- 繁體／簡體／英文切換，商品可用任一語言搜尋；電腦和手機各有適合的版面。
- 可挑選想追蹤的商品，也可以自訂頁面順序、隱藏不看的商品和欄位。
- 資料來自 warframe.market 公開 API，抓取頻率低於官方上限，包含可跨平台交易的掛單；紫卡成交價來自 Digital Extremes 每週公布的資料。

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

第一次打開網站時，會自動出現五步導覽，可以跳過。想再看一次，按封面的「**使用指南**」，再按右上角的「**看導覽**」。

第一次使用，可以先按封面的「**使用指南**」，共 9 頁，網站上的操作都有說明。下圖的編號對應下面的表。

![基本操作圖解](docs/img/controls-tc.jpg)

| 編號 | 位置 | 怎麼用 |
|:-:|---|---|
| 1 | **頁面選單** | 點最左邊的金色按鈕滑出，點頁名切換。點圖釘會一直顯示；沒釘住時，滑鼠移開或按 Esc 就收起來。 |
| 2 | **設定** | 點最右邊的金色按鈕滑出：語言、字體大小、顏色、還原隱藏的商品、備份、回報問題。也可以用圖釘釘住。 |
| 3、4 | **上一頁、下一頁** | 點藍色按鈕，會略過已隱藏的頁面。最後一頁的下一頁是封面。 |
| 5 | **放大鏡** | 回到封面。 |
| 6 | **i** | 滑鼠移上去，說明這一頁怎麼看、買家和賣家該看哪一欄。 |
| 7 | **週、日** | 看週價、日價，或兩個都看，每一頁共用。關掉其中一個，用那種價格的分頁也會收起來。 |
| 8 | **比較** | 在原本的表格標出和上週的差別，再按一次關掉。 |
| 9 | **搜尋** | 輸入商品名的一部分，繁體、簡體、英文都可以。按 Esc 或換頁會清空。 |
| 10 | **最少買單、最少賣單** | 只留下掛單夠多的商品，濾掉沒人買的東西。每一頁共用，會一直記住。 |
| 11 | **小頁面** | 取消勾選不想看的分頁或表格，勾回來就出現。 |
| 12 | **手機版／電腦版** | 切換版面，每一頁都在右上角。 |
| 13 | **分頁按鈕** | 換成另一張表，可以拖曳調整順序。放不下時，滑鼠停在上面按住 Shift 轉滾輪。 |
| 14 | **來源選單** | 只看某個集團、儲藏箱等來源，有些表格才有。 |
| 15 | **欄位** | 取消勾選不想看的欄位。名稱欄固定顯示，每張表分開記。 |
| 16 | **欄位標題** | 點了排序，再點反過來，點第三次恢復原本的順序。 |
| 17 | **×** | 隱藏這項商品，到「設定」可以還原。 |
| 18 | **商品名** | 開啟 warframe.market 的商品頁，語言跟著網站切換。點買價或賣價，會直接開在買單或賣單。 |

表格用滾輪捲動，也可以按方向鍵：上下捲一整頁，左右平滑捲動。

<details><summary>怎麼看懂價格（點開）</summary>

| 名稱 | 意思 |
|---|---|
| **最低賣** | 賣家開的最低價。想馬上買到，就付這個價格。 |
| **最高買** | 買家出的最高價。想馬上賣掉，就是拿這個價格。大多數排行用它計算。 |
| **掛買單總數、掛賣單總數** | 買單越多越好賣。買單是 0，代表現在沒有人收，只能掛賣單等。 |
| **週價** | 近 7 天的加權中位數，越近的日子影響越大，每往前 3 天減半。表格標題寫的「上週中位數」就是它。 |
| **日價** | 最新一次抓到的價格。反應快，但比週價容易受少數掛單影響。 |
| **0等、滿等** | 沒升級和升到最高的價格。遺物的滿等是光輝，阿耶檀識塑像的滿等是鑲滿星。標題旁的菱形，空心是 0等，實心是滿等。 |
| **期望值** | 開一次、打一次或抽一次，平均能賣到多少白金。機率不固定或查不到的只列買賣價。 |
| **最新資料** | 最近一次抓資料從開始到結束的時間，以台灣時間（UTC+8）表示。紫卡行情顯示官方資料的那一週，紫卡詞條顯示統計的日期。 |

</details>

<details><summary>篩選與比較（點開）</summary>

| 功能 | 怎麼用 |
|---|---|
| **最低值** | 低於這個數字的不顯示，每張表分開記。 |
| **最低期望值** | 儲藏箱、任務獎勵、敵人掉落、虛空塵的表可用。0等、滿等的期望值都低於它的不顯示，沒有期望值的也不顯示；0 就是全部顯示。 |
| **新商品的天數** | 預設列出 7 天內第一次有人掛單的商品，改大就能看更早的。 |
| **搜尋標籤** | 在「商品總覽」。可以加很多個標籤或入手方式，點表格裡的小方框也會加進去；點條件可以切換包含或排除，還能選「全部符合」或「任一符合」。例如輸入 `mod rare -primary` 再按 Enter。 |
| **▲▼ 小數字** | 按「比較」後出現。數字旁邊的是比上週多或少了多少；排行裡「#6 ▲4」是第 6 名，比上週進步 4 名。 |
| **增、減** | 增是這週新出現的，減是上週有、這週掉出去的，寫的是現在的價格。點表格上方的「增」或「減」，只看那幾項。 |
| **紫卡行情的比較** | 一開始就是打開的，可以自己選和幾週前比。 |

週/日價差比較本來就在比較，紫卡詞條和快照紀錄沒有上週可比，所以這三頁沒有「比較」按鈕。

**找不到商品或分頁時**，依序檢查：搜尋框、最少買單和最少賣單、最低值、週和日有沒有關掉、「小頁面」有沒有取消勾選、「設定」裡的已隱藏項目。

</details>

#### 手機版

手機第一次打開會自動用手機版，之後記住你選的版面。

- 下方固定有「頁面、上一頁、下一頁、設定」四個按鈕；手機橫拿時移到右側。
- 篩選和其他按鈕收在「選項」裡。上方的分頁按鈕可以左右滑，表格上下滑。
- 同一頁有好幾張表時，一次顯示一張，點表格上方的表名切換。
- 週/日價差比較、交易機會榜和紫卡兩頁只列重點欄位，要看全部請切到電腦版。

#### 整理畫面

| 想做什麼 | 怎麼做 | 怎麼還原 |
|---|---|---|
| **隱藏商品** | 點那一列最左邊的「×」。有勾選框的頁面改用挑選清單。 | 「設定」裡一項一項還原，或按「全部還原」 |
| **隱藏欄位** | 點表格標題旁的「欄位」 | 同一個選單的「顯示全部欄位」 |
| **隱藏頁面** | 點頁面選單上的「×」 | 頁面選單最下面 |
| **隱藏小頁面** | 點上方列的「小頁面 ▾」 | 同一個選單，可以只還原這一頁或每一頁 |
| **調整順序** | 電腦版直接拖曳頁名和分頁按鈕；頁面只能在同一類裡換位置 | 頁面在選單最下面，分頁在「小頁面 ▾」 |

#### 設定與備份

- **語言**：每種語言有自己的網址（[繁體中文](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/zh-hant/)、[简体中文](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/zh-hans/)、[English](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/en/)）。切換語言時網址會跟著變，分享出去對方看到的就是同一種語言。
- **漲跌顏色**：紅漲綠跌或綠漲紅跌，可以跟著語言自動切換（中文紅漲、英文綠漲）。
- **詞條顏色（紫卡）**：正面、負面詞條有三種配色。
- **四邊箭頭**（電腦版）：「按鈕式」有底色，點一下才打開選單；「感應式」是沒有底色的小箭頭，滑鼠移到左右邊緣，選單就會自己滑出來；「隱藏感應式」連箭頭都看不見，滑鼠移到邊緣才出現，只有用滑鼠的裝置可以選。
- **滑鼠圖示**：換成不同圖案，滑桿調整背光，只在這個網頁裡有效。
- **備份**：設定只存在這台裝置的這個瀏覽器。用「匯出備份」和「匯入備份」搬到別的裝置，包含隱藏的項目、頁面順序、挑選清單、篩選、顏色和箭頭樣式；語言、字體大小、滑鼠圖示、圖釘和手機版／電腦版要重新設定。
- **重設所有設定**：按封面「使用指南」下面的按鈕。會先跳出確認畫面，「是」要等 3 秒才能按，按了就回到第一次打開的樣子，只保留語言。挑選清單也會清掉，想留著就先匯出備份。
- **回報問題與建議**：在「設定」最下面，不用登入就能送出，會附上網站版本、資料時間和瀏覽器版本。想附圖片，用表單下面的連結開啟 Google 表單（需要登入 Google）。

---

### 各頁面說明

每個頁面標題左邊都有一個圓圈 **i**：電腦版滑鼠移上去、手機版點一下，就會說明這一頁怎麼看，以及買家和賣家各該看哪一欄、哪個價格。以下是各頁的用途：

| 頁面 | 用途與看法 |
|---|---|
| **封面** | 顯示本週日期範圍，以及免責聲明與署名。「**使用指南**」按鈕會打開完整的操作說明，下面的「**重設所有設定**」可以回到第一次打開的樣子。 |
| **本週重點** | 列出**全部商品**。用「挑選模式」勾選想追蹤的，再切到「本週清單」只看你挑的，依勾選的順序排列。「作者清單」是作者這週選的商品，你還沒勾選時會先顯示這份；旁邊的選單可以看過去幾週。 |
| **新商品** | 7 天內第一次有人掛單的商品，天數可以自己改。掛單少、價格還在變，數字先當參考。 |
| **Prime重生** | Prime 戰甲、武器和核桃，包含一套與各部件。用「挑選模式」勾出想看的，切到「本期清單」只看那些。 |
| **概覽** | 把聲望、平原資源、豆卡、兌換、虛空塵等最重要的排行並排放在一頁，一頁看完。 |
| **商品總覽** | 先看每種入手方式有多少商品，再查單一商品怎麼取得，對照買賣單數與價差判斷好不好賣。輸入文字就能找到含有該字的入手方式再點選，並可用「欄位」暫時隱藏不看的欄。「搜尋標籤」可以加多個標籤或入手方式，也可以排除；點表格裡的小方框就會加進去。 |
| **集團聲望** | 各集團聲望商品。「每白金/聲望」＝換到 1 白金要花多少聲望，**越小越划算**。有 0 等／滿等排行與各入手方式最佳項。 |
| **豆卡** | MOD／賦能與核心（endo）的換算。「每白金換豆子」給**買家**看（每花 1 白金可換到多少豆子，按最低賣價買）；「每白金投入豆子」給**賣家**看（賺 1 白金需先投入多少豆子升級，按最高買價賣）。分每日／每週、僅十等等多種表，另有核心換算表。 |
| **平原資源** | 各平原（地球、金星、火衛二）的挖礦與捕魚、渡域捕魚，以及保育活動等資源行情。價格高且買單多的，才賣得掉。 |
| **儲藏箱** | 各儲藏箱的抽取機率、買賣價與期望值。期望值＝開一次平均能賣到的白金。 |
| **任務獎勵** | 各種任務、輪次、賞金與入侵的獎勵：官方掉落機率（賞金等機率不固定的留空）、買賣價與期望值。期望值＝拿到一次該輪獎勵平均能賣到的白金，未計入核心、信用點與遺物。 |
| **敵人掉落** | 分成一般敵人與特殊敵人（頭目等）：打倒一隻的掉落機率、掉落的敵人、買賣價與期望值。同一商品有多種敵人會掉時列出機率最高的那種，查不到機率的留空。 |
| **紫卡行情** | 官方每週公布的紫卡**成交**中位數，分未洗與已洗，和 1～N 週前比（預設 4 週）。分頁有熱門武器、已洗漲價、已洗跌價、熱度上升，以及「各類開出價」：把同類武器放在一起，估計一張未開的紫卡開出來值多少。每把武器有走勢小圖；可以依武器類型篩選，漲跌榜的漲跌幅與已洗價門檻可以自己調。點武器名會開啟市場上那把武器的紫卡，便宜的排前面。資料是每週一公布的前一週成交價，僅供參考，不是即時價格。 |
| **紫卡詞條** | 每把武器在 warframe.market 的紫卡掛單上，各種詞條出現的比例，每週統計一次；正面、負面分開算，各顯示幾項可以改（預設 5）。只列掛單至少 1000 張的武器，找不到就把「最少掛單」調低。點詞條，會開啟加上那個詞條條件的搜尋。這是市場掛單統計，不代表推薦詞條。 |
| **兌換** | 各種兌換商品的「價格/兌換」與「價格/每小時」排行，越高越賺；有週與日兩種基準。 |
| **虛空塵** | 賦能組合包（Vosfor Packs）的期望值與每兌換數的白金價值。 |
| **午夜電波** | 用電波幣換的商品，「白金/每電波幣」越高越划算。勾選想換的，會算出總花費；換期時按「清空本期」。「作者清單」列的是這週換得到的商品，不是推薦。 |
| **虛空商人** | Baro Ki'Teer 的商品，「白金/杜卡德」越高越划算。「上次帶來」是最近一次帶來的日期與距今天數，不含 TennoCon 特別場；資料來自作者清單與 [Warframe WIKI](https://wiki.warframe.com/w/Baro_Ki%27Teer)。勾選後會算出總花費，換期時按「清空本期」。 |
| **週/日價差比較** | 比較今天與 N 天前（或那幾天的中位數）的價格，找漲跌特別大的商品，並附走勢小圖。可以選商品類別、買單或賣單、區間天數和最低基準價。每張表只列前 100 名。 |
| **交易機會榜** | 升級利潤榜、供需失衡榜、轉手利潤榜、價格區間位置、穩定度榜。可以選商品類別、資料基準和最低價格，每張表只列前 100 名。數字僅供參考，**下單前請再核對買賣單數**。 |
| **快照紀錄** | 每一次抓到的全部商品，直接列出當時的掛單。預設是最新一次，可以從清單選更早的紀錄；沒有取中位數也沒有整理，所以會看到亂掛的極端價格；0 代表沒有掛單。 |

#### 「貼上名單」怎麼用

在本週重點、Prime重生、午夜電波、虛空商人的「挑選模式」點「貼上名單」，把商品名貼進去：

- 分隔方式：**換行、逗號、句號、頓號、分號**都可以，中英文符號皆可。
- 商品名要和網站上的名稱一致，繁體、簡體、英文名都認得。
- 按「套用並顯示清單」就會把名單裡的商品全部勾選，找不到的名稱會列出讓你檢查。
- 每行一個名稱最保險（有些名稱可能含句號）。

---

### 常見問題

**價格為什麼和遊戲內不一樣？**
網站顯示的是每天抓兩次的**掛單價**，不是成交價（紫卡行情除外），而且只算抓資料當下在遊戲中的玩家。週價是近 7 天的加權中位數，越近的日子影響越大。實際交易請以遊戲內與 warframe.market 為準。

**為什麼有些價格高得很誇張？**
只有一兩個人掛單時，價格可能是亂開的。掛單越少，數字越不準，請一起看掛買單總數和掛賣單總數。快照紀錄是沒有整理過的原始掛單，最容易看到這種價格。

**某個商品為什麼沒有入手方式或名稱怪怪的？**
入手方式與多語言名稱是人工維護的對照表（`manual/`），新商品可能還沒補上。歡迎用網站「設定」最下面的表單或 Issue 範本回報，或直接在 GitHub 上編輯對照表送出修改。

**為什麼有些商品沒有價格？**
沒有買單或賣單、或剛上架資料太少的商品，會顯示空白或 0。0 代表沒有人掛單，不是賣 0 白金。可以用「最少買單」和「最少賣單」濾掉。

**設定會跟著我走嗎？**
不會，設定只存在你自己的瀏覽器，換電腦或清除資料就會回到預設。可以用「設定」裡的備份搬移，包含哪些內容請看上面的「設定與備份」。

**畫面和這裡寫的不一樣？**
你開的可能是舊版。網站有新版時會跳出提示，按「更新」就會換成新版，也可以自己重新整理網頁。版本號在「設定」下方，r 後面的數字越大越新。

### 專案如何運作

![專案運作流程圖](docs/img/flow-tc.png)

- `data.js` 是目前的資料，`history.js` 是歷史價格，`prev.js` 是上週的資料（給「比較」用），`snaps/` 是快照紀錄頁讀的每一次原始掛單。新的快照會自動提交回倉庫。
- 資料夾：`data/snapshots/` 是原始快照；`legacy/` 是 2026-12-07 以前從試算表匯出的歷史價格；`manual/` 是需要人工維護的對照表（商品入手方式、聲望、豆卡換算、兌換、語言對照等，皆為 CSV，可直接在 GitHub 網頁上編輯）；`scripts/` 是建置與檢查腳本。
- 商品名稱、入手方式名稱一律依 `manual/lang_table.csv` 與 `manual/src_names.csv`，建置時不自動翻譯。表上沒有的新商品會列在 `待處理清單.txt`。
- 手動維護表的格式、遊戲大更新後的固定流程、在自己電腦上建置，請看 **[docs/usage.md](docs/usage.md)**。

### 開發進度

- [x] 自 WFM 匯入 API 並解析、篩選所有可交易商品。
- [x] 買家最高出價、賣家最低出價，MOD 與賦能的 0 級／滿級價格。
- [x] 每次抓取都留下快照，追蹤價格浮動與歷史。
- [x] 不依賴 Google 試算表，直接產生網站（2026/12）。
- [x] 網站：多頁面行情分析、繁／簡／英切換、可自訂頁面順序與隱藏。
- [x] 手機版、紫卡頁面、和上週比較、使用指南與回報表單。
- [x] 透過 GitHub Pages 提供公開網址。
- [ ] 持續補齊新商品的入手方式與語言對照。
- [ ] 依使用者回饋改進頁面與計算方式。

早期版本曾以 Google 試算表呈現資料，範例試算表仍保留在這裡（由作者手動更新，不定期）：
https://docs.google.com/spreadsheets/d/1TZPekd6nKtRvn-XKJZZuaH5CjNNGzfw1nH9nnqYwtzo/edit?usp=sharing

### 如何貢獻

- **回報錯誤或建議**：最快的是網站「設定」最下面的表單，不用登入。有 GitHub 帳號也可以到 **Issues** 選範本（商品資料有誤、程式錯誤、功能建議）。
- **補對照表**：`manual/` 裡的 CSV 可以直接在 GitHub 網頁編輯，改完送出 Pull Request。商品與入手方式名稱請依 `manual/lang_table.csv`、`manual/src_names.csv`，不要自行翻譯。
- **安全性問題**：請見 [SECURITY.md](SECURITY.md)，請私下回報。

### 致謝

資料來自 [warframe.market](https://warframe.market) 的公開 API。Warframe 為 Digital Extremes Ltd. 的商標，本專案與其無隸屬關係。

### 授權

[MIT License](LICENSE) © 2026 小刺 Spines（Howard Lin）

---

## 简体中文

每天两次自动抓取 [warframe.market](https://warframe.market) 所有可交易商品的买卖挂单，整理成可以直接在浏览器查看的网站，帮你判断「这周什么最值得刷、什么最好卖」。

[![License: MIT](https://img.shields.io/github/license/Spines2517/Warframe-Platinum-Order-Analysis)](LICENSE) [![Update](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml/badge.svg)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/actions/workflows/run.yml) [![Last commit](https://img.shields.io/github/last-commit/Spines2517/Warframe-Platinum-Order-Analysis)](https://github.com/Spines2517/Warframe-Platinum-Order-Analysis/commits/main) ![Unofficial](https://img.shields.io/badge/Warframe-unofficial%20fan%20tool-52d6ea)

### 🚀 [打开线上网站](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/zh-hans/)

![封面](docs/img/cover-sc-v3.jpg)
![集团声望页面](docs/img/page-sc-v3.jpg)

**特色**

- 每天自动更新两次（排定在北京时间 UTC+8 的 09:05 和 21:05，有时会晚一点开始），不用下载或安装。
- 买单、卖单、价差一次看，并提供 0 等／满等两种价格；按「比较」就能看出和上周的差别。
- 针对刷取玩法的换算：每白金声望、豆卡（endo）换算、储藏箱与任务奖励期望值、兑换每小时收益。
- 紫卡：官方每周成交中位数，以及各武器挂单上的词条比例。
- 繁体／简体／英文切换，商品可用任一语言搜寻；电脑和手机各有适合的版面。
- 可挑选想追踪的商品，也可以自订页面顺序、隐藏不看的商品和栏位。
- 资料来自 warframe.market 公开 API，抓取频率低于官方上限，包含可跨平台交易的挂单；紫卡成交价来自 Digital Extremes 每周公布的资料。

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

第一次打开网站时，会自动出现五步导览，可以跳过。想再看一次，按封面的「**使用指南**」，再按右上角的「**看导览**」。

第一次使用，可以先按封面的「**使用指南**」，共 9 页，网站上的操作都有说明。下图的编号对应下面的表。

![基本操作图解](docs/img/controls-sc.jpg)

| 编号 | 位置 | 怎么用 |
|:-:|---|---|
| 1 | **页面选单** | 点最左边的金色按钮滑出，点页名切换。点图钉会一直显示；没钉住时，鼠标移开或按 Esc 就收起来。 |
| 2 | **设定** | 点最右边的金色按钮滑出：语言、字体大小、颜色、还原隐藏的商品、备份、回报问题。也可以用图钉钉住。 |
| 3、4 | **上一页、下一页** | 点蓝色按钮，会略过已隐藏的页面。最后一页的下一页是封面。 |
| 5 | **放大镜** | 回到封面。 |
| 6 | **i** | 鼠标移上去，说明这一页怎么看、买家和卖家该看哪一栏。 |
| 7 | **周、日** | 看周价、日价，或两个都看，每一页共用。关掉其中一个，用那种价格的分页也会收起来。 |
| 8 | **比较** | 在原本的表格标出和上周的差别，再按一次关掉。 |
| 9 | **搜寻** | 输入商品名的一部分，繁体、简体、英文都可以。按 Esc 或换页会清空。 |
| 10 | **最少买单、最少卖单** | 只留下挂单够多的商品，滤掉没人买的东西。每一页共用，会一直记住。 |
| 11 | **小页面** | 取消勾选不想看的分页或表格，勾回来就出现。 |
| 12 | **手机版／电脑版** | 切换版面，每一页都在右上角。 |
| 13 | **分页按钮** | 换成另一张表，可以拖曳调整顺序。放不下时，鼠标停在上面按住 Shift 转滚轮。 |
| 14 | **来源选单** | 只看某个集团、储藏箱等来源，有些表格才有。 |
| 15 | **栏位** | 取消勾选不想看的栏位。名称栏固定显示，每张表分开记。 |
| 16 | **栏位标题** | 点了排序，再点反过来，点第三次恢复原本的顺序。 |
| 17 | **×** | 隐藏这项商品，到「设定」可以还原。 |
| 18 | **商品名** | 开启 warframe.market 的商品页，语言跟着网站切换。点买价或卖价，会直接开在买单或卖单。 |

表格用滚轮卷动，也可以按方向键：上下卷一整页，左右平滑卷动。

<details><summary>怎么看懂价格（点开）</summary>

| 名称 | 意思 |
|---|---|
| **最低卖** | 卖家开的最低价。想马上买到，就付这个价格。 |
| **最高买** | 买家出的最高价。想马上卖掉，就是拿这个价格。大多数排行用它计算。 |
| **挂买单总数、挂卖单总数** | 买单越多越好卖。买单是 0，代表现在没有人收，只能挂卖单等。 |
| **周价** | 近 7 天的加权中位数，越近的日子影响越大，每往前 3 天减半。表格标题写的「上周中位数」就是它。 |
| **日价** | 最新一次抓到的价格。反应快，但比周价容易受少数挂单影响。 |
| **0等、满等** | 没升级和升到最高的价格。遗物的满等是光辉，阿耶檀识塑像的满等是镶满星。标题旁的菱形，空心是 0等，实心是满等。 |
| **期望值** | 开一次、打一次或抽一次，平均能卖到多少白金。机率不固定或查不到的只列买卖价。 |
| **最新资料** | 最近一次抓资料从开始到结束的时间，以北京时间（UTC+8）表示。紫卡行情显示官方资料的那一周，紫卡词条显示统计的日期。 |

</details>

<details><summary>筛选与比较（点开）</summary>

| 功能 | 怎么用 |
|---|---|
| **最低值** | 低于这个数字的不显示，每张表分开记。 |
| **最低期望值** | 储藏箱、任务奖励、敌人掉落、荧尘的表可用。0等、满等的期望值都低于它的不显示，没有期望值的也不显示；0 就是全部显示。 |
| **新商品的天数** | 默认列出 7 天内第一次有人挂单的商品，改大就能看更早的。 |
| **搜寻标签** | 在「商品总览」。可以加很多个标签或入手方式，点表格里的小方框也会加进去；点条件可以切换包含或排除，还能选「全部符合」或「任一符合」。例如输入 `mod rare -primary` 再按 Enter。 |
| **▲▼ 小数字** | 按「比较」后出现。数字旁边的是比上周多或少了多少；排行里「#6 ▲4」是第 6 名，比上周进步 4 名。 |
| **增、减** | 增是这周新出现的，减是上周有、这周掉出去的，写的是现在的价格。点表格上方的「增」或「减」，只看那几项。 |
| **紫卡行情的比较** | 一开始就是打开的，可以自己选和几周前比。 |

周/日价差比较本来就在比较，紫卡词条和快照纪录没有上周可比，所以这三页没有「比较」按钮。

**找不到商品或分页时**，依序检查：搜寻框、最少买单和最少卖单、最低值、周和日有没有关掉、「小页面」有没有取消勾选、「设定」里的已隐藏项目。

</details>

#### 手机版

手机第一次打开会自动用手机版，之后记住你选的版面。

- 下方固定有「页面、上一页、下一页、设定」四个按钮；手机横拿时移到右侧。
- 筛选和其他按钮收在「选项」里。上方的分页按钮可以左右滑，表格上下滑。
- 同一页有好几张表时，一次显示一张，点表格上方的表名切换。
- 周/日价差比较、交易机会榜和紫卡两页只列重点栏位，要看全部请切到电脑版。

#### 整理画面

| 想做什么 | 怎么做 | 怎么还原 |
|---|---|---|
| **隐藏商品** | 点那一列最左边的「×」。有勾选框的页面改用挑选清单。 | 「设定」里一项一项还原，或按「全部还原」 |
| **隐藏栏位** | 点表格标题旁的「栏位」 | 同一个选单的「显示全部栏位」 |
| **隐藏页面** | 点页面选单上的「×」 | 页面选单最下面 |
| **隐藏小页面** | 点上方列的「小页面 ▾」 | 同一个选单，可以只还原这一页或每一页 |
| **调整顺序** | 电脑版直接拖曳页名和分页按钮；页面只能在同一类里换位置 | 页面在选单最下面，分页在「小页面 ▾」 |

#### 设定与备份

- **语言**：每种语言有自己的网址（[简体中文](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/zh-hans/)、[繁體中文](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/zh-hant/)、[English](https://spines2517.github.io/Warframe-Platinum-Order-Analysis/en/)）。切换语言时网址会跟着变，分享出去对方看到的就是同一种语言。
- **涨跌颜色**：红涨绿跌或绿涨红跌，可以跟着语言自动切换（中文红涨、英文绿涨）。
- **词条颜色（紫卡）**：正面、负面词条有三种配色。
- **四边箭头**（电脑版）：「按钮式」有底色，点一下才打开选单；「感应式」是没有底色的小箭头，滑鼠移到左右边缘，选单就会自己滑出来；「隐藏感应式」连箭头都看不见，滑鼠移到边缘才出现，只有用滑鼠的装置可以选。
- **滑鼠图示**：换成不同图案，滑杆调整背光，只在这个网页里有效。
- **备份**：设定只存在这台装置的这个浏览器。用「汇出备份」和「汇入备份」搬到别的装置，包含隐藏的项目、页面顺序、挑选清单、筛选、颜色和箭头样式；语言、字体大小、滑鼠图示、图钉和手机版／电脑版要重新设定。
- **重设所有设定**：按封面「使用指南」下面的按钮。会先跳出确认画面，「是」要等 3 秒才能按，按了就回到第一次打开的样子，只保留语言。挑选清单也会清掉，想留着就先汇出备份。
- **回报问题与建议**：在「设定」最下面，不用登入就能送出，会附上网站版本、资料时间和浏览器版本。想附图片，用表单下面的链接开启 Google 表单（需要登入 Google）。

---

### 各页面说明

每个页面标题左边都有一个圆圈 **i**：电脑版鼠标移上去、手机版点一下，就会说明这一页怎么看，以及买家和卖家各该看哪一栏、哪个价格。以下是各页的用途：

| 页面 | 用途与看法 |
|---|---|
| **封面** | 显示本周日期范围，以及免责声明与署名。「**使用指南**」按钮会打开完整的操作说明，下面的「**重设所有设定**」可以回到第一次打开的样子。 |
| **本周重点** | 列出**全部商品**。用「挑选模式」勾选想追踪的，再切到「本周清单」只看你挑的，依勾选的顺序排列。「作者清单」是作者这周选的商品，你还没勾选时会先显示这份；旁边的选单可以看过去几周。 |
| **新商品** | 7 天内第一次有人挂单的商品，天数可以自己改。挂单少、价格还在变，数字先当参考。 |
| **Prime重生** | Prime 战甲、武器和核桃，包含一套与各部件。用「挑选模式」勾出想看的，切到「本期清单」只看那些。 |
| **概览** | 把声望、平原资源、豆卡、兑换、荧尘等最重要的排行并排放在一页，一页看完。 |
| **商品总览** | 先看每种入手方式有多少商品，再查单一商品怎么取得，对照买卖单数与价差判断好不好卖。输入文字就能找到含有该字的入手方式再点选，并可用「栏位」暂时隐藏不看的栏。「搜寻标签」可以加多个标签或入手方式，也可以排除；点表格里的小方框就会加进去。 |
| **集团声望** | 各集团声望商品。「每白金/声望」＝换到 1 白金要花多少声望，**越小越划算**。有 0 等／满等排行与各入手方式最佳项。 |
| **豆卡** | MOD／赋能与核心（endo）的换算。「每白金换豆子」给**买家**看（每花 1 白金可换到多少豆子，按最低卖价买）；「每白金投入豆子」给**卖家**看（赚 1 白金需先投入多少豆子升级，按最高买价卖）。分每日／每周、仅十等等多种表，另有核心换算表。 |
| **平原资源** | 各平原（地球、金星、火卫二）的挖矿与捕鱼、渡域捕鱼，以及保育活动等资源行情。价格高且买单多的，才卖得掉。 |
| **储藏箱** | 各储藏箱的抽取机率、买卖价与期望值。期望值＝开一次平均能卖到的白金。 |
| **任务奖励** | 各种任务、轮次、赏金与入侵的奖励：官方掉落机率（赏金等机率不固定的留空）、买卖价与期望值。期望值＝拿到一次该轮奖励平均能卖到的白金，未计入核心、信用点与遗物。 |
| **敌人掉落** | 分成一般敌人与特殊敌人（头目等）：打倒一只的掉落机率、掉落的敌人、买卖价与期望值。同一商品有多种敌人会掉时列出机率最高的那种，查不到机率的留空。 |
| **紫卡行情** | 官方每周公布的紫卡**成交**中位数，分未洗与已洗，和 1～N 周前比（默认 4 周）。分页有热门武器、已洗涨价、已洗跌价、热度上升，以及「各类开出价」：把同类武器放在一起，估计一张未开的紫卡开出来值多少。每把武器有走势小图；可以依武器类型筛选，涨跌榜的涨跌幅与已洗价门槛可以自己调。点武器名会开启市场上那把武器的紫卡，便宜的排前面。资料是每周一公布的前一周成交价，仅供参考，不是即时价格。 |
| **紫卡词条** | 每把武器在 warframe.market 的紫卡挂单上，各种词条出现的比例，每周统计一次；正面、负面分开算，各显示几项可以改（默认 5）。只列挂单至少 1000 张的武器，找不到就把「最少挂单」调低。点词条，会开启加上那个词条条件的搜寻。这是市场挂单统计，不代表推荐词条。 |
| **兑换** | 各种兑换商品的「价格/兑换」与「价格/每小时」排行，越高越赚；有周与日两种基准。 |
| **荧尘** | 赋能组合包（Vosfor Packs）的期望值与每兑换数的白金价值。 |
| **午夜电波** | 用电波币换的商品，「白金/每电波币」越高越划算。勾选想换的，会算出总花费；换期时按「清空本期」。「作者清单」列的是这周换得到的商品，不是推荐。 |
| **虚空商人** | Baro Ki'Teer 的商品，「白金/杜卡德」越高越划算。「上次带来」是最近一次带来的日期与距今天数，不含 TennoCon 特别场；资料来自作者清单与 [Warframe WIKI](https://wiki.warframe.com/w/Baro_Ki%27Teer)。勾选后会算出总花费，换期时按「清空本期」。 |
| **周/日价差比较** | 比较今天与 N 天前（或那几天的中位数）的价格，找涨跌特别大的商品，并附走势小图。可以选商品类别、买单或卖单、区间天数和最低基准价。每张表只列前 100 名。 |
| **交易机会榜** | 升级利润榜、供需失衡榜、转手利润榜、价格区间位置、稳定度榜。可以选商品类别、资料基准和最低价格，每张表只列前 100 名。数字仅供参考，**下单前请再核对买卖单数**。 |
| **快照纪录** | 每一次抓到的全部商品，直接列出当时的挂单。默认是最新一次，可以从清单选更早的纪录；没有取中位数也没有整理，所以会看到乱挂的极端价格；0 代表没有挂单。 |

#### 「贴上名单」怎么用

在本周重点、Prime重生、午夜电波、虚空商人的「挑选模式」点「贴上名单」，把商品名贴进去：

- 分隔方式：**换行、逗号、句号、顿号、分号**都可以，中英文符号皆可。
- 商品名要和网站上的名称一致，繁体、简体、英文名都认得。
- 按「套用并显示清单」就会把名单里的商品全部勾选，找不到的名称会列出让你检查。
- 每行一个名称最保险（有些名称可能含句号）。

---

### 常见问题

**价格为什么和游戏内不一样？**
网站显示的是每天抓两次的**挂单价**，不是成交价（紫卡行情除外），而且只算抓资料当下在游戏中的玩家。周价是近 7 天的加权中位数，越近的日子影响越大。实际交易请以游戏内与 warframe.market 为准。

**为什么有些价格高得很夸张？**
只有一两个人挂单时，价格可能是乱开的。挂单越少，数字越不准，请一起看挂买单总数和挂卖单总数。快照纪录是没有整理过的原始挂单，最容易看到这种价格。

**某个商品为什么没有入手方式或名称怪怪的？**
入手方式与多语言名称是人工维护的对照表（`manual/`），新商品可能还没补上。欢迎用网站「设定」最下面的表单或 Issue 范本回报，或直接在 GitHub 上编辑对照表送出修改。

**为什么有些商品没有价格？**
没有买单或卖单、或刚上架资料太少的商品，会显示空白或 0。0 代表没有人挂单，不是卖 0 白金。可以用「最少买单」和「最少卖单」滤掉。

**设定会跟着我走吗？**
不会，设定只存在你自己的浏览器，换电脑或清除资料就会回到默认。可以用「设定」里的备份搬移，包含哪些内容请看上面的「设定与备份」。

**画面和这里写的不一样？**
你开的可能是旧版。网站有新版时会跳出提示，按「更新」就会换成新版，也可以自己重新整理网页。版本号在「设定」下方，r 后面的数字越大越新。

### 专案如何运作

![专案运作流程图](docs/img/flow-sc.png)

- `data.js` 是目前的资料，`history.js` 是历史价格，`prev.js` 是上周的资料（给「比较」用），`snaps/` 是快照纪录页读的每一次原始挂单。新的快照会自动提交回仓库。
- 资料夹：`data/snapshots/` 是原始快照；`legacy/` 是 2026-12-07 以前从试算表汇出的历史价格；`manual/` 是需要人工维护的对照表（商品入手方式、声望、豆卡换算、兑换、语言对照等，皆为 CSV，可直接在 GitHub 网页上编辑）；`scripts/` 是建置与检查脚本。
- 商品名称、入手方式名称一律依 `manual/lang_table.csv` 与 `manual/src_names.csv`，建置时不自动翻译。表上没有的新商品会列在 `待處理清單.txt`。
- 手动维护表的格式、游戏大更新后的固定流程、在自己电脑上建置，请看 **[docs/usage.md](docs/usage.md)**。

### 开发进度

- [x] 自 WFM 汇入 API 并解析、筛选所有可交易商品。
- [x] 买家最高出价、卖家最低出价，MOD 与赋能的 0 级／满级价格。
- [x] 每次抓取都留下快照，追踪价格浮动与历史。
- [x] 不依赖 Google 试算表，直接产生网站（2026/12）。
- [x] 网站：多页面行情分析、繁／简／英切换、可自订页面顺序与隐藏。
- [x] 手机版、紫卡页面、和上周比较、使用指南与回报表单。
- [x] 透过 GitHub Pages 提供公开网址。
- [ ] 持续补齐新商品的入手方式与语言对照。
- [ ] 依使用者回馈改进页面与计算方式。

早期版本曾以 Google 试算表呈现资料，范例试算表仍保留在这里（由作者手动更新，不定期）：
https://docs.google.com/spreadsheets/d/1TZPekd6nKtRvn-XKJZZuaH5CjNNGzfw1nH9nnqYwtzo/edit?usp=sharing

### 如何贡献

- **回报错误或建议**：最快的是网站「设定」最下面的表单，不用登入。有 GitHub 帐号也可以到 **Issues** 选范本（商品资料有误、程式错误、功能建议）。
- **补对照表**：`manual/` 里的 CSV 可以直接在 GitHub 网页编辑，改完送出 Pull Request。商品与入手方式名称请依 `manual/lang_table.csv`、`manual/src_names.csv`，不要自行翻译。
- **安全性问题**：请见 [SECURITY.md](SECURITY.md)，请私下回报。

### 致谢

资料来自 [warframe.market](https://warframe.market) 的公开 API。Warframe 为 Digital Extremes Ltd. 的商标，本专案与其无隶属关系。

### 授权

[MIT License](LICENSE) © 2026 小刺 Spines（Howard Lin）

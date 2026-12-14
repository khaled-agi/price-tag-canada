# Price Tag Canada

An interactive explainer that shows what inflation means at the checkout, using Statistics Canada prices for everyday products from 2000 to 2026.

**The point:** "inflation is down" doesn't mean your groceries got cheaper. Inflation is how fast prices rise; when it falls to 2.4%, prices keep rising, just more slowly. This site makes that visible with real shelf prices.

## What's on the page

- **The hook.** "Inflation is cooling. So why is everything still so expensive?" with a one-month household bill (groceries and eating out, home, energy, getting around and services) priced in 2000, 2010, 2019, 2021 or last year against November 2026, and bars showing where the extra dollars went and which lines got cheaper.
- **Open the bill.** Four tabs, 20 bill lines. Each line shows its change against all prices, a chart since 2000, and the documented drivers that pushed it up, held it down or cut both ways, with sources. Each tab ends with a deeper panel: the 12-item grocery bag; a new home split into building and land (New Housing Price Index) plus the first-time buyer GST rebate; the power grid and data centres; and the lines that got cheaper on purpose (child care, phone plans).
- **Rules on your bill.** Every government decision behind a line (taxes, subsidies, interest rates, trade, immigration levels, city budgets, competition and regulation), sorted into "brought prices down", "pushed prices up" and "cut both ways", without judging which were worth it.

- **The speed and the distance.** The price level (what $100 of January 2000 shopping costs now) next to the inflation rate. The bars shrink, but the line keeps climbing.
- **The shelf.** 18 everyday items: milk, eggs, bread, butter, ground beef, chicken, bananas, apples, potatoes, sugar, coffee, flour, pasta, peanut butter, canned soup, bacon, toothpaste and gasoline. Use the year slider to see each price, compared with overall inflation and with minutes of work at the average wage.
- **Every price.** All 110 items in StatCan's average-price table, plus gasoline, diesel and home heating oil (113 in all). Search, filter by aisle and sort. Each row shows a 2017–2026 sparkline, the October 2026 price, and the change since October 2025 and October 2017 next to overall inflation, so you can see how wide the spread is behind one headline number. Tap any row for its full chart and documented price drivers.
- **Hover anything.** Hovering a price chart shows a price tag for that month (price, date, the CPI-pace price, and any event in progress). Hovering an event marker shows a short summary, the before-and-after price, and a link down to the full story and sources.
- **Why prices moved.** 65 documented events (disease, weather and harvests, war, government policy, trade and tariffs, supply management, markets, competition, supply chains and data changes) shown as markers on each item's price chart, with a bar for each event showing how much the price moved in the months after it compared with overall inflation. Every event links to its source. A chart for each item shows every year's change, up or down, and marks the big moves as explained (✓) or not yet explained (?).
- **Quiet forces.** Indirect drivers that push on many prices at once (the loonie, trucking, packaging, shrinking packages, grocery competition, demand surges), with sources. Big moves with no documented cause get an automatic read: did the move reverse the next year (likely a short-lived swing) or last?
- **Laws and rules we checked.** Every tax, regulation and policy reviewed: the ones with a visible price effect are events on the charts (carbon charge, provincial and federal fuel-tax cuts, Clean Fuel Regulations, milk price-setting, tariffs, bread price-fixing); the ones without a clear effect on these items are listed with sources and the reason (GST/HST holiday, minimum wages, the tariff on Russian fertilizer, grocery competition).
- **Tariffs and other shocks.** What happened to shelf prices around each tariff fight since 2018 (Canada's 2018 and 2025 counter-tariffs and their removal, steel tariffs and food cans, China's tariffs on canola and pork), item by item, next to inflation. Any other event can be viewed the same way.
- **At the till.** A calculator that turns a percentage into a price tag, including compounding and Canada's actual inflation since any year.
- **Your mix.** How the headline rate hides very different changes: gas, rent, groceries, cell plans and more.
- **Paycheques.** Wages compared with prices since 2000.
- **Myths.** Five common misunderstandings, answered with data.

## Data sources (Statistics Canada)

| Table | What | Used for |
|---|---|---|
| [18-10-0002-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000201) | Monthly average retail prices, 1995–2022 | Item prices 2000–2016 |
| [18-10-0245-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810024501) | Monthly average retail prices, 2017 onward | Item prices 2017–Oct 2026 |
| [18-10-0001-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000101) | Gasoline (Canada); diesel and home heating oil (Toronto) | Gas 2006–Nov 2026; diesel and heating oil 2000–Nov 2026 |
| [18-10-0004-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401) | Consumer Price Index | All-items CPI and components |
| [18-10-0005-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000501) | Consumer Price Index, annual averages | Household bill lines 2000–2025 |
| [11-10-0222-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1110022201) | Survey of Household Spending | 2019 spending per household for the bill |
| [18-10-0205-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810020501) | New Housing Price Index | New homes: house vs land |
| [14-10-0064-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1410006401) | Average hourly wage | Wages 2000–2025 |

Reproduced and adapted from Statistics Canada under the [Statistics Canada Open Licence](https://www.statcan.gc.ca/en/reference/licence). The event explanations cite news and government sources, linked on each card.

## Method notes

- **Two surveys, joined.** StatCan replaced its older average-price table in 2017. Where both exist (2017), their price levels differ for some items. Pre-2017 prices are multiplied by a per-item link factor so the two series meet in 2017. The page shows each factor and can display the original numbers.
- **Package sizes.** Coffee (300 g → 340 g) and peanut butter (500 g → 1 kg) are scaled to today's size.
- **Average prices are not the CPI.** They track a typical size across brands and stores, so they move with sales, seasons and changing shopping habits. The CPI adjusts for quality and size; these averages don't.
- **January 2024 sample change.** StatCan added more grocers to table 18-10-0245-01 and advises caution when comparing across that month.
- **Quarterly readings for most of the 110 items.** To keep the page light, 75 of the items in table 18-10-0245-01 are stored as January, April, July and October readings (the October-to-October comparisons use real October values). The 35 items with monthly detail are the shelf items and the items with documented events. StatCan publishes all of them monthly.
- **Diesel and heating oil** are Toronto prices; StatCan publishes these by city, not as a national average. StatCan often repeats the last heating-oil price through the summer months.
- **Event effects.** The price change shown next to each event is measured over a fixed window from StatCan's data. It includes everything else that happened in those months, so it isn't a precise estimate of that one event's effect.
- **The household bill** keeps 2019 quantities fixed and reprices each line with its own CPI component, so it shows price changes only. Rent, mortgage and child care are averages over all households (renters pay no mortgage, owners no rent). The mortgage line follows the mortgage interest cost index, so it shows the pressure at renewal rather than the payment of a locked-in owner. Repairs use the homeowners' replacement cost index; internet starts in 2003.
- **"Big move"** means the yearly average price changed by 8% or more, or differed from overall inflation by 7 points or more.

## Project layout

```
index.html              built page (open directly or serve with GitHub Pages)
src/page.html           page template (HTML, CSS, JS)
src/events.js           price-driver events with sources
src/bill.html           household bill section (markup and styles)
src/bill.js             household bill: drivers, rules board and charts
data/raw_bill.txt       CPI components, annual 2000–2025 plus Nov 2026, and New Housing Price Index
data/bill.json          household bill dataset used by the page
scripts/build_bill.py   raw_bill.txt + 2019 spending → data/bill.json (run by build_page.py)
data/raw_old.txt        StatCan extract, table 18-10-0002-01
data/raw_new.txt        StatCan extract, tables 18-10-0245-01, 18-10-0001-01, 18-10-0004-01
data/raw_all_a.txt      StatCan extract, table 18-10-0245-01, more items monthly
data/raw_all_q.txt      StatCan extract, table 18-10-0245-01, remaining items (Jan/Apr/Jul/Oct)
data/raw_fuel.txt       StatCan extract, table 18-10-0001-01, diesel and heating oil, Toronto
data/data.json          cleaned, linked dataset used by the page
data/all.json           every product, used by the Every price section
scripts/build_data.py   raw extracts → data/data.json
scripts/build_all.py    raw extracts → data/all.json
scripts/build_page.py   template + data + events → index.html
scripts/audit.py        lists each item's big yearly moves and whether an event covers them
```

Rebuild:

```bash
python3 scripts/build_data.py
python3 scripts/build_all.py
python3 scripts/build_page.py
```

## Ideas for next steps

- Pull fresh data each month from Statistics Canada's Web Data Service with a GitHub Action.
- Add a province map of prices (the 2017+ table has province-level data).
- Add a "build your basket" personal inflation view.
- Add a French version.
- Add contributions to inflation (each category's weight × its price change).

## Testing

`tests/qa.py` (Playwright) clicks through every feature on desktop and phone sizes: navigation, the household bill (years, sections, all 20 lines with sourced drivers, tab keys, inside panels, every rule card), shelf controls, all 18 shelf dialogs, all 113 explorer dialogs, hover price tags, event hover cards, every Why-picker item, every timeline dot, every event in the lens, calculator, and checks for JavaScript errors.

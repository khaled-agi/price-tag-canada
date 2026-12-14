# Price Tag Canada

An interactive explainer that shows what inflation means at the checkout, using Statistics Canada prices for everyday products from 2000 to 2026.

**The point:** "inflation is down" doesn't mean your groceries got cheaper. Inflation is how fast prices rise; when it falls to 2.4%, prices keep rising, just more slowly. This site makes that visible with real shelf prices.

## What's on the page

Five chapters, each split into tabs so the page stays short:

0. **The hook.** The headline sits next to a month of groceries for a typical household (the same cart that feeds the bill), priced in any year vs October 2026, in dollars or in minutes of work at the average wage, with “did pay keep up?” numbers. Then one chart: the speed (inflation rate) vs the distance (price level).
1. **Your whole month.** The full household bill, typical or your own, with where the extra dollars went, hours of work, and **what’s next to 2030**: the month grown at the 2% target and at today’s pace, plus scheduled changes (the fuel excise tax returning in 2027, the grocery benefit top-up, tightening fuel rules). **My own bill:** switch the receipt to “My own bill”, type a postal code, whether you rent or own, and your monthly amounts over the grey typical ones; each line is compared with the typical household like yours in your province (StatCan Survey of Household Spending 2023, by home type, brought to today's prices), split into what it cost in the chosen year vs what higher prices added, with your own inflation rate. Nothing typed leaves the browser. "Inflation is cooling. So why is everything still so expensive?" A typical household month (groceries and eating out, home, energy, getting around and services) priced in 2000, 2010, 2019, 2021 or last year vs November 2026, with bars showing where the extra dollars went and which lines got cheaper. Each of the 20 lines opens a chart and sourced drivers (pushed up / held down / cut both ways), including who decided and the trade-off for government decisions. The **Groceries line is your own cart**: change quantities or add any of 110 items and the bill, the header total and the fraud estimate update. Home shows a new house split into building vs land; Energy covers data centres and grid growth.
2. **What moved it.** Item by item (events behind each price), a timeline of 65 events, tariffs and any event before/after, **fraud and theft** hidden in prices (insurance fraud, car theft, grocery theft, scams), and the quiet forces.
3. **Rules: passed and proposed.** Every government decision behind a bill line, sorted by what it did to prices, with who decided and the trade-off; **14 proposals from every side** (federal government, opposition parties, provinces, watchdogs and industry) with status, effect on your bill, what supporters and critics say, and sources; plus rules checked with no visible effect.
4. **Check any price.** The 18-item shelf with a year slider, and all 113 prices with search and sort. Any item can be added to your cart from its detail view.
5. **Your numbers.** What a percentage does at the till, your inflation mix, and wages vs prices.

Myths and data notes close the page.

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
| [11-10-0225-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1110022501) | Household spending by housing tenure | "Typical" for renters and owners in the own-bill tool |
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
- **Own-bill benchmarks** take Canada's 2023 spending for your home type and scale it by your province's ratio to Canada for that line (all households), then reprice to November 2026 with the line's CPI. Postal codes give the province only. Lines with no provincial figure (public auto insurance provinces, some heating fuels) use Canada.
- **Your cart** is priced at StatCan average shelf prices (October 2026 for now, yearly averages for past years; items with no average in a past year are estimated with the food price index). The rest of food-from-stores spending (2019 average minus the typical cart) moves with the food CPI.
- **Fraud figures** are rough industry and police estimates from different years and are shown as upper bounds.
- **The household bill** keeps 2019 quantities fixed and reprices each line with its own CPI component, so it shows price changes only. Rent, mortgage and child care are averages over all households (renters pay no mortgage, owners no rent). The mortgage line follows the mortgage interest cost index, so it shows the pressure at renewal rather than the payment of a locked-in owner. Repairs use the homeowners' replacement cost index; internet starts in 2003.
- **"Big move"** means the yearly average price changed by 8% or more, or differed from overall inflation by 7 points or more.

## Project layout

```
index.html              built page (open directly or serve with GitHub Pages)
src/page.html           page template (HTML, CSS, JS)
src/events.js           price-driver events with sources
src/bill.html           household bill section (markup and styles)
src/bill.js             household bill: drivers, cart, own-bill tool, rules, proposals, fraud
data/raw_bench.txt      2023 spending by province and by home type
scripts/build_bench.py  raw_bench.txt → data/bench.json (run by build_page.py)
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

`tests/qa.py` (Playwright) clicks through every feature on desktop and phone sizes: navigation, the household bill (years, sections, all 20 lines with sourced drivers, tab keys, inside panels), the grocery cart feeding the bill, every rule card, proposals and filters, the fraud panel, chapter tabs and in-page links, shelf controls, all 18 shelf dialogs, all 113 explorer dialogs, hover price tags, event hover cards, every Why-picker item, every timeline dot, every event in the lens, calculator, and checks for JavaScript errors.

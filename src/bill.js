/* ---------- the household bill ---------- */
{
const B=JSON.parse(document.getElementById('B').textContent);
const SEC=[['food','Groceries & eating out','Groceries'],['home','Home','Home'],['energy','Energy','Energy'],['move','Getting around & services','Getting around & services']];
const secName=k=>SEC.find(s=>s[0]===k)[1];
const SRC=[['Statistics Canada: CPI annual averages','https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000501']];
/* Each driver: d = up | down | both; ev = an event from the timeline, or y/t/x/s written here; r = the kind of rule, if a government decision. */
const DRV={
 groc:[{ev:'ukraine22',d:'up'},{ev:'costs22',d:'up'},{ev:'flu22',d:'up'},{ev:'herd24',d:'up'},{ev:'cdc22',d:'up',r:'Supply management'},
  {k:'grocmargin',d:'up',r:'Competition',y:'2017–2022',t:'Grocers’ margins crept up',x:'Five big grocers dominate. The Competition Bureau found their food margins rose 1 to 2 percentage points from 2017 to 2022, roughly $1 to $2 of every $100, and recommended more competition and clearer unit pricing. Grocers say their profits stayed modest.',s:[['Competition Bureau: Recommendations for the grocery industry','https://www.canada.ca/en/competition-bureau/news/2023/06/competition-bureau-makes-recommendations-to-promote-competition-in-canadas-grocery-industry.html']]},
  {ev:'tariff25',d:'up',r:'Trade'},{ev:'tariffoff25',d:'both',r:'Trade'},{ev:'olive25',d:'down'}],
 rest:[{k:'restup',d:'up',y:'2000–2026',t:'Never cheaper, not once',x:'Restaurant prices rose every year since 2000; even their slowest year, 2013, was +1.5%. Restaurants buy the same food as the grocery aisle, then add wages, rent and energy.',s:SRC},
  {k:'gsthol',d:'down',r:'Tax',y:'Dec 2024 – Feb 2025',t:'Two-month GST/HST holiday',x:'From December 14, 2024 to February 15, 2025, Ottawa took GST/HST off restaurant meals, snacks, children’s clothing, toys and a few other items. The relief was temporary: the tax came back on February 16.',s:[['Government of Canada: GST/HST holiday tax break','https://www.canada.ca/en/services/taxes/child-and-family-benefits/gst-hst-holiday-tax-break.html'],['Global News: The tax holiday begins','https://globalnews.ca/news/10914571/canada-tax-holiday-begins/amp/']]}],
 rent:[{k:'pop23',d:'up',r:'Immigration levels',y:'2022–2023',t:'Record population growth, record-low vacancy',x:'Canada’s population grew at its fastest pace since 1957. In 2023 only 1.5% of rental apartments were empty, the lowest since CMHC started counting in 1988, and two-bedroom rents rose a record 8%.',s:[['CMHC: Vacancy rate reaches new low','https://www.cmhc-schl.gc.ca/media-newsroom/news-releases/2024/canadas-vacancy-rate-reaches-new-low-demand-outpaces-supply'],['TD Economics: Rent outlook','https://economics.td.com/ca-rent-outlook']]},
  {k:'own23',d:'up',y:'2023',t:'Buying got harder, so more people rented',x:'As owning became less affordable, more households stayed in rentals. Fewer than 40,000 purpose-built rentals were finished in 2023, while more than a million newcomers arrived.',s:[['RBC: It’s never been harder to rent in Canada','https://www.rbc.com/en/thought-leadership/economics/canadianhousing/special-housing-reports/its-never-been-harder-to-rent-in-canada-vacancy-rates-fall-to-35-year-low/']]},
  {k:'pop25',d:'down',r:'Immigration levels',y:'2024–2026',t:'Lower immigration targets and a wave of new condos',x:'Ottawa cut targets for students and temporary workers, and many new condos came up for rent. Asking rents for new leases fell 3.1% in 2025 and were still falling in late 2026. But this line counts every tenant, and rents for people staying put kept rising.',s:[['CTV / Rentals.ca: Asking rents fell every month of 2025','https://www.ctvnews.ca/business/article/average-asking-rents-in-canada-fell-year-over-year-every-month-of-2025-report/'],['Global News: 24 months of falling asking rents','https://globalnews.ca/news/12091033/rent-canada-falling-24-months/'],['RBC: Relief for in-place tenants remains limited','https://www.rbc.com/en/economics/canadian-analysis/featured-analysis/insights/canadas-population-downturn-rising-supply-to-keep-apartment-rents-in-check/']]}],
 mort:[{k:'rate20',d:'both',r:'Interest rates',y:'2020–2021',t:'Emergency rate cut to 0.25%',x:'In March 2020 the Bank of Canada cut its rate to 0.25% to make borrowing cheaper and encourage spending. Mortgage interest costs fell 7.7% in 2021. But cheap loans also fed demand for houses: new-home prices rose 10.3% in 2021, the most since 1989.',s:[['CBC: Bank of Canada makes another emergency cut','https://www.cbc.ca/lite/story/1.5512098'],['Statistics Canada: New Housing Price Index, December 2021','https://www150.statcan.gc.ca/n1/daily-quotidien/220121/dq220121b-eng.htm'],['Statistics Canada: New Housing Price Index, February 2021','https://www150.statcan.gc.ca/daily-quotidien/210318/dq210318d-eng.htm']]},
  {k:'rate23',d:'up',r:'Interest rates',y:'2022–2023',t:'Rates raised to 5% to fight inflation',x:'The Bank of Canada raised its rate from 0.25% to 5% by July 2023. Mortgage interest costs jumped 28.5% in 2023 alone. The Bank noted that shelter inflation stayed high mostly because of mortgage interest and rent: the medicine for inflation showed up as one of its biggest parts.',s:[['Bank of Canada: Annual Report 2023, monetary policy','https://bankofcanada.ca/?p=236525']]},
  {k:'rate25',d:'down',r:'Interest rates',y:'2024–2025',t:'Rates cut back to 2.25%',x:'Cuts began in June 2024 and reached 2.25% in October 2025. This line is still higher in late 2026 than in 2024, though. Our read: the index covers every mortgage, and many people are only now renewing loans taken at 2020–21 lows.',s:[['Bank of Canada: Policy rate lowered to 2¼%','https://www.bankofcanada.ca/2025/10/fad-press-release-2025-10-29/'],['Bank of Canada: Annual Report 2024','https://www.bankofcanada.ca/publications/annual-reports-quarterly-financial-reports/annual-report-2024/monetary-policy/']]}],
 ptax:[{k:'ptax24',d:'up',r:'City budgets',y:'2024',t:'Cities fill budget gaps',x:'Property tax is the main money tool cities control. Toronto raised its residential rate 9.5% in 2024, its biggest increase since 1998, to close a $1.8-billion shortfall. Across Canada, this line has gone up every year since 2000.',s:[['CBC: Toronto approves 9.5% property tax hike','https://www.cbc.ca/1.7114394'],['CBC: Chow’s first budget proposes 9.5%','https://amp.cbc.ca/lite/story/1.7101441']]}],
 hins:[{k:'hins',d:'up',y:'2019–2025',t:'Floods, fires and hail',x:'Home insurance premiums rose 45% from December 2019 to December 2025, more than twice overall inflation (21%), as extreme-weather claims piled up. Rebuilding also got pricier: home repair and maintenance costs rose 19%.',s:[['Statistics Canada: Extreme weather impacts on consumers and insurers','https://www150.statcan.gc.ca/n1/pub/11-621-m/11-621-m2026007-eng.htm'],['Statistics Canada: What’s driving premiums higher?','https://www150.statcan.gc.ca/n1/pub/11-627-m/11-627-m2026026-eng.htm']]}],
 build:[{k:'lumber21',d:'up',y:'2020–2021',t:'The lumber shock',x:'Sawmills cut output early in the pandemic, then home building and renovations boomed. Softwood lumber prices more than doubled in a year, and building a single-detached home cost a record 22.5% more in 2021.',s:[['Statistics Canada: Prices through the supply chain, softwood lumber','https://www150.statcan.gc.ca/n1/pub/62f0014m/62f0014m2022011-eng.htm'],['Statistics Canada: Softwood lumber up 118.9%','https://www150.statcan.gc.ca/n1/daily-quotidien/210506/dq210506b-eng.htm']]},
  {k:'build23',d:'down',y:'2023–2026',t:'Building costs level off',x:'With lumber back down, the cost of replacing a house has edged lower each year since 2023. It is still well above 2019.',s:SRC}],
 furn:[{k:'furn00',d:'down',y:'2000–2019',t:'Two decades of cheaper furniture',x:'Furniture cost 8% less in 2019 than in 2000, while prices overall rose 43%.',s:SRC},
  {k:'ship22',d:'up',y:'2021–2022',t:'Shipping costs explode',x:'One furniture retailer said a container from Asia that used to cost US$4,000 now cost about US$20,000. Furniture prices rose 11.6% in 2022.',s:[['CBC: Inflation jumps to 6.7%','https://www.cbc.ca/lite/story/1.6424388'],['Statistics Canada: CPI 2022 annual review','https://www150.statcan.gc.ca/n1/daily-quotidien/230117/dq230117b-eng.htm']]},
  {k:'sofa21',d:'up',r:'Trade',y:'2021',t:'Tariffs on imported sofas',x:'Canada put tariffs on upholstered furniture from China and Vietnam in May 2021. StatCan said they contributed to a 22.7% rise in that category; the Retail Council of Canada objected to that wording.',s:[['Statistics Canada: CPI, May 2022','https://www150.statcan.gc.ca/n1/daily-quotidien/220622/dq220622a-eng.htm'],['BNN Bloomberg: Retail Council responds','https://www.bnnbloomberg.ca/furniture-price-inflation-could-ve-been-controlled-retail-council-1.1696419']]},
  {k:'furn23',d:'down',y:'2022–2023',t:'Supply chains heal',x:'Furniture inflation slowed through late 2022 as shipping costs and demand eased.',s:[['Statistics Canada: CPI, November 2022','https://www150.statcan.gc.ca/n1/daily-quotidien/221221/dq221221a-eng.htm']]}],
 appl:[{k:'appl00',d:'down',y:'2000–2019',t:'Appliances kept getting cheaper',x:'Fridges, washers and stoves cost 14% less in 2019 than in 2000.',s:SRC},
  {k:'appl22',d:'up',y:'2022',t:'The pandemic supply crunch',x:'Appliance prices rose 9.0% in 2022, alongside furniture, as supply chains strained.',s:[['Statistics Canada: CPI 2022 annual review','https://www150.statcan.gc.ca/n1/daily-quotidien/230117/dq230117b-eng.htm']]},
  {ev:'tariff25',d:'up',r:'Trade',hide:'shelf'}],
 elec:[{k:'fairhydro',d:'both',r:'Subsidy',y:'2017',t:'Ontario’s Fair Hydro Plan',x:'Ontario cut household electricity bills by about 25% in 2017, and Canada’s electricity prices fell 5.6% that year. Part of the cost was refinanced: Ontario’s budget watchdog estimated savings until 2027 and higher costs after that.',s:[['Ontario: 2017 Long-Term Energy Plan','https://www.ontario.ca/document/ontarios-long-term-energy-plan-2017-order-council-21202017'],['Financial Accountability Office of Ontario: Fair Hydro Plan','https://fao-on.org/en/report/Fair_hydro/']]},
  {k:'dc',d:'up',y:'2024–2035',t:'Data centres join the queue',x:'Utilities are now planning for AI data centres. Hydro-Québec expects 4.1 TWh more data-centre demand by 2032. Ontario’s grid operator expects data centres to use about 4% of the province’s power by 2035, inside a demand forecast that grows 75% over 25 years.',s:[['Canada Energy Regulator: Data-centre energy demand','https://cer-rec.gc.ca/en/data-analysis/energy-markets/market-snapshots/2024/market-snapshot-energy-demand-from-data-centers-is-steadily-increasing-and-ai-development-is-a-significant-factor.html'],['S&P Global: Electrification and data centres','https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/123024-commodities-2025-electrification-data-centers-push-canada-to-boost-procurement']]},
  {k:'dcpay',d:'both',r:'Regulation',y:'2025–2026',t:'Who pays for the new grid?',x:'Provinces are deciding whether big data centres or households carry the cost of new power. Hydro-Québec proposed charging data centres about twice what they pay now; Ontario proposed that large new data centres need approval to connect.',s:[['CTV: Hydro-Québec defends doubling data-centre rates','https://www.ctvnews.ca/montreal/article/consultants-for-hydro-quebec-defend-proposal-to-double-energy-costs-for-data-centres/'],['Gowling WLG: Power shifts in Canada’s data-centre market','https://gowlingwlg.com/insights-resources/articles/2026/power-shifts-canada-data-centre-market']]}],
 gasn:[{k:'carbongas',d:'up',r:'Tax',y:'2019–2025',t:'Carbon charge on heating gas',x:'The federal fuel charge also applied to natural gas and rose each April, reaching about 15¢ a cubic metre. About 90% of the money went back to households as quarterly rebates, which don’t show up in prices.',s:[['City of Calgary: Inflation review, April 2025','https://www.calgary.ca/content/dam/www/cfod/finance/documents/corporate-economics/inflation-review/inflation-review-2025-04.pdf'],['Finance Canada: Return of fuel charge proceeds','https://www.canada.ca/en/department-finance/programs/tax-policy/tax-credit-payment-rates-return-fuel-charge-proceeds-farmers-2024-25-2025-26.html']]},
  {ev:'ukraine22',d:'up',hide:'shelf'},
  {k:'carbongas25',d:'down',r:'Tax',y:'2025',t:'Consumer carbon price removed',x:'After the charge ended on April 1, 2025, natural gas was 14.1% cheaper than a year earlier. The rebates ended too.',s:[['Statistics Canada: CPI, April 2025','https://www150.statcan.gc.ca/n1/daily-quotidien/250520/dq250520a-eng.htm'],['Canada Revenue Agency: Canada Carbon Rebate ended','https://www.canada.ca/en/revenue-agency/services/child-family-benefits/canada-carbon-rebate.html']]}],
 oil:[{ev:'ukraine22',d:'up'},{ev:'iran26',d:'up'},{ev:'carbon25',d:'down',r:'Tax'}],
 water:[{k:'water',d:'up',r:'City budgets',y:'2000–2026',t:'Old pipes, paid for on your bill',x:'Water bills pay for pipes and treatment plants, and many are old: in Hamilton, over 20% of water and sewer mains are more than 80 years old. Cities have been moving to cover the full cost through rates. Water has gone up every year since 2000.',s:[['City of Hamilton: Water rates','https://www.hamilton.ca/home-neighbourhood/house-home/home-water-services/water-rates'],['City of Calgary: Water rates and billing','https://www.calgary.ca/water/water-utility/2027-water-rates-and-billing.html'],['Water Canada: Taking a hike','https://www.watercanada.net/?p=18999']]}],
 gas:[{ev:'carbon19',d:'up',r:'Tax'},{ev:'ukraine22',d:'up'},{ev:'provfuel22',d:'down',r:'Tax'},{ev:'cleanfuel23',d:'up',r:'Regulation'},{ev:'carbon24',d:'up',r:'Tax'},{ev:'carbon25',d:'down',r:'Tax'},{ev:'iran26',d:'up'},{ev:'excise26',d:'both',r:'Tax'}],
 car:[{k:'chips',d:'up',y:'2021–2022',t:'The chip shortage',x:'A global shortage of computer chips cut car production. New-vehicle sales fell 7.9% in 2022, and buyers in December 2021 paid 7.2% more than a year earlier. Parts and materials from steel to rubber cost more too.',s:[['Statistics Canada: New motor vehicle sales, 2022','https://www150.statcan.gc.ca/n1/daily-quotidien/230418/dq230418e-eng.htm'],['Statistics Canada: CPI, 2021 in review','https://www150.statcan.gc.ca/daily-quotidien/220119/dq220119a-eng.htm'],['CBC: Buying a car has never been more expensive','https://www.cbc.ca/lite/story/1.6873747']]}],
 cins:[{k:'theft',d:'up',y:'2018–2024',t:'The car theft wave',x:'Theft claims in Ontario rose 524% from 2018 to 2023, passing $1 billion. The Insurance Bureau of Canada estimates theft adds about $130 a year to the average Ontario premium.',s:[['Insurance Bureau of Canada: Why auto premiums rose','https://www.ibc.ca/news-insights/in-focus/top-five-reasons-auto-insurance-premiums-have-increased'],['Global News: Theft claims hit a record $1.5B','https://globalnews.ca/news/10500497/auto-theft-ibc-insurance-claims/amp']]},
  {k:'parts',d:'up',y:'2019–2025',t:'Pricier parts and repairs',x:'Car parts, maintenance and repairs cost 22.6% more in December 2025 than in December 2019, and vehicle insurance premiums rose 23.9%.',s:[['Statistics Canada: What’s driving premiums higher?','https://www150.statcan.gc.ca/n1/pub/11-627-m/11-627-m2026026-eng.htm']]},
  {k:'lockdown',d:'down',y:'2020–2021',t:'Fewer claims in lockdown',x:'With fewer cars on the road, insurers paid out less during the pandemic. Premiums fell 3.4% in 2021, then claims jumped again in 2023.',s:[['Statistics Canada: What’s driving premiums higher?','https://www150.statcan.gc.ca/n1/pub/11-627-m/11-627-m2026026-eng.htm']]}],
 transit:[{k:'transit',d:'down',y:'2019–2026',t:'The slowest-rising line',x:'Bus, subway and commuter-train fares rose about 11% since 2019, less than half as fast as prices overall. Fares are set by cities and transit agencies, and taxes cover part of the cost of each trip.',s:SRC}],
 care:[{k:'care00',d:'up',y:'2000–2021',t:'Before 2021: rising faster than prices',x:'Child care fees rose 77% from 2000 to 2021, while prices overall rose 48%.',s:SRC},
  {k:'care10',d:'down',r:'Subsidy',y:'2022–2026',t:'$10-a-day child care',x:'Under federal-provincial deals signed in 2021, fees for regulated child care were cut by at least 50% on average by the end of 2022, aiming for $10 a day by March 2026. The cost moved from parents to governments: up to $30 billion over five years.',s:[['Government of Canada: Toward $10-a-day','https://www.canada.ca/child-care'],['Government of Canada: National progress report, 2021 to 2022','https://www.canada.ca/en/employment-social-development/programs/early-learning-child-care/reports/national-progress-2021-2022.html']]}],
 phone:[{k:'cell',d:'down',r:'Competition',y:'2019–2024',t:'Price targets and a stronger fourth carrier',x:'Ottawa set targets to cut cellphone plan prices, and approved Rogers buying Shaw only alongside the sale of Freedom Mobile to Quebecor. Plan prices fell 18.2% in 2023, and cellular prices fell 26% in the year after the deals were approved.',s:[['ISED: Progress on reducing cellphone data plan prices','https://www.canada.ca/en/innovation-science-economic-development/news/2021/11/government-of-canada-continues-to-show-progress-on-reducing-prices-for-cellphone-data-plans.html'],['ISED: Prices for telecom services continue to decline','https://www.canada.ca/en/innovation-science-economic-development/news/2024/04/prices-for-telecom-services-continue-to-decline.html']]},
  {k:'cellintl',d:'both',y:'2024',t:'Cheaper, but not cheap',x:'The same government study found Canadian prices falling but still high compared with peer countries.',s:[['The Wire Report: Prices fall, remain high internationally','https://www.thewirereport.ca/2024/05/01/canadian-telecom-prices-fall-remain-high-internationally-ised-report/']]}],
 net:[{k:'net23',d:'down',y:'2023',t:'Home internet gets cheaper',x:'Home internet prices fell across all speed tiers in 2023, according to the government’s annual price study.',s:[['Cartt: ISED annual telecom price study','https://cartt.ca/?p=380618']]}]};
/* rules that are not a single bill line: shown on the rules board, they open the Home panel */
const EXTRA=[{k:'fthb',line:'house',d:'down',r:'Tax',y:'2025',t:'No GST on a first new home',x:'First-time buyers pay no GST on a new home up to $1 million, saving up to $50,000, with partial relief up to $1.5 million. It is a rebate to the buyer, so it lowers what they pay without changing the builder’s price.',s:[['Finance Canada: GST relief for first-time home buyers','https://www.canada.ca/en/department-finance/news/2025/05/gst-relief-for-first-time-home-buyers-on-new-homes-valued-up-to-15-million.html'],['Canada Revenue Agency: First-time home buyers’ GST/HST rebate','https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/gst-hst-rebates/first-time-home-buyers-gst-hst-rebate.html']]}];
const LEAD={food:'Food has risen faster than prices overall. The jump came in 2022 and 2023, and none of it came back.',
 home:'The biggest part of the bill and the most tangled: interest rates, rents, city budgets, storms and lumber all pull on different lines.',
 energy:'The jumpiest part of the bill: war, taxes and weather move it within months. The next big force is slower: a power grid that has to grow.',
 move:'The part of the bill where government decisions made the biggest difference, in both directions.'};
const YRS=[[2000,'2000'],[2010,'2010'],[2019,'2019'],[2021,'2021'],[2025,'Last year']];
let BY=2019,BT='home',BL=null;
const NOW=B.nowLabel;
const iv=(l,y)=>l.idx[y]??l.idx[l.y0];
const thenV=(l,y)=>l.m19*iv(l,y)/l.idx[2019], nowV=l=>l.m19*l.now/l.idx[2019];
const cpiY=y=>B.cpi.idx[y], cpiChg=y=>B.cpi.now/cpiY(y)-1;
const m0=v=>'$'+Math.round(v).toLocaleString('en-CA');
const yl=y=>y===2025?'2025':String(y);
const lines=k=>B.lines.filter(l=>l.sec===k);
const tot=(arr,f)=>arr.reduce((s,l)=>s+f(l),0);
const byL=id=>B.lines.find(l=>l.id===id);
function drv(o){if(o.ev){const e=EV.find(x=>x.id===o.ev);if(!e)return null;return {...o,k:o.ev,y:e.m.slice(0,4),t:e.t,x:summ(e.d),s:e.s,cat:e.cat,shelf:o.hide?null:e.id}}return o}
/* hero receipt */
$('#bYr').innerHTML=YRS.map(([y,l])=>`<button class="pill" data-by="${y}" aria-pressed="${y===BY}">${l}</button>`).join('');
let anim=null;
function renderHero(){
 $$('#bYr [data-by]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.by===BY));
 $('#bSub').textContent=`${yl(BY)} prices vs ${NOW}`;
 const S=SEC.map(([k,n])=>{const ls=lines(k);return {k,n,a:tot(ls,l=>thenV(l,BY)),b:tot(ls,nowV)}});
 $('#bRows').innerHTML=S.map(s=>`<button class="rr" data-sec="${s.k}"><span>${esc(s.n.toUpperCase())} <span class="t">›</span></span><span class="t">${m0(s.a)}</span><span>${m0(s.b)}</span></button>`).join('');
 const ta=tot(S,s=>s.a),tb=tot(S,s=>s.b),c=tb/ta-1;
 $('#bThen').textContent=m0(ta);
 const from=anim?anim.v:ta,t0=performance.now(),dur=matchMedia('(prefers-reduced-motion: reduce)').matches?0:700;cancelAnimationFrame(anim&&anim.f);anim={v:from};
 const step=t=>{const k=dur?Math.min(1,(t-t0)/dur):1,v=from+(tb-from)*(1-Math.pow(1-k,3));anim.v=v;$('#bNow').textContent=m0(v);if(k<1)anim.f=requestAnimationFrame(step)};anim.f=requestAnimationFrame(step);
 $('#bChg').innerHTML=`<span class="up">${pct(c)}</span> same month of living · all prices ${pct(cpiChg(BY))}`;
 $('#bFoot').innerHTML=`Same home, same food, same trips.<br>It costs <b>${m0(tb-ta)} more a month</b> than in ${yl(BY)}.`;
 /* where the extra went */
 const ds=S.map(s=>({...s,d:s.b-s.a})).sort((a,b)=>b.d-a.d);
 const cheap=B.lines.map(l=>({l,d:nowV(l)-thenV(l,BY)})).filter(o=>o.d<-0.5).sort((a,b)=>a.d-b.d);
 const mx=Math.max(...ds.map(s=>Math.abs(s.d)),...cheap.map(o=>-o.d));
 const bar=(lab,d,attr)=>`<button class="wb" ${attr}><span class="wl">${lab}</span><span class="wt"><i style="width:${(Math.abs(d)/mx*100).toFixed(1)}%;background:var(--${d>=0?'up':'down'})"></i></span><span class="wv ${d>=0?'up':'dn'}">${d>=0?'+':'−'}${m0(Math.abs(d))}</span></button>`;
 $('#bWhere').innerHTML=`<h4>Where the extra ${m0(tb-ta)} a month went</h4>`+ds.map(s=>bar(esc(s.n),s.d,`data-sec="${s.k}"`)).join('')+
  (cheap.length?`<h4 style="margin-top:12px">Lines that got cheaper</h4>`+cheap.map(o=>bar(esc(o.l.name),o.d,`data-sec="${o.l.sec}" data-line="${o.l.id}"`)).join(''):'');
 renderBill();
}
$('#bYr').addEventListener('click',e=>{const b=e.target.closest('[data-by]');if(b){BY=+b.dataset.by;renderHero()}});
function goSec(k,line){BT=k;BL=line||null;renderBill();$('#bill').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}
['#bRows','#bWhere'].forEach(s=>$(s).addEventListener('click',e=>{const b=e.target.closest('[data-sec]');if(b)goSec(b.dataset.sec,b.dataset.line)}));
/* tabs */
function renderTabs(){
 $('#bTabs').innerHTML=SEC.map(([k,n,short])=>{const ls=lines(k),a=tot(ls,l=>thenV(l,BY)),b=tot(ls,nowV);
  return `<button class="btab" role="tab" id="tab-${k}" aria-controls="bPanel" aria-selected="${k===BT}" tabindex="${k===BT?0:-1}" data-tab="${k}"><span>${esc(short)}</span><small>${m0(a)} → <b>${m0(b)}</b> <span class="${b>=a?'up':'dn'}">${pct(b/a-1)}</span></small></button>`}).join('');
}
$('#bTabs').addEventListener('click',e=>{const b=e.target.closest('[data-tab]');if(b){BT=b.dataset.tab;BL=null;renderBill();$('#tab-'+BT).focus()}});
$('#bTabs').addEventListener('keydown',e=>{const i=SEC.findIndex(s=>s[0]===BT);let j=null;if(e.key==='ArrowRight')j=(i+1)%4;if(e.key==='ArrowLeft')j=(i+3)%4;if(e.key==='Home')j=0;if(e.key==='End')j=3;if(j!=null){e.preventDefault();BT=SEC[j][0];BL=null;renderBill();$('#tab-'+BT).focus()}});
function renderBill(){
 renderTabs();$('#bPanel').setAttribute('aria-labelledby','tab-'+BT);
 const ls=lines(BT).slice().sort((a,b)=>nowV(b)-nowV(a));if(!BL||!ls.some(l=>l.id===BL))BL=ls.slice().sort((a,b)=>(nowV(b)-thenV(b,BY))-(nowV(a)-thenV(a,BY)))[0].id;
 const a=tot(ls,l=>thenV(l,BY)),b=tot(ls,nowV);
 $('#bLead').innerHTML=`<b>${esc(secName(BT))}: ${m0(a)} → ${m0(b)} a month since ${yl(BY)} <span class="${b>=a?'up':'dn'}">(${pct(b/a-1)})</span>.</b> ${esc(LEAD[BT])}`;
 $('#bLines').innerHTML=impactHTML(ls.map(l=>{const ta=thenV(l,BY),tb=nowV(l);return {r:{a:ta,b:tb,c:tb/ta-1,cc:cpiChg(BY)},num:null,sel:l.id===BL,attr:`data-line="${l.id}"`,title:esc(l.name),sub:(l.note?esc(l.note)+' · ':'')+'a month'+(BY<l.y0?' · from '+l.y0:'')}}));
 renderStory();renderInside();
}
$('#bLines').addEventListener('click',e=>{const b=e.target.closest('[data-line]');if(b){BL=b.dataset.line;renderBill();if(innerWidth<900)$('#bStory').scrollIntoView({behavior:'smooth',block:'start'})}});
const GROUP=[['up','▲','Pushed it up'],['down','▼','Held it down'],['both','↕','Cut both ways']];
const drvHTML=o=>`<div class="drv d-${o.d}"><div class="meta">${esc(o.y)}${o.r?` · <span class="rtag">Rule: ${esc(o.r)}</span>`:o.cat?' · '+esc(o.cat):''}</div><h4>${esc(o.t)}</h4><p>${esc(o.x)}</p><div class="srcs">Sources: ${o.s.map(([t,u])=>`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a>`).join(' · ')}</div>${o.shelf?`<button class="lnk" data-lens="${o.shelf}">See what it did to shelf prices ↓</button>`:''}</div>`;
function renderStory(){
 const l=byL(BL),ta=thenV(l,BY),tb=nowV(l),c=tb/ta-1,cc=cpiChg(BY);
 const dd=(DRV[l.id]||[]).map(drv).filter(Boolean);
 const vs=Math.abs(c-cc)<0.02?'about the same as prices overall':c>cc?'faster than prices overall':c<0?'while prices overall rose':'slower than prices overall';
 $('#bStoryHd').innerHTML=`<div class="kicker" style="margin:0">${esc(secName(l.sec))}</div><h3>${esc(l.name)}: ${m0(ta)} → ${m0(tb)} a month</h3><p class="mute" style="margin:4px 0 0;font-size:15px"><span class="${c>=0?'up':'dn'}">${pct(c)}</span> since ${yl(BY)}, ${vs} (${pct(cc)}).${l.id==='mort'?' This line follows StatCan’s mortgage interest cost index, so it shows the pressure at renewal; a household whose payment is locked in won’t see all of it yet.':''}${l.id==='rent'||l.id==='mort'||l.id==='care'?' Averaged over all households: renters pay no mortgage, owners pay no rent, most households pay no child care.':''}</p>`;
 drawLine(l);
 $('#bDrv').innerHTML=dd.length?GROUP.map(([d,ar,h])=>{const g=dd.filter(o=>o.d===d);return g.length?`<div class="dg g-${d}"><h4><span aria-hidden="true">${ar}</span> ${h}</h4>${g.map(drvHTML).join('')}</div>`:''}).join(''):'<p class="mute">No single documented event explains this line.</p>';
}
$('#bDrv').addEventListener('click',e=>{const b=e.target.closest('[data-lens]');if(b){L=b.dataset.lens;renderLens();$('#tariffs').scrollIntoView({behavior:'smooth'})}});
function drawLine(l){
 const svg=$('#bChart');svg.innerHTML='';const W=svg.clientWidth,H=+svg.getAttribute('height'),Lm=44,R=92,T=12,Bm=H-24;if(!W)return;
 const yrs=Object.keys(l.idx).map(Number).filter(y=>y>=2000).sort((a,b)=>a-b),y0=yrs[0],base=iv(l,BY),cb=cpiY(Math.max(BY,y0));
 const pts=yrs.map(y=>[y+.5,100*l.idx[y]/base]).concat([[2026.9,100*l.now/base]]);
 const cps=yrs.map(y=>[y+.5,100*cpiY(y)/cpiY(BY)]).concat([[2026.9,100*B.cpi.now/cpiY(BY)]]);
 const all=[...pts,...cps].map(p=>p[1]),lo=Math.min(...all)*.94,hi=Math.max(...all)*1.04;
 const x=t=>Lm+(W-Lm-R)*(t-y0)/(2027-y0),y=v=>Bm-(Bm-T)*(v-lo)/(hi-lo);
 for(const t of ticks(lo,hi,4)){el('line',{x1:Lm,x2:W-R,y1:y(t),y2:y(t),stroke:css('--rule')},svg);el('text',{x:Lm-6,y:y(t)+4,'text-anchor':'end'},svg).textContent='$'+t}
 for(let yy=Math.ceil(y0/5)*5;yy<=2025;yy+=W<420?10:5)el('text',{x:x(yy+.5),y:H-6,'text-anchor':'middle'},svg).textContent=yy;
 const bx=Math.max(BY,y0)+.5;el('line',{x1:x(bx),x2:x(bx),y1:T,y2:Bm,stroke:css('--mute'),'stroke-dasharray':'2 3'},svg);
 const d=a=>a.map((p,i)=>(i?'L':'M')+x(p[0]).toFixed(1)+','+y(p[1]).toFixed(1)).join('');
 el('path',{d:d(cps),fill:'none',stroke:css('--mute'),'stroke-width':2,'stroke-dasharray':'5 4'},svg);
 el('path',{d:d(pts),fill:'none',stroke:css('--ink'),'stroke-width':2},svg);
 const lp=pts[pts.length-1],lc=cps[cps.length-1];let ya=y(lp[1]),yc=y(lc[1]);if(Math.abs(ya-yc)<16){const m=(ya+yc)/2,s=ya<yc?-1:1;ya=m+s*8;yc=m-s*8}
 el('circle',{cx:x(lp[0]),cy:y(lp[1]),r:4,fill:css('--ink')},svg);
 el('text',{x:x(lp[0])+8,y:ya+4,style:'fill:var(--ink)'},svg).textContent='$'+lp[1].toFixed(0)+' this line';
 el('text',{x:x(lc[0])+8,y:yc+4},svg).textContent='$'+lc[1].toFixed(0)+' all prices';
 el('text',{x:x(bx)+(x(bx)>(W-R)*.6?-4:4),y:Bm-6,'text-anchor':x(bx)>(W-R)*.6?'end':'start'},svg).textContent=`$100 in ${Math.max(BY,y0)}`;
 const ch=el('line',{y1:T,y2:Bm,stroke:css('--mute'),opacity:0},svg),hit=el('rect',{x:Lm,y:T,width:W-Lm-R,height:Bm-T,fill:'transparent'},svg);
 hit.addEventListener('pointermove',e=>{const r=svg.getBoundingClientRect(),t=y0+(e.clientX-r.left-Lm)/(W-Lm-R)*(2027-y0);let k=0;pts.forEach((p,i)=>{if(Math.abs(p[0]-t)<Math.abs(pts[k][0]-t))k=i});
  ch.setAttribute('x1',x(pts[k][0]));ch.setAttribute('x2',x(pts[k][0]));ch.setAttribute('opacity',1);
  showTip(e,`<b>${k===pts.length-1?NOW:yrs[k]}</b><br>$100 of ${esc(l.name.toLowerCase())} in ${BY}: <b>$${pts[k][1].toFixed(0)}</b><br>All prices: $${cps[k][1].toFixed(0)}`)});
 hit.addEventListener('pointerleave',()=>{ch.setAttribute('opacity',0);hideTip()});
 svg.setAttribute('aria-label',`${l.name}: what $100 of it in ${BY} cost each year, against all prices. Now $${lp[1].toFixed(0)} vs $${lc[1].toFixed(0)}.`);
}
new ResizeObserver(()=>drawLine(byL(BL))).observe($('#bChart'));
/* the panel below each tab */
const H=B.house,hv=(k,y)=>H[k].idx[y],hc=(k,y)=>H[k].now/hv(k,y)-1;
function renderInside(){
 const box=$('#bInside');
 if(BT==='food'){
  const RC=['milk','bread','eggs','butter','beef','chicken','bananas','apples','potatoes','pasta','pb','coffee'],iNow=(2026-2000)*12+9;
  const rows=RC.map(id=>D.products.find(p=>p.id===id)).map(p=>({p,a:ann(p.s,BY),b:p.s[iNow]}));const ta=tot(rows,r=>r.a),tb=tot(rows,r=>r.b);
  box.innerHTML=`<h3>What’s in the bag</h3><p class="mute" style="font-size:15px;margin:4px 0 12px">One of each, at the Canadian average shelf price: ${yl(BY)} vs October 2026. Tap an item for its full history and the events behind it.</p>
  <div class="paper bag">${rows.map(r=>`<button class="rr" data-id="${r.p.id}"><span>${esc(r.p.name.toUpperCase())} <span class="t">${esc(r.p.size)}</span></span><span class="t">${money(r.a)}</span><span>${money(r.b)}</span></button>`).join('')}<div class="rtot"><span>TOTAL</span><span>${money(ta)}</span><b>${money(tb)}</b></div><div class="rchg"><span class="${tb>=ta?'up':'dn'}">${pct(tb/ta-1)}</span> for the same bag</div></div>
  <p style="margin-top:12px"><a href="#all">See all 113 prices ↓</a> · <a href="#why">Why each one moved ↓</a></p>`;
 }else if(BT==='home'){
  const yH=Math.max(BY,2000),c1=hc('N2',yH),c2=hc('N3',yH),c0=hc('N1',yH),mx=Math.max(Math.abs(c1),Math.abs(c2),Math.abs(c0));
  const hb=(n,s,c)=>`<div class="hb"><span class="wl">${n}<small>${s}</small></span><span class="wt"><i style="width:${(Math.abs(c)/mx*100).toFixed(1)}%;background:var(--${c>=0?'up':'down'})"></i></span><span class="wv ${c>=0?'up':'dn'}">${pct(c)}</span></div>`;
  const ex=EXTRA[0];
  box.innerHTML=`<h3>Inside the price of a new home</h3><p class="mute" style="font-size:15px;margin:4px 0 12px">Buying a home isn’t a monthly bill, so it isn’t in the total above. StatCan’s New Housing Price Index splits a new house into the building and the lot it sits on. Change since mid-${yH} (latest: October 2026):</p>
  <div class="hgrid"><div>${hb('The whole new home','house and land',c0)}${hb('The building','lumber, concrete, labour',c1)}${hb('The land','the lot, servicing, local demand',c2)}
  <p class="note">The building part jumped in 2021 and 2022 with lumber and labour, then eased; new-home prices peaked in 2022. Inside the home, furniture and appliances did the opposite for 20 years, getting cheaper until the pandemic. Their lines are in the list above.</p></div>
  <div class="drv d-down"><div class="meta">${ex.y} · <span class="rtag">Rule: ${ex.r}</span></div><h4>${esc(ex.t)}</h4><p>${esc(ex.x)}</p><div class="srcs">Sources: ${ex.s.map(([t,u])=>`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a>`).join(' · ')} · <a href="https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810020501" target="_blank" rel="noopener">Statistics Canada: New Housing Price Index</a></div></div></div>`;
 }else if(BT==='energy'){
  const e=byL('elec'),ec=nowV(e)/thenV(e,BY)-1;
  box.innerHTML=`<h3>The grid is growing. Who pays for it?</h3><p class="mute" style="font-size:15px;margin:4px 0 12px">AI data centres, electric cars and heat pumps all need more power, and new power plants and lines are paid for over decades, partly through household rates.</p>
  <div class="stats" style="margin-top:0"><div class="stat"><b class="${ec>=0?'up':'dn'}">${pct(ec)}</b><span>Household electricity since ${yl(BY)}, vs ${pct(cpiChg(BY))} for all prices. Since 2019: ${pct(e.now/e.idx[2019]-1)} vs ${pct(cpiChg(2019))}, so data centres haven’t visibly pushed it ahead yet.</span></div>
  <div class="stat"><b>4.1 TWh</b><span>Extra data-centre demand Hydro-Québec expects from 2023 to 2032.</span></div>
  <div class="stat"><b>+75%</b><span>How much Ontario’s grid operator expects power demand to grow over 25 years; data centres would use about 4% by 2035.</span></div></div>
  <p class="note">Our read: data centres are a future cost risk, not yet a line on your bill. Whether households pay depends on decisions being made now, like Hydro-Québec’s proposal to charge data centres about twice their current rate. Sources are in the electricity drivers above.</p>`;
 }else{
  const t=id=>{const l=byL(id),c=nowV(l)/thenV(l,BY)-1;return `<div class="stat"><b class="${c>=0?'up':'dn'}">${pct(c)}</b><span>${esc(l.name)} since ${yl(BY)}</span></div>`};
  box.innerHTML=`<h3>Two lines that got cheaper on purpose, two that didn’t</h3><p class="mute" style="font-size:15px;margin:4px 0 12px">Child care fees were cut with public money; phone plans fell after Ottawa pushed for competition. Car prices and insurance had no such fix: chips, theft, weather and repair costs pushed them up.</p>
  <div class="stats" style="margin-top:0;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))">${['care','phone','car','cins'].map(t).join('')}</div>`;
 }
}
$('#bInside').addEventListener('click',e=>{const b=e.target.closest('[data-id]');if(b)openItem(b.dataset.id)});
/* rules board: every government decision behind a line, sorted by direction */
const RB=new Map();
B.lines.forEach(l=>(DRV[l.id]||[]).forEach(o0=>{if(!o0.r)return;const o=drv(o0);if(!o)return;const k=o.k;if(!RB.has(k))RB.set(k,{...o,lines:[]});RB.get(k).lines.push(l)}));
EXTRA.forEach(o=>RB.set(o.k,{...o,lines:[{id:'house',name:'Buying a new home',sec:'home'}]}));
const RCOL=[['down','▼','Brought prices down'],['up','▲','Pushed prices up'],['both','↕','Cut both ways']];
$('#bRules').innerHTML=RCOL.map(([d,ar,h])=>{const g=[...RB.values()].filter(o=>o.d===d).sort((a,b)=>a.y.localeCompare(b.y));
 return `<div class="rcol g-${d}"><h4><span aria-hidden="true">${ar}</span> ${h} <small>${g.length}</small></h4>${g.map(o=>`<button class="rcard" data-sec="${o.lines[0].sec}" data-line="${o.lines[0].id==='house'?'':o.lines[0].id}" data-k="${o.k}"><span class="meta">${esc(o.y)} · ${esc(o.r)}</span><b>${esc(o.t)}</b><span class="lc">${o.lines.map(l=>esc(l.name)).join(' · ')}</span></button>`).join('')}</div>`}).join('');
$('#bRules').addEventListener('click',e=>{const b=e.target.closest('.rcard');if(!b)return;BT=b.dataset.sec;BL=b.dataset.line||null;renderBill();
 const tgt=b.dataset.line?$('#bStory'):$('#bInside');tgt.scrollIntoView({behavior:'smooth',block:'start'});
 const c=[...$$('#bDrv .drv,#bInside .drv')].find(x=>x.querySelector('h4')&&x.querySelector('h4').textContent===b.querySelector('b').textContent);if(c){c.classList.add('flash');setTimeout(()=>c.classList.remove('flash'),1600)}});
$('#rbCount').textContent=RB.size;
renderHero();
}

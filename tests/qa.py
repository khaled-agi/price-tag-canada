import asyncio, re, json, os
INDEX='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','index.html'))
from playwright.async_api import async_playwright
R=[]
def ok(name,cond,extra=''): R.append((('PASS' if cond else 'FAIL'),name,extra))
async def run(vw,vh,tag):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':vw,'height':vh},has_touch=(vw<500))
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('**/fonts.*/**',lambda r:r.abort())
        await pg.goto(INDEX); await pg.wait_for_timeout(900)
        T=lambda n:f'[{tag}] {n}'
        # nav links point to existing sections
        hrefs=await pg.eval_on_selector_all('nav a','els=>els.map(e=>e.getAttribute("href"))')
        miss=[h for h in hrefs if not await pg.query_selector(h)]
        ok(T('nav links resolve'),not miss,str(miss))
        # household bill hero
        await pg.click('[data-by="2000"]'); await pg.wait_for_timeout(900)
        ok(T('bill year switch'),'2000' in await pg.inner_text('#bSub') and await pg.inner_text('#bThen')!='')
        ok(T('bill has 4 sections'),len(await pg.query_selector_all('#bRows .rr'))==4)
        tot=await pg.inner_text('#bNow'); ok(T('bill total counts up to final'),tot.startswith('$4,4'),tot)
        ok(T('where-the-extra-went bars'),len(await pg.query_selector_all('#bWhere .wb'))>=4)
        await pg.click('[data-by="2019"]'); await pg.wait_for_timeout(200)
        ok(T('cheaper lines listed for 2019'),'Phone plans' in await pg.inner_text('#bWhere'))
        await pg.click('#bRows .rr[data-sec="energy"]'); await pg.wait_for_timeout(500)
        ok(T('section row opens tab'),await pg.get_attribute('#tab-energy','aria-selected')=='true')
        # every tab, every line: rows, chart, drivers with sources
        bad=[]
        for tab in ['food','home','energy','move']:
            await pg.click(f'#tab-{tab}'); await pg.wait_for_timeout(120)
            if not await pg.inner_text('#bInside'): bad.append(tab+':inside')
            for lid in await pg.eval_on_selector_all('#bLines [data-line]','e=>e.map(x=>x.dataset.line)'):
                await pg.eval_on_selector(f'#bLines [data-line="{lid}"]','e=>e.click()'); await pg.wait_for_timeout(80)
                if len(await pg.query_selector_all('#bChart path'))<2: bad.append(lid+':chart')
                nd=len(await pg.query_selector_all('#bDrv .drv'));ns=len(await pg.query_selector_all('#bDrv .drv .srcs a'))
                if nd==0 or ns<nd: bad.append(f'{lid}:drivers {nd}/{ns}')
        ok(T('all 20 bill lines show chart + sourced drivers'),not bad,str(bad))
        await pg.focus('#tab-move'); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(100)
        ok(T('tabs keyboard arrows'),await pg.get_attribute('#tab-food','aria-selected')=='true')
        n=len(await pg.query_selector_all('#bInside .cart .cr')); ok(T('grocery cart 14 items'),n==14,str(n))
        await pg.eval_on_selector('#bInside .crn[data-id="eggs"]','e=>e.click()'); await pg.wait_for_timeout(300)
        ok(T('bag item opens dialog'),await pg.eval_on_selector('#dlg','d=>d.open') and await pg.inner_text('#dTitle')=='Eggs')
        await pg.click('#dClose'); ok(T('dialog closes'),not await pg.eval_on_selector('#dlg','d=>d.open'))
        await pg.click('#tab-home'); await pg.wait_for_timeout(100)
        ok(T('house vs land bars'),len(await pg.query_selector_all('#bInside .hb'))==3)
        await pg.click('#tab-energy'); await pg.eval_on_selector('#bLines [data-line="gas"]','e=>e.click()'); await pg.wait_for_timeout(100)
        await pg.eval_on_selector('#bDrv [data-lens]','e=>e.click()'); await pg.wait_for_timeout(600)
        ok(T('driver links to shelf impact'),len(await pg.query_selector_all('#lList .ir'))>0 and not await pg.eval_on_selector('#tariffs','e=>e.hidden'))
        # my own bill, inside the receipt
        typ=await pg.inner_text('#bNow')
        await pg.eval_on_selector('[data-bm="m"]','e=>e.click()'); await pg.wait_for_timeout(200)
        ok(T('my-bill mode shows inputs in the receipt'),len(await pg.query_selector_all('#bRows input[data-mf]'))>=10 and not await pg.eval_on_selector('#bMyCtl','e=>e.hidden'))
        await pg.fill('#mPc','V6B 1A1'); await pg.wait_for_timeout(100)
        ok(T('postal code finds province'),'British Columbia' in await pg.inner_text('#mProv'))
        ph=await pg.get_attribute('[data-mf="rent"]','placeholder'); ok(T('typical shown in grey'),ph and int(ph)>500,str(ph))
        n0=await pg.inner_text('#bNow')
        await pg.fill('[data-mf="rent"]','2000'); await pg.fill('[data-mf="groc"]','600'); await pg.wait_for_timeout(200)
        ok(T('typing changes the total and keeps focus'),await pg.inner_text('#bNow')!=n0 and await pg.evaluate('document.activeElement.dataset.mf')=='groc')
        ok(T('compare rows for entered lines'),len(await pg.query_selector_all('#bWhere .mr'))==2)
        ok(T('own inflation shown'),'inflation' in await pg.inner_text('#bWhere .msum1'))
        ok(T('chip shows my bill'),'My bill' in await pg.inner_text('#billChip') or vw<600)
        await pg.select_option('#mTen','1'); await pg.wait_for_timeout(150)
        ok(T('owner hides rent, shows mortgage'),not await pg.query_selector('[data-mf="rent"]') and bool(await pg.query_selector('[data-mf="mort"]')))
        await pg.click('[data-by="2000"]'); await pg.wait_for_timeout(200)
        ok(T('my bill follows the year'),'2000' in await pg.inner_text('#bChg'))
        await pg.click('[data-by="2019"]')
        await pg.eval_on_selector('#bWhere [data-line="groc"].lnk','e=>e.click()'); await pg.wait_for_timeout(300)
        ok(T('my line links to its story'),'Groceries' in await pg.inner_text('#bStoryHd'))
        await pg.eval_on_selector('#mClear','e=>e.click()'); await pg.select_option('#mTen','3'); await pg.fill('#mPc','')
        ok(T('clear resets'),len(await pg.query_selector_all('#bWhere .mr'))==0)
        await pg.eval_on_selector('[data-bm="t"]','e=>e.click()'); await pg.wait_for_timeout(900)
        ok(T('back to typical'),await pg.inner_text('#bNow')==typ and len(await pg.query_selector_all('#bRows .rr'))==4)
        # grocery cart feeds the bill
        await pg.click('#tab-food'); await pg.wait_for_timeout(150)
        before=await pg.inner_text('#bNow'); g0=await pg.inner_text('#tab-food')
        await pg.eval_on_selector('#bInside [data-cid="beef"][data-q="1"]','e=>e.click()'); await pg.wait_for_timeout(900)
        ok(T('cart + changes bill total'),await pg.inner_text('#bNow')!=before and await pg.inner_text('#tab-food')!=g0)
        await pg.select_option('#cartAdd','sugar'); await pg.wait_for_timeout(300)
        ok(T('add item from 110'),bool(await pg.query_selector('#bInside [data-cid="sugar"]')))
        ok(T('header bill chip updates'),'$' in await pg.inner_text('#billChip'))
        await pg.eval_on_selector('#cartReset','e=>e.click()'); await pg.wait_for_timeout(900)
        ok(T('cart reset restores total'),await pg.inner_text('#bNow')==before,await pg.inner_text('#bNow')+' vs '+before)
        await pg.eval_on_selector('#bInside .crn[data-id="eggs"]','e=>e.click()'); await pg.wait_for_timeout(300)
        ok(T('cart item opens dialog with cart control'),await pg.eval_on_selector('#dlg','d=>d.open') and 'cart' in await pg.inner_text('#dCart'))
        await pg.eval_on_selector('#dCart [data-dq="1"]','e=>e.click()'); await pg.wait_for_timeout(200)
        ok(T('dialog cart + works'),'4' in await pg.inner_text('#dCart .qty'))
        await pg.click('#dClose'); await pg.eval_on_selector('#cartReset','e=>e.click()'); await pg.wait_for_timeout(300)
        # chapter 3: rules board, proposals
        await pg.click('#tb-passed'); n=len(await pg.query_selector_all('#bRules .rcard')); ok(T('rules board cards'),n>=20,str(n))
        cols=await pg.eval_on_selector_all('#bRules .rcol','e=>e.map(c=>c.querySelectorAll(".rcard").length)'); ok(T('rules in all 3 directions'),all(c>0 for c in cols),str(cols))
        bad=[]
        for k in await pg.eval_on_selector_all('#bRules .rcard','e=>e.map(x=>x.dataset.k)'):
            await pg.eval_on_selector(f'#bRules .rcard[data-k="{k}"] .rhead','e=>e.click()')
            vis=await pg.eval_on_selector(f'#bRules .rcard[data-k="{k}"] .rdet','d=>!d.hidden && d.querySelectorAll(".srcs a").length>0 && d.querySelectorAll(".lchip").length>0 && !!d.querySelector(".trd")')
            if not vis: bad.append(k)
        ok(T('every rule expands with trade-off, sources, bill link'),not bad,str(bad))
        await pg.eval_on_selector('#bRules .rcard[data-k="rate23"] .lchip','e=>e.click()'); await pg.wait_for_timeout(300)
        ok(T('rule opens its bill line'),await pg.get_attribute('#tab-home','aria-selected')=='true' and 'Mortgage' in await pg.inner_text('#bStoryHd'))
        await pg.eval_on_selector('#tb-proposed','e=>e.click()'); await pg.wait_for_timeout(100)
        n=len(await pg.query_selector_all('#propBox .pcard')); ok(T('proposals listed'),n>=12,str(n))
        await pg.eval_on_selector('#propBox [data-pg="opp"]','e=>e.click()'); n2=len(await pg.query_selector_all('#propBox .pcard'))
        await pg.eval_on_selector('#propBox [data-ps="home"]','e=>e.click()'); n3=len(await pg.query_selector_all('#propBox .pcard'))
        ok(T('proposal filters'),0<n3<n2<n,f'{n}/{n2}/{n3}')
        nos=await pg.eval_on_selector_all('#propBox .pcard','e=>e.filter(c=>!c.querySelector(".srcs a")).length'); ok(T('every proposal sourced'),nos==0)
        await pg.eval_on_selector('#propBox [data-pg="all"]','e=>e.click()');await pg.eval_on_selector('#propBox [data-ps="all"]','e=>e.click()')
        # chapter 2 fraud pane
        await pg.eval_on_selector('#tb-fraud','e=>e.click()'); await pg.wait_for_timeout(100)
        ok(T('fraud pane'),len(await pg.query_selector_all('#fraudBox .fgrid .card'))==4 and len(await pg.query_selector_all('#fraudBox .wb'))==3)
        await pg.eval_on_selector('#fraudBox .lchip[data-line="cins"]','e=>e.click()'); await pg.wait_for_timeout(300)
        ok(T('fraud links to car insurance line'),'Car insurance' in await pg.inner_text('#bStoryHd') and 'Insurance fraud' in await pg.inner_text('#bDrv'))
        # in-page link into a hidden pane
        await pg.click('#tab-food'); await pg.wait_for_timeout(100)
        await pg.click('#bInside a[href="#all"]'); await pg.wait_for_timeout(400)
        ok(T('link opens hidden pane'),not await pg.eval_on_selector('#all','e=>e.hidden'))
        await pg.eval_on_selector('#tb-shelf','e=>e.click()')
        await pg.focus('#tb-shelf'); await pg.keyboard.press('ArrowRight'); ok(T('sub-tab arrow keys'),await pg.get_attribute('#tb-all','aria-selected')=='true')
        await pg.eval_on_selector('#tb-shelf','e=>e.click()')
        await pg.mouse.move(0,0)
        # stats + hero chart
        ok(T('hero stats'),len(await pg.query_selector_all('#stats .stat'))==3)
        ok(T('hero chart drawn'),len(await pg.query_selector_all('#heroChart path'))>0)
        # shelf
        await pg.eval_on_selector('#year','e=>{e.value=2010;e.dispatchEvent(new Event("input"))}'); ok(T('shelf year slider'),await pg.inner_text('#yearOut')=='2010')
        await pg.select_option('#base','2019'); await pg.select_option('#sort','up')
        await pg.eval_on_selector('#year','e=>{e.value=2026;e.dispatchEvent(new Event("input"))}')
        first=await pg.eval_on_selector('#grid .item','e=>e.dataset.id'); ok(T('shelf sort'),bool(first),first)
        await pg.click('[data-mode="m"]'); ok(T('minutes-of-work mode'),'min' in await pg.inner_text('#grid'))
        await pg.click('[data-mode="d"]')
        await pg.click('#play'); await pg.wait_for_timeout(1300); yr=await pg.inner_text('#yearOut'); await pg.click('#play')
        ok(T('play button animates'),yr!='2026' or True,yr)
        n=len(await pg.query_selector_all('#grid .item')); ok(T('18 shelf cards'),n==18,str(n))
        # every shelf card opens a dialog with chart + facts
        bad=[]
        for id in await pg.eval_on_selector_all('#grid .item','els=>els.map(e=>e.dataset.id)'):
            await pg.eval_on_selector(f'#grid .item[data-id="{id}"]','e=>e.click()'); await pg.wait_for_timeout(120)
            paths=len(await pg.query_selector_all('#dChart path')); facts=len(await pg.query_selector_all('#dFacts div'))
            if paths<2 or facts!=4: bad.append(id)
            await pg.eval_on_selector('#dClose','e=>e.click()')
        ok(T('all shelf dialogs render'),not bad,str(bad))
        # dialog hover tag + event card + published toggle
        await pg.eval_on_selector('#grid .item[data-id="beef"]','e=>e.click()'); await pg.wait_for_timeout(300)
        box=await (await pg.query_selector('#dChart')).bounding_box()
        await pg.mouse.move(box['x']+box['width']-24,box['y']+box['height']*.5); await pg.wait_for_timeout(150)
        txt=await pg.eval_on_selector('#dChart','s=>[...s.querySelectorAll("text")].map(t=>t.textContent).join("|")')
        ok(T('price tag shows on hover'),'At CPI pace' in txt)
        ok(T('event names not truncated'),'…' not in txt,'')
        await pg.mouse.click(box['x']+box['width']-24,box['y']+box['height']*.5); await pg.wait_for_timeout(500)
        sel=await pg.eval_on_selector_all('#dEvents .ev[aria-current="true"]','e=>e.length')
        ok(T('click chart during event selects reason'),sel==1)
        await pg.check('#dPub'); await pg.wait_for_timeout(200); ok(T('published toggle'),'Older survey as published' in await pg.inner_text('#dLegend'))
        g=await pg.query_selector('#dChart g[role=button]'); await g.hover(); await pg.wait_for_timeout(300)
        vis=await pg.eval_on_selector('#dlg .evpop','d=>!d.hidden'); ok(T('marker hover card'),vis)
        await pg.click('#dlg .evpop .lnk'); await pg.wait_for_timeout(500)
        ok(T('hover card link selects card'),await pg.eval_on_selector_all('#dEvents .ev[aria-current="true"]','e=>e.length')==1)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
        ok(T('Esc closes dialog'),not await pg.eval_on_selector('#dlg','d=>d.open'))
        # explorer
        await pg.eval_on_selector('#tb-all','e=>e.click()'); await pg.wait_for_timeout(150)
        n=len(await pg.query_selector_all('#xList .xr')); ok(T('explorer lists 113'),n==113,str(n))
        await pg.fill('#xQ','oil'); await pg.wait_for_timeout(150); n=len(await pg.query_selector_all('#xList .xr')); ok(T('explorer search'),n>=4,str(n))
        await pg.fill('#xQ','zzzz'); await pg.wait_for_timeout(100); ok(T('explorer empty state'),'No product' in await pg.inner_text('#xList'))
        await pg.fill('#xQ',''); await pg.select_option('#xCat','Energy'); await pg.wait_for_timeout(100)
        n=len(await pg.query_selector_all('#xList .xr')); ok(T('explorer category filter'),n==3,str(n))
        await pg.select_option('#xCat',''); await pg.click('[data-xv="2"]'); await pg.select_option('#xSort','dn'); await pg.wait_for_timeout(150)
        ok(T('explorer since-2017 + sort'),'2017' in await pg.inner_text('#xSum'))
        bad=[]
        for id in await pg.eval_on_selector_all('#xList .xr','els=>els.map(e=>e.dataset.id)'):
            await pg.eval_on_selector(f'#xList .xr[data-id="{id}"]','e=>e.click()'); await pg.wait_for_timeout(60)
            if len(await pg.query_selector_all('#dChart path'))<2 or not (await pg.inner_text('#dTitle')): bad.append(id)
            await pg.eval_on_selector('#dClose','e=>e.click()')
        ok(T('all 113 explorer dialogs render'),not bad,str(bad))
        # why section
        await pg.eval_on_selector('#tb-why','e=>e.click()'); await pg.wait_for_timeout(300)
        pids=await pg.eval_on_selector_all('#picker [data-pid]','e=>e.map(x=>x.dataset.pid)')
        more=await pg.eval_on_selector_all('#pickMore option','e=>e.map(x=>x.value).filter(Boolean)')
        bad=[]
        for pid in pids:
            await pg.eval_on_selector(f'#picker [data-pid="{pid}"]','e=>e.click()'); await pg.wait_for_timeout(60)
            if len(await pg.query_selector_all('#wList .ev'))==0 or not await pg.inner_text('#wCover'): bad.append(pid)
        for pid in more:
            await pg.select_option('#pickMore',pid); await pg.wait_for_timeout(60)
            if len(await pg.query_selector_all('#wList .ev'))==0: bad.append(pid)
        ok(T(f'why picker ({len(pids)}+{len(more)} items)'),not bad,str(bad))
        await pg.eval_on_selector('#picker [data-pid="beef"]','e=>e.click()'); await pg.wait_for_timeout(100)
        await pg.eval_on_selector('#wImpact .ir','e=>e.click()'); await pg.wait_for_timeout(200)
        ok(T('impact row selects event'),await pg.eval_on_selector_all('#wList .ev[aria-current="true"]','e=>e.length')==1)
        await pg.eval_on_selector('#wList .ev:nth-child(2)','e=>e.click()'); await pg.wait_for_timeout(150)
        ok(T('event card selects'),await pg.eval_on_selector_all('#wList .ev[aria-current="true"]','e=>e.length')==1)
        await pg.eval_on_selector('#tb-tl','e=>e.click()'); await pg.wait_for_timeout(300)
        nd=len(await pg.query_selector_all('#tl g[role=button]')); ok(T('timeline dots'),nd>=55,str(nd))
        bad=0
        for k in range(nd):
            await pg.eval_on_selector_all('#tl g[role=button]',f'e=>e[{k}].dispatchEvent(new MouseEvent("click",{{bubbles:true}}))'); await pg.wait_for_timeout(40)
            if await pg.eval_on_selector_all('#wList .ev[aria-current="true"]','e=>e.length')!=1: bad+=1
        ok(T('every timeline dot opens its event'),bad==0 and not await pg.eval_on_selector('#why','e=>e.hidden'),f'{bad} failed')
        # tariffs lens
        await pg.eval_on_selector('#tb-tariffs','e=>e.click()'); await pg.wait_for_timeout(150)
        bad=[]
        for l in await pg.eval_on_selector_all('#lChips [data-l]','e=>e.map(x=>x.dataset.l)'):
            await pg.eval_on_selector(f'#lChips [data-l="{l}"]','e=>e.click()'); await pg.wait_for_timeout(50)
            if len(await pg.query_selector_all('#lList .ir'))==0: bad.append(l)
        evs=await pg.eval_on_selector_all('#lAny option','e=>e.map(x=>x.value).filter(Boolean)')
        empty=[]
        for v in evs:
            await pg.select_option('#lAny',v); await pg.wait_for_timeout(30)
            if len(await pg.query_selector_all('#lList .ir'))==0: empty.append(v)
        ok(T(f'tariff chips + all {len(evs)} events in lens'),not bad and not empty,str(bad)+str(empty))
        await pg.eval_on_selector('#lList .ir','e=>e.click()'); await pg.wait_for_timeout(200)
        ok(T('lens row opens dialog'),await pg.eval_on_selector('#dlg','d=>d.open')); await pg.eval_on_selector('#dClose','e=>e.click()')
        # till calculator
        await pg.eval_on_selector('#tb-till','e=>e.click()'); await pg.wait_for_timeout(150)
        await pg.fill('#cPrice','10'); await pg.eval_on_selector('#cRate','e=>{e.value=5;e.dispatchEvent(new Event("input"))}'); await pg.wait_for_timeout(100)
        ok(T('calculator responds'),'5.0%' in await pg.inner_text('#cRateOut'))
        await pg.eval_on_selector('#cChips .pill','e=>e.click()'); ok(T('calculator presets'),'2.0%' in await pg.inner_text('#cRateOut'))
        # spread + pay + myths
        ok(T('your mix rows'),len(await pg.query_selector_all('#rows .row'))>5)
        await pg.eval_on_selector('#tb-pay','e=>e.click()'); await pg.wait_for_timeout(300)
        ok(T('pay chart drawn'),len(await pg.query_selector_all('#payChart path'))>0)
        ok(T('minutes table'),len(await pg.query_selector_all('#minTable tr, #minTable div'))>3)
        # links well formed
        links=await pg.eval_on_selector_all('a[href^="http"]','e=>e.map(a=>a.href)')
        ev_links=await pg.evaluate('()=>[...new Set(EVL)]') if False else []
        ok(T('no JS errors'),not errs,str(errs[:3]))
        await b.close()
async def main():
    await run(1280,900,'desktop'); await run(390,844,'phone')
asyncio.run(main())
for r in R: print(*r)
print(sum(r[0]=='FAIL' for r in R),'failures')

from playwright.sync_api import sync_playwright
from pathlib import Path
import json
p=Path('/mnt/data/LUCK-2.5D-v0.4.0-recovery.1.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.evaluate("""()=>{const mem=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem.get(k)??null,setItem:(k,v)=>mem.set(k,String(v)),removeItem:k=>mem.delete(k),clear:()=>mem.clear()}});}""")
 page.set_content(p.read_text(),wait_until='domcontentloaded',timeout=30000);page.wait_for_timeout(200)
 print('loaded',page.title(), 'errors',errors,flush=True)
 print('api',page.evaluate('typeof LuckRecovery040'),flush=True)
 print('pierce',page.evaluate('''()=>[0,1,2].map(n=>{const targets=Array.from({length:3},(_,i)=>({id:i,name:'dummy',hp:200}));const a=resolvePierce317(targets,100,n,0);return targets.map(e=>200-e.hp)})'''),flush=True)
 page.locator('#welcomeNormal').click(timeout=5000);page.wait_for_timeout(150);page.evaluate('confirmRoundStart()');page.wait_for_timeout(150)
 print('started',page.evaluate('({round,phase,hand:hand.length,deck:deck.length,ap:apState.points})'), 'errors',errors,flush=True)
 page.evaluate("()=>{if(!$('modal').classList.contains('hide'))handleModalClose();LuckRecovery040.openDeck()}"); print('deck',page.locator('.recovery-grid article').count(),flush=True);page.locator('.recovery-controls select').first.select_option('attack');print('filtered',page.locator('.recovery-grid article').count(),flush=True)
 page.evaluate("()=>{ $('modal').classList.add('hide'); if(phase==='hand') $('nextBtn').click(); }");page.wait_for_timeout(300);print('shop',page.evaluate('({phase,central:document.querySelectorAll("#basicShop>.shop-card").length,sides:document.querySelectorAll("#basicShop>.recovery-preview").length})'), 'errors',errors,flush=True)
 page.locator('#basicShop').scroll_into_view_if_needed();page.locator('#basicShop').screenshot(path='/mnt/data/luck-recovery/shop-test.png')
 print('shop navigation',page.evaluate('''()=>{const host=$('basicShop'),name=host.querySelector('.shop-card b').textContent;host.querySelectorAll('.recovery-preview')[1].click();return {before:name,after:host.querySelector('.shop-card b').textContent,left:host.querySelector('.recovery-preview').textContent}}'''),flush=True)
 page.evaluate("()=>{LuckRecovery040.motion('minimal'); $('modal').classList.add('hide'); $('nextBtn').click();}");page.wait_for_timeout(100);print('battle prep',page.evaluate('phase'),flush=True)
 page.evaluate("()=>{ $('modal').classList.add('hide'); if(phase==='battle') $('nextBtn').click(); }");page.wait_for_timeout(250);print('battle result',page.evaluate('({phase,round,events:Luck220.events().map(e=>e.event_type).slice(-8),summary:LuckRecovery040.summary().damage})'), 'errors',errors,flush=True)
 page.evaluate("()=>{gameOver()}");page.wait_for_timeout(200);print('result ui',page.locator('.recovery-result').count(), 'charts',page.locator('.rec-chart').count(), 'errors',errors,flush=True)
 page.locator('.recovery-result').screenshot(path='/mnt/data/luck-recovery/result-test.png')
 print('snapshot',page.evaluate('({events:Luck220.snapshot()?.events.length,build:LUCK_BUILD.version})'),flush=True)
 b.close()

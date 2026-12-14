import { chromium } from 'playwright-core';
import assert from 'node:assert/strict';
const browser=await chromium.launch({channel:'msedge',headless:true});
try {
const p=await browser.newPage({viewport:{width:1440,height:960}});
const errors=[];
p.on('pageerror',e=>errors.push(e.message));
const base='http://localhost:4321';
await p.goto(base);
await p.screenshot({path:'check.png'});
await p.getByRole('button',{name:'旅行'}).click({timeout:4000});
assert.equal(await p.locator('.card:visible').count(),2);
await p.locator('#search').click();
await p.locator('input').fill('瓦尔登湖');
assert.equal(await p.locator('.result:visible').count(),1);
await p.locator('.result:visible').click();
await p.waitForSelector('article h1');
await p.locator('#theme').click();
await p.reload();
assert(await p.locator('html.dark').count());
await p.locator('#theme').click();
await p.goto(base+'/archive/');
const urls=await p.locator('.row').evaluateAll(rows=>rows.map(r=>r.href));
assert.equal(urls.length,6);
await p.setViewportSize({width:390,height:844});
for(const url of [...urls,base+'/about/',base+'/archive/',base]){
 assert.equal((await p.goto(url)).status(),200);
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth && [...document.images].every(i=>!i.complete||i.naturalWidth>0)));
}
await p.screenshot({path:'mobile.png'});
assert.equal((await p.request.get(base+'/rss.xml')).status(),200);
assert.deepEqual(errors,[]);
console.log('PASS');
} finally{await browser.close()}

#!/usr/bin/env node
// Measures a page at several phone and desktop widths: height in screens (812 px high), sideways scroll, where the first h1 or h2 starts.
// usage: NODE_PATH=$(npm root -g) node measure.js <url-or-file> [widths, default 320,375,390,1280] [--shot outdir]
// Chromium and Playwright are pre-installed in the cloud container. Writes nothing unless --shot is given.
const {chromium}=require('playwright');
(async()=>{const a=process.argv.slice(2);const target=a[0];const widths=(a[1]&&!a[1].startsWith('--')?a[1]:'320,375,390,1280').split(',').map(Number);const si=a.indexOf('--shot');const shot=si>=0?a[si+1]:null;
const url=/^https?:|^file:/.test(target)?target:'file://'+require('path').resolve(target);
const b=await chromium.launch();
for(const w of widths){const c=await b.newContext({viewport:{width:w,height:812}});const p=await c.newPage();
await p.goto(url,{waitUntil:'domcontentloaded',timeout:30000});await p.waitForTimeout(2500);
const m=await p.evaluate(()=>{const h=[...document.querySelectorAll('h1,h2')].find(e=>e.getBoundingClientRect().height>0&&e.getBoundingClientRect().top>=0);return{screens:Math.round(document.documentElement.scrollHeight/innerHeight*10)/10,sideways:document.documentElement.scrollWidth>innerWidth,firstHeadingAt:h?Math.round(h.getBoundingClientRect().top+scrollY):null,words:document.body.innerText.trim().split(/\s+/).length}});
console.log(w,JSON.stringify(m));if(shot)await p.screenshot({path:`${shot}/measure-${w}.png`,fullPage:true});await c.close()}
await b.close()})();

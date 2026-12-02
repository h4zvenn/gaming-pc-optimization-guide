import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { load } from 'cheerio';
import matter from 'gray-matter';

const base='/trionix-gaming';
const origin='https://h4zvenn.github.io';
const root='dist';
const contract=JSON.parse(await fs.readFile('scripts/route-contract.json','utf8'));
const catalog=JSON.parse(await fs.readFile('src/data/catalog.json','utf8'));
async function walk(dir) {
  return (await Promise.all((await fs.readdir(dir,{withFileTypes:true})).map(e=>e.isDirectory()?walk(path.join(dir,e.name)):path.join(dir,e.name)))).flat();
}
const articles=await Promise.all((await walk('src/content')).filter(p=>p.endsWith('.md')).map(async p=>{
  const {data,content}=matter(await fs.readFile(p,'utf8'));
  assert(content.trim(),p+' is empty');
  assert(!content.includes('{{')&&!content.includes('{%'),p+' contains Liquid');
  assert(p.endsWith('.'+data.lang+'.md'),p+' wrong language suffix');
  return {...data,body:content};
}));
const pages=[...catalog.directories,...articles];
const routes=new Map(), keys=new Map(), redirects=new Map();
for(const p of pages){
  for(const field of ['title','description','translation_key','lang','permalink'])assert(typeof p[field]==='string'&&p[field].trim(),p.permalink+' '+field);
  assert(['en','ru'].includes(p.lang));
  assert(/^\/[a-zA-Z0-9_./-]*$/.test(p.permalink)&&!p.permalink.includes('..'));
  assert.equal(p.permalink.startsWith('/ru/'),p.lang==='ru');
  assert(!routes.has(p.permalink),'Duplicate route '+p.permalink);
  assert(!keys.has(p.lang+':'+p.translation_key),'Duplicate key '+p.translation_key);
  routes.set(p.permalink,p);keys.set(p.lang+':'+p.translation_key,p);
  for(const alias of p.redirect_from??[]){assert(!redirects.has(alias));redirects.set(alias,p.permalink);}
}
for(const route of contract.canonical)assert(routes.has(route),'Missing previous route '+route);
for(const [alias,target] of Object.entries(contract.redirects))assert.equal(redirects.get(alias),target,'Changed redirect '+alias);
for(const [alias] of redirects)assert(!routes.has(alias),'Redirect shadows canonical '+alias);
for(const g of catalog.groups){
  for(const lang of ['en','ru'])assert(routes.has((lang==='ru'?'/ru':'')+g.path));
  for(const item of g.items)assert(keys.has('en:'+item.key),'Missing navigation target '+item.key);
}
assert.deepEqual(catalog.primary.flatMap(a=>a.groups).sort(),catalog.groups.map(g=>g.id).sort(),'Primary areas must cover all categories exactly once');
const output=route=>path.join(root,route.endsWith('/')?route.slice(1)+'index.html':route.slice(1));
const docs=new Map();
for(const [route,p] of routes){
  const html=await fs.readFile(output(route),'utf8');
  const $=load(html);
  assert.equal($('html').attr('lang'),p.lang,route);
  assert.equal($('link[rel=canonical]').attr('href'),origin+base+route,route);
  assert.equal($('main h1').length,1,route+' heading');
  assert.equal($('.site-nav').length,1,route+' navigation');
  assert.equal($('.doc-nav,.guide-search,.article-toc,.on-this-page').length,0,route);
  const pre=p.lang==='ru'?'/ru':'';
  const group=catalog.groups.find(g=>route.startsWith(pre+g.path));
  const areaId=p.translation_key==='ultimate-pc-gaming-guide-2026'?'optimization':p.translation_key==='powershell-diagnostics'?'powershell':group?catalog.primary.find(a=>a.groups.includes(group.id))?.id:route.startsWith('/downloads/')?'tools':null;
  const menu=catalog.entryPoints.filter(a=>a.id!=='games');
  const area=menu.find(a=>a.id===areaId);
  assert.deepEqual($('.site-nav a').toArray().map(e=>$(e).attr('href')),menu.map(a=>base+pre+a.path),route+' menu order');
  assert.equal($('.site-nav a.active').length,area?1:0,route+' active navigation');
  if(area)assert.equal($('.site-nav a.active').attr('href'),base+pre+area.path,route+' active section');
  if(p.layout==='home'){
    assert.equal($('.home-hero .button-primary').attr('href'),base+pre+'/docs/knowledge-base/optimization-overview/');
    assert.equal($('.home-hero .button-secondary').attr('href'),'#problems-heading');
    assert.deepEqual($('.optimization-toolkit .library-category').toArray().map(e=>$(e).attr('href')),catalog.entryPoints.slice(1,4).map(a=>base+pre+a.path),route+' priority tools');
    assert.equal($('.game-list,.full-guide,.topic-directory,.resource-grid').length,0,'Duplicate home navigation');
    assert.equal($('.secondary-games a').attr('href'),base+pre+'/docs/games/');
  }
  const other=p.lang==='ru'?'en':'ru';
  const translation=keys.get(other+':'+p.translation_key);
  if(translation){
    assert.equal($('.lang-link').attr('href'),base+translation.permalink,route+' language switch');
    assert.equal($('link[rel=alternate][hreflang='+other+']').attr('href'),origin+base+translation.permalink);
  }
  if(p.directory_group==='all'){
    const expected=catalog.entryPoints.map(a=>base+(p.lang==='ru'?'/ru':'')+a.path);
    assert.deepEqual($('.library-category').toArray().map(e=>$(e).attr('href')),expected,route);
    assert.equal($('.library-category img.library-cover').length,expected.length,route+' category images');
    assert.equal($('.library-credits a').length,expected.length,route+' image credits');
  }
  else if(p.directory_group==='games')assert.equal($('.game-directory').length,1,route);
  else if(p.directory_group){
    const area=catalog.primary.find(a=>a.id===p.directory_group);
    assert.equal($('.guide-list').length,(area?.groups.length??1)+(p.directory_group==='tools'?1:0),route);
    for(const id of area?.groups??[p.directory_group]){
      const g=catalog.groups.find(g=>g.id===id);
      for(const item of g.items){
        const target=keys.get(p.lang+':'+item.key)??keys.get('en:'+item.key);
        if(!target.directory_group&&target.permalink!==route)assert($('.guide-list a').toArray().some(e=>$(e).attr('href')===base+target.permalink),'Missing guide '+target.permalink);
      }
    }
  }
  assert($('link[rel=stylesheet]').length||$('style').length,route+' stylesheet');
  docs.set(route,$);
}
for(const [alias,target] of redirects){
  const $=load(await fs.readFile(output(alias),'utf8'));
  assert.equal($('link[rel=canonical]').attr('href'),origin+base+target,alias);
}
let checked=0;
const errors=[];
async function checkLink(raw,route){
  if(!raw||/^(mailto:|tel:|data:|javascript:)/i.test(raw))return;
  let u;
  try{u=new URL(raw,origin+base+route)}catch{return}
  if(u.origin!==origin||!u.pathname.startsWith(base+'/'))return;
  const target=decodeURIComponent(u.pathname.slice(base.length));
  let file=output(target);
  try{
    const stat=await fs.stat(file);
    if(stat.isDirectory())file=path.join(file,'index.html');
    await fs.access(file);
  }catch{errors.push(route+' -> '+raw);return}
  if(u.hash&&docs.has(target)){
    const $=docs.get(target);
    const id=decodeURIComponent(u.hash.slice(1));
    if(!($('[id]').toArray().some(e=>$(e).attr('id')===id)||$('a[name]').toArray().some(e=>$(e).attr('name')===id)))errors.push(route+' -> '+raw+' (anchor)');
  }
  checked++;
}
for(const [route,$] of docs){
  const links=$('a[href],link[href],img[src],script[src]').toArray();
  for(const e of links)await checkLink($(e).attr('href')??$(e).attr('src'),route);
}
assert.equal(errors.length,0,errors.join('\n'));
const sitemap=await fs.readFile(path.join(root,'sitemap.xml'),'utf8');
const locs=[...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>m[1]);
assert.equal(locs.length,new Set(locs).size);
assert.deepEqual(locs.sort(),pages.filter(p=>p.sitemap!==false&&p.translation_key!=='game-template').map(p=>origin+base+p.permalink).sort());
assert((await fs.readFile(path.join(root,'robots.txt'),'utf8')).includes(origin+base+'/sitemap.xml'));
for(const file of ['404.html','downloads/configs/cs2-autoexec.cfg','downloads/tools/GamingPCGuide-Diagnostics.ps1','downloads/tools/GamingPCGuide-Diagnostics.bat'])await fs.access(path.join(root,file));
console.log(`PASS: ${routes.size} canonical routes; ${redirects.size} redirects; ${checked} internal links/assets; ${articles.length} Markdown articles; language switches, sitemap and downloads verified.`);

// Verify that Vite ships the original fonts and their license notices locally.
const fontFiles=(await walk(root)).filter(f=>f.endsWith('.woff2'));
const fontHashes=await Promise.all(fontFiles.map(async f=>{
  const data=await fs.readFile(f);
  return createHash('sha1').update('blob '+data.length+'\0').update(data).digest('hex');
}));
for(const sha of ['95826deec2244e77145f6fb4d8943be674b35617','b5b4c6617b9c212da7ef6232196e1a7998b67b87','c6bd0bf55c1cd609e8b26fafa931514ff173a948']){
  assert(fontHashes.includes(sha),'Missing bundled font '+sha);
}
for(const license of ['GolosText-OFL.txt','Exo2-OFL.txt']){
  assert((await fs.readFile(path.join(root,'licenses',license),'utf8')).includes('SIL OPEN FONT LICENSE'));
}
console.log('PASS: three local variable fonts and both OFL licenses.');

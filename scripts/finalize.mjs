import fs from 'node:fs/promises';
import path from 'node:path';
import matter from 'gray-matter';

const dist = 'dist';
const base = 'https://h4zvenn.github.io/trionix-gaming';
const safe = /^\/[a-zA-Z0-9_./-]*$/;
const htmlPath = route => {
  if (!safe.test(route) || route.includes('..')) throw new Error('Invalid route: '+route);
  return path.join(dist, route.endsWith('/') ? route.slice(1)+'index.html' : route.slice(1));
};
async function walk(dir) {
  return (await Promise.all((await fs.readdir(dir,{withFileTypes:true})).map(e=>e.isDirectory()?walk(path.join(dir,e.name)):path.join(dir,e.name)))).flat();
}
const catalog=JSON.parse(await fs.readFile('src/data/catalog.json','utf8'));
const pages=[...catalog.directories,...await Promise.all((await walk('src/content')).filter(f=>f.endsWith('.md')).map(async f=>matter(await fs.readFile(f,'utf8')).data))];
for(const page of pages) {
  if(page.permalink.endsWith('.html')) {
    const generated=htmlPath(page.permalink.replace(/\.html$/,'/'));
    const output=htmlPath(page.permalink);
    await fs.rename(generated,output);
    await fs.rmdir(path.dirname(generated));
  }
}
const canonical=new Set(pages.map(p=>p.permalink));
const seen=new Set();
for(const page of pages) for(const old of page.redirect_from??[]) {
  if(canonical.has(old)||seen.has(old)) throw new Error('Conflicting redirect: '+old);
  seen.add(old);
  const output=htmlPath(old);
  const target=base+page.permalink;
  await fs.mkdir(path.dirname(output),{recursive:true});
  await fs.writeFile(output,`<!doctype html><html lang="${page.lang}"><head><meta charset="utf-8"><title>Page moved</title><link rel="canonical" href="${target}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=${target}"></head><body><p><a href="${target}">Continue to the guide</a></p></body></html>\n`,{flag:'wx'});
}
await fs.writeFile(path.join(dist,'.nojekyll'),'');
console.log(`Generated ${seen.size} legacy redirects and exact .html routes.`);

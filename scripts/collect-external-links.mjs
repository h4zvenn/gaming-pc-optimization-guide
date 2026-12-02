import fs from 'node:fs/promises';
import path from 'node:path';
import matter from 'gray-matter';
import { Marked } from 'marked';
import { load } from 'cheerio';

// Lychee checks external HTTP URLs only. Internal routes are checked in dist
// by check-site.mjs and the independent built-site link-check workflow.
const urls = new Set();
function add(raw) {
  if (typeof raw !== 'string' || !/^https?:\/\//i.test(raw)) return;
  const url = new URL(raw);
  if (url.origin === 'https://h4zvenn.github.io' &&
      (url.pathname === '/trionix-gaming' || url.pathname.startsWith('/trionix-gaming/'))) return;
  urls.add(url.href);
}
function collect(markdown) {
  const parser = new Marked();
  parser.use({ walkTokens(token) {
    if (token.type === 'link' || token.type === 'image') add(token.href);
  } });
  // Also cover raw HTML links and images in Markdown, e.g. README.
  const $ = load(parser.parse(markdown));
  $('a[href],img[src]').each((_, el) => add($(el).attr('href') ?? $(el).attr('src')));
}
async function walk(dir) {
  const entries = await fs.readdir(dir, { withFileTypes: true });
  return (await Promise.all(entries.map(e => e.isDirectory()
    ? walk(path.join(dir, e.name)) : path.join(dir, e.name)))).flat();
}
const sources = (await walk('src/content')).filter(f => f.endsWith('.md'));
sources.push(...(await fs.readdir('.', {withFileTypes:true}))
  .filter(e=>e.isFile() && e.name.endsWith('.md')).map(e=>e.name));
for (const source of sources) collect(matter(await fs.readFile(source, 'utf8')).content);
const catalog = JSON.parse(await fs.readFile('src/data/catalog.json','utf8'));
for (const page of catalog.directories) collect(page.body ?? '');
if (!urls.size) throw new Error('No external URLs extracted');
await fs.writeFile('ci-external-urls.txt', [...urls].sort().join('\n') + '\n');
console.log(`Collected ${urls.size} unique external URLs from ${sources.length} Markdown files and ${catalog.directories.length} generated pages.`);

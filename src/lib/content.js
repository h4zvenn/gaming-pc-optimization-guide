import matter from 'gray-matter';
import { Marked } from 'marked';
import { gfmHeadingId } from 'marked-gfm-heading-id';
import catalog from '../data/catalog.json';
import home from '../data/home.json';
import gameArt from '../data/game_art.json';
import categoryArt from '../data/category_art.json';
import links from '../data/links.json';
import navigation from '../data/navigation.json';

export { catalog, home, gameArt, categoryArt, links, navigation };
export const base = '/trionix-gaming';
export const origin = 'https://h4zvenn.github.io';
export const href = (path) => path.startsWith('/') && !path.startsWith('//') && !path.startsWith(base + '/') ? base + path : path;
export const absolute = (path) => origin + href(path);
export const prefix = (lang) => lang === 'ru' ? '/ru' : '';
const files = import.meta.glob('../content/**/*.md', { eager: true, query: '?raw', import: 'default' });
export const articles = Object.entries(files).map(([source, raw]) => {
  const { data, content } = matter(raw);
  return { ...data, body: content, source };
});
export const pages = [...articles, ...catalog.directories];
export const byKey = (key, lang) => pages.find(p => p.translation_key === key && p.lang === lang);
export const getPage = (route) => pages.find(p => p.permalink === route);
export const localized = (key, lang) => byKey(key, lang) ?? byKey(key, 'en');
export const groups = catalog.groups;
export const primary = catalog.primary;
export const entryPoints = catalog.entryPoints;
export const mainMenu = entryPoints.filter(e=>e.id!=='games');
export const areaFor = id => primary.find(a=>a.groups.includes(id));
export function markdown(body = '') {
  const parser = new Marked(gfmHeadingId());
  parser.use({ walkTokens(token) {
    if ((token.type === 'link' || token.type === 'image') && token.href) token.href = href(token.href);
  } });
  return parser.parse(body);
}
export function buildRoute(page) {
  return page.permalink.replace(/^\//, '').replace(/\/$/, '').replace(/\.html$/, '');
}

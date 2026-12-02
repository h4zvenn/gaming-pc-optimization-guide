import { pages, absolute } from '../lib/content.js';
export function GET() {
  const items=pages.filter(p=>p.sitemap!==false&&p.translation_key!=='game-template').map(p=>'<url><loc>'+absolute(p.permalink)+'</loc></url>').join('\n');
  return new Response('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+items+'\n</urlset>',{headers:{'Content-Type':'application/xml'}});
}

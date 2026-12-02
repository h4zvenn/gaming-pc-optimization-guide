import { absolute } from '../lib/content.js';
export function GET() {return new Response('User-agent: *\nAllow: /\nSitemap: '+absolute('/sitemap.xml')+'\n',{headers:{'Content-Type':'text/plain'}});}

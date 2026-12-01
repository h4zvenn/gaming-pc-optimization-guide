'use strict';
(function(root) {
  function split(body) {
    const out=[]; let part='', fence=null;
    for(const line of body.match(/[^\n]*\n|[^\n]+$/g)||[]) {
      const m=line.replace(/\r?\n$/,'').match(/^ {0,3}(\x60{3,}|~{3,})(.*)$/);
      if(m) {
        if(!fence) fence=m[1];
        else if(m[1][0]===fence[0]&&m[1].length>=fence.length&&!m[2].trim()) fence=null;
      } else if(!fence && /^ {0,3}##\s/.test(line) && part) {out.push(part); part='';}
      part+=line;
    }
    if(part||!out.length) out.push(part);
    return out.map(raw=>({type:'markdown',raw}));
  }
  const clean = s => String(s??'').replace(/[\r\n]+/g,' ').trim();
  const cell = s => clean(s).replace(/\\/g,'\\\\').replace(/\|/g,'\\|');
  const alt = s => clean(s).replace(/[\[\]{}<>\\]/g,'');
  function serialize(b) {
    if(b.type==='markdown') return b.raw;
    let text='';
    if(b.type==='heading') text='## '+clean(b.title);
    else if(b.type==='text') text=b.text;
    else if(b.type==='warning') text='> **'+clean(b.title||'Important')+':** '+String(b.text||'').replace(/\r?\n/g,'\n> ');
    else if(b.type==='code') {
      const code=String(b.text||'');
      const longest=Math.max(2,...(code.match(/\x60+/g)||[]).map(s=>s.length));
      const fence='\x60'.repeat(longest+1);
      text=fence+clean(b.lang).replace(/[^a-zA-Z0-9_+-]/g,'')+'\n'+code.replace(/\n$/,'')+'\n'+fence;
    } else if(b.type==='table') {
      const rows=b.rows;
      text='| '+rows[0].map(cell).join(' | ')+' |\n| '+rows[0].map(()=> '---').join(' | ')+' |\n'+rows.slice(1).map(r=>'| '+r.map(cell).join(' | ')+' |').join('\n');
    } else if(b.type==='image') {
      if(!/^[a-f0-9]{64}\.(png|jpg|webp)$/.test(b.name)) throw Error('Invalid image');
      text="!["+alt(b.alt)+"]({{ '/assets/img/studio/"+b.name+"' | relative_url }})";
    } else if(b.type==='setting') {
      text='## '+clean(b.title)+'\n\n**'+clean(b.labels[0])+':** '+clean(b.value)+'\n\n**'+clean(b.labels[1])+':** '+b.reason+'\n\n**'+clean(b.labels[2])+':** '+b.rollback;
    } else throw Error('Unknown block');
    return '\n\n'+text+'\n\n';
  }
  function join(blocks) {return blocks.map(serialize).join('');}
  function move(items,from,to) {
    if(from===to||from<0||to<0||from>=items.length||to>=items.length)return;
    const [item]=items.splice(from,1);items.splice(to,0,item);
    // Only repair a missing newline at a changed boundary, not on initial load.
    for(let i=0;i<items.length-1;i++)if(items[i].type==='markdown'&&items[i].raw&&!items[i].raw.endsWith('\n')&&items[i+1].type==='markdown'&&!items[i+1].raw.startsWith('\n'))items[i].raw+='\n\n';
  }
  const api={split,serialize,join,move};
  if(typeof module==='object')module.exports=api;else root.StudioBlocks=api;
})(typeof globalThis==='object'?globalThis:this);

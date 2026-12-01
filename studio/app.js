'use strict';
const $ = id => document.getElementById(id);
let articles=[], token='', current=null, blocks=[], dirty=false, busy=false;
async function api(url, opts) {
  const res=await fetch(url,opts);
  const data=await res.json();
  if(!res.ok) throw Error(data.error||res.status);
  return data;
}
// Split at level-two headings outside fenced code blocks; retain all bytes.
function split(body) {
  const result=[]; let part='', fence=null;
  for(const line of body.match(/[^\n]*\n|[^\n]+$/g)||[]) {
    const m=line.match(/^ {0,3}(`{3,}|~{3,})(.*)$/);
    if(m) {
      if(!fence) fence=m[1];
      else if(m[1][0]===fence[0]&&m[1].length>=fence.length&&!m[2].trim()) fence=null;
    } else if(!fence && /^ {0,3}##\s/.test(line) && part) {result.push(part); part='';}
    part+=line;
  }
  if(part||!result.length) result.push(part);
  return result;
}
function body(){return blocks.join('');}
function update(){dirty=!!current&&body()!==current.body; $('preview').textContent=body(); $('save').disabled=!dirty||busy; $('status').textContent=dirty?'Несохранённые изменения':'Нет несохранённых изменений';}
function render(){
  $('blocks').replaceChildren();
  blocks.forEach((value,i)=>{
    const box=document.createElement('section');box.className='block';
    const bar=document.createElement('div');bar.className='blockbar';
    const label=document.createElement('strong');label.textContent='Раздел '+(i+1);bar.append(label);
    for(const [text,fn,disabled] of [['↑',()=>{[blocks[i-1],blocks[i]]=[blocks[i],blocks[i-1]];render();},i===0],['↓',()=>{[blocks[i],blocks[i+1]]=[blocks[i+1],blocks[i]];render();},i===blocks.length-1],['Удалить',()=>{if(confirm('Удалить раздел из черновика?')){blocks.splice(i,1);render();}},false]]){
      const b=document.createElement('button');b.textContent=text;b.disabled=disabled;b.onclick=fn;bar.append(b);
    }
    const input=document.createElement('textarea');input.value=value;input.setAttribute('aria-label','Раздел '+(i+1));input.rows=Math.min(18,Math.max(4,value.split('\n').length));input.oninput=()=>{blocks[i]=input.value;update();};
    box.append(bar,input);$('blocks').append(box);
  });update();
}
function list(){
  $('articles').replaceChildren();
  const q=$('search').value.toLowerCase(), lang=$('lang').value;
  for(const key of articles.filter(k=>k.startsWith(lang)&&k.toLowerCase().includes(q))){
    const b=document.createElement('button');b.textContent=key.replace(/^_(en|ru)\//,'$1 / ').replace(/\.md$/,'');b.title=key;b.onclick=()=>openArticle(key);if(current?.key===key)b.setAttribute('aria-current','page');$('articles').append(b);
  }
}
async function openArticle(key){
  if(busy||dirty&&!confirm('Отменить несохранённые изменения?'))return;
  busy=true;
  try{current=await api('/api/article?key='+encodeURIComponent(key));blocks=split(current.body);$('title').textContent=key;$('metadata').textContent=current.header;$('add').disabled=false;render();list();}
  catch(e){$('status').textContent=e.message;}finally{busy=false;$('save').disabled=!dirty;}
}
$('search').oninput=list;$('lang').onchange=list;
$('add').onclick=()=>{if(!current||busy)return;blocks.push('\n\n## Новый раздел\n\nТекст\n');render();};
$('save').onclick=async()=>{
  if(!current||!dirty||busy)return;
  // Do not silently normalize original CRLF article text.
  if(!confirm('Сохранить изменения в локальный Markdown? Публикации не будет.'))return;
  busy=true;$('save').disabled=true;
  const submitted=body();
  try{current=await api('/api/article',{method:'POST',headers:{'Content-Type':'application/json','X-Studio-Token':token},body:JSON.stringify({key:current.key,revision:current.revision,body:submitted})});update();$('status').textContent=dirty?'Сохранено; есть новые изменения':'Сохранено локально. Проверь git diff.';}
  catch(e){$('status').textContent=e.message;}finally{busy=false;$('save').disabled=!dirty;}
};
window.addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue='';}});
api('/api/catalog').then(data=>{articles=data.articles;token=data.token;list();$('status').textContent=articles.length+' файлов';}).catch(e=>$('status').textContent=e.message);

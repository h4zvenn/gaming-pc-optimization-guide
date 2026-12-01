'use strict';
const $=id=>document.getElementById(id);
const B=window.StudioBlocks;
let articleMeta=[],articles=[],token='',current=null,blocks=[],dirty=false,busy=false,drag=-1;
async function api(url,opts){const res=await fetch(url,opts);const data=await res.json();if(!res.ok)throw Error(data.error||res.status);return data;}
function post(url,data){return api(url,{method:'POST',headers:{'Content-Type':'application/json','X-Studio-Token':token},body:JSON.stringify(data)});}
function el(tag,text,cls){const node=document.createElement(tag);if(text!==undefined)node.textContent=text;if(cls)node.className=cls;return node;}
function button(text,fn,disabled=false){const b=el('button',text);b.type='button';b.disabled=disabled;b.onclick=()=>{if(!busy)fn();};return b;}
function update(){dirty=!!current&&B.join(blocks)!==current.body;$('preview').textContent=B.join(blocks);$('save').disabled=!dirty||busy;$('status').textContent=dirty?'Несохранённые изменения':'Нет несохранённых изменений';}
function lock(value){busy=value;$('editor').disabled=value||!current;$('search').disabled=value;$('lang').disabled=value;$('save').disabled=value||!dirty;}
function field(parent,b,key,label,multi=false){
  const wrap=el('label',label,'field');const input=el(multi?'textarea':'input');input.value=b[key]??'';
  if(multi)input.rows=Math.min(15,Math.max(3,input.value.split('\n').length));
  input.oninput=()=>{if(busy)return;const original=b[key]||'';b[key]=original.includes('\r\n')?input.value.replace(/\r?\n/g,'\r\n'):input.value;update();};
  wrap.append(input);parent.append(wrap);
}
function tableEditor(box,b){
  const wrap=el('div',undefined,'tablewrap');const table=el('table');
  b.rows.forEach((row,i)=>{const tr=el('tr');row.forEach((v,j)=>{const td=el(i===0?'th':'td');const input=el('input');input.value=v;input.setAttribute('aria-label','Строка '+(i+1)+', столбец '+(j+1));input.oninput=()=>{b.rows[i][j]=input.value;update();};td.append(input);tr.append(td);});table.append(tr);});
  wrap.append(table);box.append(wrap);
  const controls=el('div',undefined,'actions');controls.append(button('+ Строка',()=>{b.rows.push(b.rows[0].map(()=>''));render();},b.rows.length>=30),button('+ Столбец',()=>{b.rows.forEach(r=>r.push(''));render();},b.rows[0].length>=8),button('− Строка',()=>{b.rows.pop();render();},b.rows.length<=2),button('− Столбец',()=>{b.rows.forEach(r=>r.pop());render();},b.rows[0].length<=2));box.append(controls);
}
const names={markdown:'Markdown / существующий раздел',heading:'Заголовок',text:'Текст',setting:'Настройка',warning:'Предупреждение',code:'Команда',table:'Таблица',image:'Изображение'};
function render(){
  $('blocks').replaceChildren();
  blocks.forEach((b,i)=>{
    const box=el('section',undefined,'block'),bar=el('div',undefined,'blockbar'),handle=el('span','⠿','handle');handle.draggable=true;handle.title='Перетащить блок';
    handle.ondragstart=e=>{if(busy){e.preventDefault();return;}drag=i;e.dataTransfer.setData('text/plain',String(i));e.dataTransfer.effectAllowed='move';};
    handle.ondragend=()=>{drag=-1;box.classList.remove('target');};
    box.ondragover=e=>{if(drag>=0&&!busy){e.preventDefault();box.classList.add('target');}};
    box.ondragleave=()=>box.classList.remove('target');
    box.ondrop=e=>{e.preventDefault();if(drag>=0&&!busy){B.move(blocks,drag,i);drag=-1;render();}};
    bar.append(handle,el('strong',(i+1)+' · '+names[b.type]),button('↑',()=>{B.move(blocks,i,i-1);render();},i===0),button('↓',()=>{B.move(blocks,i,i+1);render();},i===blocks.length-1),button('Удалить',()=>{if(confirm('Удалить блок из черновика?')){blocks.splice(i,1);render();}}));box.append(bar);
    if(b.type==='markdown'){
      const h=b.raw.match(/^##\s+(.+)$/m);if(h)box.append(el('h3',h[1].trim()));
      field(box,b,'raw','Содержимое',true);
    }else if(b.type==='heading')field(box,b,'title','Заголовок');
    else if(b.type==='text')field(box,b,'text','Текст',true);
    else if(b.type==='warning'){field(box,b,'title','Метка');field(box,b,'text','Предупреждение',true);}
    else if(b.type==='code'){field(box,b,'lang','Язык');field(box,b,'text','Код',true);}
    else if(b.type==='setting'){field(box,b,'title','Название');field(box,b,'value','Значение');field(box,b,'reason','Причина и применимость',true);field(box,b,'rollback','Откат',true);}
    else if(b.type==='table')tableEditor(box,b);
    else if(b.type==='image'){const img=el('img');img.src='/media/'+b.name;img.alt='Предпросмотр изображения';box.append(img);field(box,b,'alt','Альтернативный текст');}
    $('blocks').append(box);
  });update();
}
function list(){
  $('articles').replaceChildren();const q=$('search').value.toLowerCase(),lang=$('lang').value;
  for(const key of articles.filter(k=>k.startsWith(lang)&&(k+' '+(articleMeta.find(a=>a.key===k)?.title||'')).toLowerCase().includes(q))){
    const b=button((key.startsWith('_ru/')?'RU · ':'EN · ')+(articleMeta.find(a=>a.key===key)?.title||key),()=>openArticle(key));b.title=key;if(current?.key===key)b.setAttribute('aria-current','page');$('articles').append(b);
  }
}
async function openArticle(key){
  if(busy||dirty&&!confirm('Отменить несохранённые изменения?'))return;
  lock(true);
  try{const next=await api('/api/article?key='+encodeURIComponent(key));current=next;blocks=restoreBlocks(current);$('title').textContent=(current.header.match(/^title:\s*(.+)$/m)?.[1]||key).trim().replace(/^["']|["']$/g,'');$('metadata').textContent=current.header;render();list();}
  catch(e){$('status').textContent=e.message;}finally{lock(false);}
}
function insert(b){blocks.push(b);render();$('blocks').lastElementChild?.scrollIntoView({block:'nearest'});}
$('search').oninput=list;$('lang').onchange=list;
$('add').onclick=()=>{if(!current||busy)return;const type=$('kind').value,ru=current.key.startsWith('_ru/');
  const defaults={heading:{title:''},text:{text:''},markdown:{raw:'\n\n'},warning:{title:ru?'Важно':'Important',text:''},code:{lang:'powershell',text:''},setting:{title:'',value:'',reason:'',rollback:'',labels:ru?['Значение','Причина','Откат']:['Value','Reason','Rollback']},table:{rows:[['',''],['','']]}};
  insert({type,...defaults[type]});
};
async function library(){
  try{const data=await api('/api/media');$('images').replaceChildren();for(const name of data.images){const item=el('div',undefined,'mediaitem');const img=el('img');img.src='/media/'+name;img.alt='Изображение медиатеки';item.append(img,button('Вставить',()=>insert({type:'image',name,alt:''})));$('images').append(item);}}
  catch(e){$('status').textContent=e.message;}
}
$('media').ontoggle=()=>{if($('media').open)library();};
$('upload').onclick=async()=>{
  const file=$('file').files[0];if(!current||busy||!file)return;
  if(file.size>5*1024*1024){$('status').textContent='Максимум 5 МиБ';return;}
  lock(true);
  try{
    const encoded=await new Promise((resolve,reject)=>{const reader=new FileReader();reader.onload=()=>resolve(String(reader.result).split(',')[1]);reader.onerror=()=>reject(Error('Не удалось прочитать файл'));reader.readAsDataURL(file);});
    const result=await post('/api/media',{image:encoded});insert({type:'image',name:result.name,alt:''});$('file').value='';await library();$('status').textContent='Изображение сохранено локально; сохрани статью отдельно.';
  }catch(e){$('status').textContent=e.message;}finally{lock(false);}
};
$('save').onclick=async()=>{
  if(!current||!dirty||busy)return;
  if(blocks.some(b=>b.type==='image'&&!b.alt.trim())){$('status').textContent='Заполни альтернативный текст изображения';return;}
  if(!confirm('Сохранить Markdown локально? Публикации не будет.'))return;
  lock(true);
  try{current=await post('/api/article',{key:current.key,revision:current.revision,body:B.join(blocks),blocks});const kept=!current.cache_warning;update();$('status').textContent=kept?'Сохранено локально. Проверь git diff.':'Markdown сохранён; не удалось сохранить структуру блоков на диске.';}
  catch(e){$('status').textContent=e.message;}finally{lock(false);}
};
window.addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue='';}});
function cacheKey(a){return 'gaming-studio:v1:'+a.key;}
function restoreBlocks(a){
  try{if(Array.isArray(a.blocks)&&B.join(a.blocks)===a.body)return a.blocks;const entry=JSON.parse(localStorage.getItem(cacheKey(a)));if(entry?.revision===a.revision&&Array.isArray(entry.blocks)&&B.join(entry.blocks)===a.body)return entry.blocks;}catch{}
  return B.split(a.body);
}
function cacheBlocks(a){
  try{localStorage.setItem(cacheKey(a),JSON.stringify({revision:a.revision,blocks}));return true;}catch{return false;}
}
async function refreshCatalog(){
  const data=await api('/api/catalog');articles=data.articles;articleMeta=data.metadata;token=data.token;list();return data;
}
refreshCatalog().then(()=>$('status').textContent=articles.length+' файлов').catch(e=>$('status').textContent=e.message);


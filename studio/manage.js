'use strict';
let navState=null, navDirty=false, navBusy=false;
const newDialog=$('new-dialog'), navDialog=$('nav-dialog');
$('new-page').onclick=()=>{if(!busy){$('new-error').textContent='';newDialog.showModal();}};
$('new-close').onclick=()=>{if(!busy)newDialog.close();};
$('new-form').onsubmit=async e=>{
  e.preventDefault();if(busy)return;
  if(dirty&&!confirm('Отменить несохранённые изменения текущей статьи?'))return;
  lock(true);$('new-form').querySelectorAll('input,select,button').forEach(x=>x.disabled=true);
  try{
    const a=await post('/api/create',{language:$('new-language').value,slug:$('new-slug').value,title:$('new-title').value});
    current=a;blocks=restoreBlocks(a);$('title').textContent=$('new-title').value;$('metadata').textContent=a.header;render();
    newDialog.close();$('new-form').reset();await refreshCatalog();
  }catch(e){$('new-error').textContent=e.message;}finally{lock(false);$('new-form').querySelectorAll('input,select,button').forEach(x=>x.disabled=false);}
};
function change(){navDirty=true;$('nav-error').textContent='Несохранённые изменения меню';}
function labelInput(parent,obj,key,label){const w=el('label',label,'field'),i=el('input');i.value=obj[key];i.maxLength=120;i.oninput=()=>{obj[key]=i.value;change();};w.append(i);parent.append(w);}
function shift(arr,i,j){if(j<0||j>=arr.length)return;[arr[i],arr[j]]=[arr[j],arr[i]];change();renderNav();}
function renderNav(){
  $('nav-groups').replaceChildren();
  navState.groups.forEach((g,i)=>{
    const box=el('section',undefined,'block'),bar=el('div',undefined,'blockbar');bar.append(el('strong',g.id),button('↑',()=>shift(navState.groups,i,i-1),i===0),button('↓',()=>shift(navState.groups,i,i+1),i===navState.groups.length-1),button('Удалить категорию',()=>{if(confirm('Убрать категорию из меню? Статьи сохранятся.')){navState.groups.splice(i,1);change();renderNav();}}));box.append(bar);
    labelInput(box,g,'en','Название EN');labelInput(box,g,'ru','Название RU');
    g.items.forEach((item,j)=>{
      const row=el('div',undefined,'nav-entry'),tools=el('div',undefined,'actions');tools.append(el('strong',item.key),button('↑',()=>shift(g.items,j,j-1),j===0),button('↓',()=>shift(g.items,j,j+1),j===g.items.length-1),button('Убрать',()=>{g.items.splice(j,1);change();renderNav();}));row.append(tools);labelInput(row,item,'en','EN');labelInput(row,item,'ru','RU');box.append(row);
    });
    const picker=el('select');picker.setAttribute('aria-label','Добавить статью в '+g.id);
    for(const k of [...new Set(articleMeta.map(a=>a.translation_key).filter(Boolean))].sort()){
      if(g.items.some(x=>x.key===k))continue;
      const option=el('option',k);option.value=k;picker.append(option);
    }
    const add=button('+ Пункт',()=>{const key=picker.value;if(!key)return;const en=articleMeta.find(a=>a.translation_key===key&&a.key.startsWith('_en/'));const ru=articleMeta.find(a=>a.translation_key===key&&a.key.startsWith('_ru/'));g.items.push({key,en:en?.title||ru?.title||key,ru:ru?.title||en?.title||key});change();renderNav();},!picker.options.length);
    box.append(picker,add);$('nav-groups').append(box);
  });
}
$('nav-open').onclick=async()=>{if(busy||navBusy)return;navBusy=true;try{navState=await api('/api/navigation');navDirty=false;$('nav-error').textContent='';renderNav();navDialog.showModal();}catch(e){$('status').textContent=e.message;}finally{navBusy=false;}};
$('nav-add').onclick=()=>{if(navBusy||!navState)return;const id=prompt('ID категории (латиница и дефисы):','gaming-gear');if(!id||!/^[a-z0-9-]{1,60}$/.test(id)||navState.groups.some(g=>g.id===id))return;navState.groups.push({id,en:id==='gaming-gear'?'Gaming Gear':id,ru:id==='gaming-gear'?'Игровые устройства':id,icon:'·',items:[]});change();renderNav();};
function closeNav(){if(!navBusy&&(!navDirty||confirm('Отменить несохранённые изменения меню?')))navDialog.close();}
$('nav-close').onclick=closeNav;navDialog.oncancel=e=>{e.preventDefault();closeNav();};
$('nav-save').onclick=async()=>{
  if(navBusy||!navDirty||!confirm('Сохранить меню локально?'))return;navBusy=true;
  const controls=[...navDialog.querySelectorAll('input,select,button')];const disabled=controls.map(x=>x.disabled);controls.forEach(x=>x.disabled=true);
  try{navState=await post('/api/navigation',{revision:navState.revision,groups:navState.groups});navDirty=false;$('nav-error').textContent='Меню сохранено. Проверь git diff.';}
  catch(e){$('nav-error').textContent=e.message;}finally{navBusy=false;controls.forEach((x,i)=>x.disabled=disabled[i]);}
};
window.addEventListener('beforeunload',e=>{if(navDirty&&navDialog.open){e.preventDefault();e.returnValue='';}});

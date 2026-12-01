'use strict';
let homeState=null,homeDirty=false,homeBusy=false;
const hd=$('home-dialog'),rd=$('review-dialog');
function renderHome(){
  const target=$('home-fields');target.replaceChildren();
  function visit(obj,key,parent,label){
    const value=obj[key];
    if(typeof value==='string'){
      const w=el('label',label,'field');const input=el(value.length>100?'textarea':'input');input.value=value;input.maxLength=1500;input.readOnly=value.startsWith('/');input.oninput=()=>{obj[key]=input.value;homeDirty=true;$('home-error').textContent='Несохранённые изменения';};w.append(input);parent.append(w);
    }else if(Array.isArray(value)){
      const box=el('section',undefined,'block');box.append(el('strong',label));value.forEach((v,i)=>visit(value,i,box,label+' '+(i+1)));parent.append(box);
    }
  }
  const page=homeState.content[$('home-lang').value];Object.keys(page).forEach(k=>visit(page,k,target,k));
}
$('home-open').onclick=async()=>{if(busy||homeBusy)return;homeBusy=true;try{homeState=await api('/api/home');homeDirty=false;$('home-error').textContent='';renderHome();hd.showModal();}catch(e){$('status').textContent=e.message;}finally{homeBusy=false;}};
$('home-lang').onchange=renderHome;
function closeHome(){if(!homeBusy&&(!homeDirty||confirm('Отменить несохранённые изменения?')))hd.close();}
$('home-close').onclick=closeHome;hd.oncancel=e=>{e.preventDefault();closeHome();};
$('home-save').onclick=async()=>{
  if(homeBusy||!homeDirty||!confirm('Сохранить главную страницу локально?'))return;
  homeBusy=true;const controls=[...hd.querySelectorAll('input,textarea,button,select')];controls.forEach(c=>c.disabled=true);
  try{homeState=await post('/api/home',{revision:homeState.revision,content:homeState.content});homeDirty=false;$('home-error').textContent='Сохранено локально.';}
  catch(e){$('home-error').textContent=e.message;}finally{homeBusy=false;controls.forEach(c=>c.disabled=false);}
};
window.addEventListener('beforeunload',e=>{if(homeDirty&&hd.open){e.preventDefault();e.returnValue='';}});
async function showReview(kind){
  if(busy||rd.open)return;
  $('review-title').textContent=kind==='inventory'?'Инвентаризация контента':'Git: изменения и история';
  $('review-note').textContent='Загрузка...';$('review-output').textContent='';rd.showModal();
  try{
    const d=await api('/api/'+kind);
    if(kind==='inventory'){
      $('review-note').textContent=d.articles.length+' файлов. Дата в метаданных не подтверждает актуальность фактов. Все статьи требуют содержательной проверки.';
      $('review-output').textContent=d.articles.map(a=>[a.key,a.title||'',a.last_checked||'no date',a.state].join(' · ')).join('\n');
    }else{
      $('review-note').textContent=d.notice+' Публикация только через проверенный PR.';
      $('review-output').textContent='STATUS\n'+d.status+'\nDIFF\n'+d.diff+'\nHISTORY\n'+d.history;
    }
  }catch(e){$('review-note').textContent=e.message;}
}
$('review-open').onclick=()=>showReview('review');$('inventory-open').onclick=()=>showReview('inventory');$('review-close').onclick=()=>rd.close();

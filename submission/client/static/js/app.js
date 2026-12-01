const API = window.API_BASE_URL;

window.apiFetch = async function(path, options={}) {
  const config={...options,headers:{'Accept':'application/json',...(options.body?{'Content-Type':'application/json'}:{}),...(options.headers||{})}};
  let response;
  try { response=await fetch(API+path,config); }
  catch(error) { throw new Error('Unable to reach the server. Please verify that the backend is running.'); }
  let data=null;
  try { data=await response.json(); } catch(error) { if(response.status!==204) throw new Error('Unexpected response from the server.'); }
  if(!response.ok) { const error=new Error(typeof data==='object'&&data.detail?data.detail:'Please correct the highlighted fields.'); error.status=response.status; error.data=data; throw error; }
  return data;
};

window.escapeHTML = value => String(value??'').replace(/[&<>'"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'})[c]);
window.toast=(title,message='',type='')=>{const box=document.createElement('div');box.className='toast '+type;box.innerHTML=`<strong>${escapeHTML(title)}</strong>${escapeHTML(message)}`;document.querySelector('#toast-stack').appendChild(box);setTimeout(()=>box.remove(),4200)};
window.showFieldErrors=(errors)=>{document.querySelectorAll('.field').forEach(f=>f.classList.remove('invalid'));Object.entries(errors||{}).forEach(([name,messages])=>{const field=document.querySelector(`[name="${name}"]`)?.closest('.field');if(field){field.classList.add('invalid');field.querySelector('.error').textContent=Array.isArray(messages)?messages.join(' '):messages}})};
window.clearFieldErrors=()=>document.querySelectorAll('.field').forEach(f=>{f.classList.remove('invalid');const e=f.querySelector('.error');if(e)e.textContent=''});

document.querySelector('.menu-toggle')?.addEventListener('click',()=>document.querySelector('.sidebar').classList.toggle('open'));
const path=location.pathname;
document.querySelectorAll('[data-nav]').forEach(a=>a.classList.toggle('active',(path==='/'&&a.dataset.nav==='dashboard')||(path.startsWith('/departments')&&a.dataset.nav==='departments')||(path.startsWith('/students')&&a.dataset.nav==='students')));

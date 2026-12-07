function mobileTables(root=document){root.querySelectorAll('table').forEach(table=>{table.classList.add('mobile-cards');if(table.querySelector('[data-qty]'))table.classList.add('order-entry');const labels=[...table.querySelectorAll('thead th')].map(th=>th.textContent.replace('↕','').trim());table.querySelectorAll('tbody tr').forEach(row=>[...row.cells].forEach((cell,i)=>{if(cell.colSpan>1||cell.querySelector('.mobile-cell-label'))return;const label=document.createElement('span');label.className='mobile-cell-label';label.setAttribute('aria-hidden','true');label.textContent=labels[i]||'';cell.prepend(label);}));});}
const mobileRender=render;
render=function(){mobileRender();mobileTables();};
const mobileRows=renderRows;
renderRows=function(){mobileRows();mobileTables();};
const mobileDetail=showOrderDetail;
showOrderDetail=function(id){mobileDetail(id);mobileTables(document.getElementById('modal'));};
render();
const localLogin=login;
login=function(){
  localLogin();
  if(!DBCloud.isConfigured())return;
  const panel=$('#main .login'),form=$('#loginForm'),email=form.elements.namedItem('username'),password=form.elements.namedItem('password');
  email.name='email';email.type='email';email.removeAttribute('pattern');email.maxLength=255;email.autocomplete='email';email.placeholder='nombre@correo.cl';email.parentElement.firstChild.textContent='Correo electrónico';
  password.removeAttribute('pattern');password.maxLength=255;
  panel.querySelector('.demo-access')?.remove();
  form.onsubmit=async event=>{
    event.preventDefault();
    if(!form.reportValidity())return;
    try{
      const context=await DBCloud.signIn(email.value.trim(),password.value);
      db=context.data;user=context.user;view='home';go('home',null,true);
    }catch(error){tell(error.message,true);}
  };
  const access=document.createElement('div');access.className='demo-access';
  access.innerHTML='<div class="eyebrow">Base compartida</div><p>Productos y pedidos se guardan en la base del proyecto.</p><button type="button" id="createCloudAccount">Crear cuenta de local</button><p class="help">Cada local ve sus pedidos; administración puede revisar todos.</p><p class="help"><a href="demostracion.html">Probar demostración sin crear cuenta</a></p>';
  panel.append(access);
  access.querySelector('#createCloudAccount').onclick=async()=>{
    if(!form.reportValidity())return;
    if(password.value.length<6){tell('La contraseña debe tener al menos 6 caracteres.',true);return;}
    try{
      const result=await DBCloud.signUp(email.value.trim(),password.value);
      if(result.confirmationRequired){tell('Cuenta creada. Confirma el correo antes de iniciar sesión.');return;}
      db=result.data;user=result.user;view='home';go('home',null,true);
    }catch(error){tell(error.message,true);}
  };
};
render();
if(DBCloud.isConfigured()){
  DBCloud.restore().then(context=>{
    if(!context)return;
    db=context.data;user=context.user;view='home';render();
  }).catch(error=>{render();tell('No se pudo abrir la base compartida. '+error.message,true);});
  window.setInterval(async()=>{
    if(!DBCloud.isAuthenticated()||dirty)return;
    try{const fresh=await DBCloud.refreshIfChanged(db);if(fresh){db=fresh;render();}}
    catch(error){console.warn('No se pudieron actualizar los datos compartidos:',error.message);}
  },30000);
}

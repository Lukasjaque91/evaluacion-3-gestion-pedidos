function mobileTables(root=document){root.querySelectorAll('table').forEach(table=>{table.classList.add('mobile-cards');if(table.querySelector('[data-qty]'))table.classList.add('order-entry');const labels=[...table.querySelectorAll('thead th')].map(th=>th.textContent.replace('↕','').trim());table.querySelectorAll('tbody tr').forEach(row=>[...row.cells].forEach((cell,i)=>{if(cell.colSpan>1||cell.querySelector('.mobile-cell-label'))return;const label=document.createElement('span');label.className='mobile-cell-label';label.setAttribute('aria-hidden','true');label.textContent=labels[i]||'';cell.prepend(label);}));});}
const mobileRender=render;
render=function(){mobileRender();mobileTables();};
const mobileRows=renderRows;
renderRows=function(){mobileRows();mobileTables();};
const mobileDetail=showOrderDetail;
showOrderDetail=function(id){mobileDetail(id);mobileTables(document.getElementById('modal'));};
render();

// 50 perfiles sintéticos: no son participantes reales ni una prueba visual/concurrente.
const C=require('../js/core.js'),assert=require('node:assert/strict'),fs=require('fs');
const phase=process.argv[2]||'despues';
const customer={name:'Ana Pérez',run:'12.345.678-5',phone:'+56987654321',email:'ana@example.cl',address:'Local central'};
const row=(qty=1,id=101)=>({qty,productId:id});
const order=(db,qty=1,owner='user')=>C.saveOrder(db,customer,[row(qty)],owner);
const scenarios=[
 ['Pedido completo y aprobación',(db,n)=>{const o=order(db,n+1);assert.equal(o.total,1290*(n+1));C.process(db,o.id,'Sí',n%2?'Bodega':'Producción');assert.equal(db.products[0].qty,149-n);assert.throws(()=>C.process(db,o.id,'Sí','Bodega'));}],
 ['Edición, propietario y eliminación',(db,n)=>{const o=order(db,n+1,'local'+n);assert.throws(()=>C.saveOrder(db,customer,[row(2)],'otro',o.id));C.saveOrder(db,customer,[row(n+3)],'local'+n,o.id);assert.equal(o.total,(n+3)*1290);assert.throws(()=>C.removeOrder(db,o.id,'otro'));C.removeOrder(db,o.id,'local'+n);assert.equal(db.orders.length,0);}],
 ['Cantidades inválidas sin guardar parcialmente',(db,n)=>{const invalid=[-1,0,101,1.5,''][n],before=JSON.stringify(db);assert.throws(()=>order(db,invalid));assert.equal(JSON.stringify(db),before);}],
 ['Dos pedidos que compiten por el stock',(db,n)=>{db.products[0].qty=10+n;const a=order(db,8+n),b=order(db,8+n);C.process(db,a.id,'Sí','Bodega');assert.throws(()=>C.process(db,b.id,'Sí','Bodega'));assert.equal(db.products[0].qty,2);assert.equal(b.status,'Ingresado');}],
 ['Pendiente, rechazo y conservación de inventario',(db,n)=>{const o=order(db,n+5);C.process(db,o.id,'Pendiente','Bodega');assert.equal(db.products[0].qty,150);C.process(db,o.id,'No','Producción');assert.equal(db.products[0].qty,150);assert.equal(o.status,'Rechazado');}],
 ['Nombre de producto demasiado largo',(db,n)=>{const before=JSON.stringify(db);assert.throws(()=>C.product(db,{name:'P'.repeat(256+n),qty:10,price:500,enabled:'true'}));assert.equal(JSON.stringify(db),before);}],
 ['Correo mal formado',(db,n)=>{const email=['ana@@local.cl','ana@local..cl','ana@.local.cl','ana@local.cl.','ana@otra@local.cl'][n];assert.ok(C.contactErrors({...customer,email}).email,'Se aceptó correo inválido: '+email);assert.throws(()=>C.saveOrder(db,{...customer,email},[row()],'user'));}],
 ['Búsqueda de productos con y sin acentos',(db,n)=>{const query=['brocoli','BROCOLI','brócoli',' bró ','bróCOLI'][n];assert.ok(C.search(db,query).some(p=>p.id===107),'No encontró brócoli con '+query);db.products[6].enabled=false;assert.equal(C.search(db,query).length,0);}],
 ['Total fuera de la precisión monetaria segura',(db,n)=>{db.products[0].price=Number.MAX_SAFE_INTEGER-n;const before=JSON.stringify(db);assert.throws(()=>order(db,100),'Se guardó un total que pierde precisión');assert.equal(JSON.stringify(db),before);}],
 ['Producto usado, precio e histórico protegidos',(db,n)=>{const o=order(db,n+1);assert.throws(()=>C.product(db,{name:'Tallarines',qty:20,price:1300,enabled:'true'},101));assert.throws(()=>C.removeProduct(db,101));C.process(db,o.id,'Sí','Bodega');assert.throws(()=>C.saveOrder(db,customer,[row()],'user',o.id));assert.throws(()=>C.removeOrder(db,o.id,'user'));}]
];
const localTypes=['Almacén de barrio','Minimarket','Supermercado pequeño','Local de abarrotes','Sucursal de cadena'];
const results=[];
for(let group=0;group<scenarios.length;group++)for(let n=0;n<5;n++){
 const [scenario,run]=scenarios[group],id=group*5+n+1;let error='';try{run(C.initial(),n);}catch(e){error=e.message;}
 results.push({perfil:`SIM-${String(id).padStart(2,'0')}`,local:localTypes[n],escenario:scenario,resultado:error?'FALLA':'PASA',detalle:error});
}
const report={tipo:'Simulación automatizada, sin participantes humanos',alcance:'50 perfiles sintéticos, 10 recorridos con 5 variantes. Ejecución secuencial sobre la lógica; no valida interacción visual ni concurrencia real.',fase:phase,total:results.length,aprobados:results.filter(r=>r.resultado==='PASA').length,fallidos:results.filter(r=>r.resultado==='FALLA').length,results};
const out='test-results';
fs.writeFileSync(`${out}/simulacion-50-${phase}.json`,JSON.stringify(report,null,2));
console.log(`${report.aprobados}/50 aprobados; ${report.fallidos} fallidos (${phase}).`);
for(const r of results.filter(r=>r.resultado==='FALLA'))console.log(r.perfil+' '+r.escenario+': '+r.detalle);
if(report.fallidos)process.exitCode=1;

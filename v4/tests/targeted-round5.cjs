/* Guard the requested restorations and all previously locked construction. */
const fs=require('node:fs'),cp=require('node:child_process'),assert=require('node:assert/strict');
const read=p=>fs.readFileSync(p,'utf8'),at=(rev,p)=>cp.execFileSync('git',['show',rev+':'+p],{encoding:'utf8'}),r4='f2b838dde3e317fa408eb86654330c10d7ad3e9d',pre='d90ed73';
const slice=(s,a,b)=>{assert(s.includes(a)&&s.includes(b));return s.slice(s.indexOf(a),s.indexOf(b))};
const checks=[];
for(const p of ['v4/layout.js','v4/window-alcove.js','v4/toilet-model.js','v4/bedroom-rug.js','v4/tests/capture-owner-final.cjs','v4/assets/models/bedroom-soft.glb','v4/assets/models/bathroom-door-mop.glb','v4/assets/models/sofa-refined.glb','v4/assets/models/curtains-refined.glb','v4/assets/models/hallway-refined.glb']){assert(fs.readFileSync(p).equals(cp.execFileSync('git',['show',r4+':'+p],{maxBuffer:32e6})),p);checks.push('UNCHANGED '+p)}
for(const [p,a,b,rev]of [
 ['v4/room-details.js',' function box(',' function bar(',pre],
 ['v4/room-details.js',' function basin()',' function shower()',pre],
 ['v4/room-details.js','  // Locked 04 RIGHT view','  box(5.95,1.68,6.24',r4],
 ['v4/room-details.js','  box(5.95,1.68,6.24','  // The three triangular trays',r4],
 ['v4/tools/refined_props.py','def niche_products():','def refined_bathroom():',r4],
 ['v4/tools/refined_props.py','def plush():','def physical_frame(',r4],
 ['v4/tools/refined_props.py','def console_details():','def niche_products():',r4],
 ['v4/webgl.js',' // Source-plan shell',' // Detail mesh',r4],
 ['v4/webgl.js',' // Entrance construction',' const glass=alcove.glass',r4],
 ['v4/webgl.js',' // Door transforms',' const roomShadowLights',r4]
]){assert.equal(slice(read(p),a,b),slice(at(rev,p),a,b),p+' '+a);checks.push('MATCH '+rev+' '+a.trim())}
const tap=slice(read('v4/tools/refined_furnishings.py')," surface('Gooseneck mixer contacting escutcheon'",' # Five white doors').replaceAll('6.90','6.845').replaceAll('6.81','6.755').replaceAll('6.65','6.595').replaceAll('6.87','6.815');assert.equal(tap,slice(at(r4,'v4/tools/refined_furnishings.py')," surface('Gooseneck mixer contacting escutcheon'",' # Five white doors'));checks.push('Existing tap shape/contact base preserved; only original Z placement restored');
const slippers=slice(read('v4/tools/refined_props.py'),' # Left/right flip-flop soles',' # A real hanging rectangular towel').replace('[(5.64,4.52),(5.63,4.62)]','[(5.47,4.72),(5.57,4.76)]').replace('shoeStart=set(bpy.context.scene.objects);v=[]','v=[]').replace('  reorient_new(shoeStart,x,z,1.54 if i==0 else 1.62)\n','');assert.equal(slippers,slice(at(pre,'v4/tools/refined_props.py'),' # Left/right flip-flop soles',' # A real hanging rectangular towel'));checks.push('Original small slipper geometry/materials retained; owner-approved placement/rotation only');
(async()=>{
 const T=await import('../vendor/three.module.min.js'),{refinedMaterials}=await import('../refined-materials.js');
 const f=refinedMaterials(()=>new T.Texture()),steel=new T.MeshStandardMaterial({name:'Refined brushed stainless steel'}),textile=new T.MeshStandardMaterial({name:'Refined towel textile'});
 const bathSteel=f.material(steel,'bathroom'),kitchenSteel=f.material(steel,'kitchen'),bathTextile=f.material(textile,'bathroom');assert.equal(bathSteel.roughness,.42);assert.equal(kitchenSteel.roughness,.29);assert.equal(bathTextile.normalScale.x,.09);assert.equal(bathTextile.sheen,.42);f.setEnvironment('bathroom',new T.Texture());assert.equal(bathSteel.envMap,null);assert.equal(bathTextile.envMap,null);
 checks.push('Bathroom pre-Round 4 brushed metal/textile/environment response');
 const source=read('v4/webgl.js'),start=source.indexOf(' const leafCount='),end=source.indexOf(' const core=',start),current=source.slice(start,end),before=at(r4,'v4/webgl.js'),old=before.slice(before.indexOf(' const leafCount='),before.indexOf(' const core=',before.indexOf(' const leafCount=')));
 const foliage=[];
 for(const mobile of [false,true]){const run=s=>new Function('THREE','matchMedia','foliage',s+';return {leafGeometry,leafCount};')(T,()=>({matches:mobile}),{}),a=run(old),b=run(current);assert.deepEqual(a.leafGeometry.attributes.position.array,b.leafGeometry.attributes.position.array);assert.deepEqual(a.leafGeometry.attributes.uv.array,b.leafGeometry.attributes.uv.array);assert.deepEqual(a.leafGeometry.attributes.normal.array,b.leafGeometry.attributes.normal.array);const ai=a.leafGeometry.index.array,bi=b.leafGeometry.index.array;let j=0;for(let i=0;i<ai.length;i+=3){if(ai[i]===bi[j]&&ai[i+1]===bi[j+1]&&ai[i+2]===bi[j+2]){j+=3;continue}const points=[...ai.slice(i,i+3)].map(k=>new T.Vector3().fromBufferAttribute(a.leafGeometry.attributes.position,k));assert.equal(points[1].sub(points[0]).cross(points[2].sub(points[0])).lengthSq(),0,'Only exactly zero-area triangles may be removed')}assert.equal(j,bi.length);foliage.push({mobile,leaves:a.leafCount,sourceTrianglesBefore:ai.length/3,sourceTrianglesAfter:bi.length/3,removedInstancedTriangles:(ai.length-bi.length)/3*648,positionsUVsNormals:'BIT_IDENTICAL',allRetainedFaces:'IDENTICAL'})}
 const out=process.env.HW_PROOF_DIR||'v4/qa/targeted-round5';fs.mkdirSync(out,{recursive:true});const result={result:'PASS',checks,foliage,note:'Restoration and lock proof, not visual acceptance.'};fs.writeFileSync(out+'/restoration-lock-proof.json',JSON.stringify(result,null,2));console.log(JSON.stringify(result));
})().catch(e=>{console.error(e);process.exit(1)});

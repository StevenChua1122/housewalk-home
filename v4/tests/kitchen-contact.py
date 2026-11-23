"""Inspect exported triangles: drying-cloth collision/support and tap/filter separation."""
import bpy,json,os,math
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
root=Path(__file__).resolve().parents[1];out=Path(os.environ.get('HW_PROOF_DIR',str(root/'qa/targeted-round5')));out.mkdir(parents=True,exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
for f in ['kitchen-refined.glb','final-room-props.glb']:bpy.ops.import_scene.gltf(filepath=str(root/'assets/models'/f))
bpy.context.view_layer.update()
def norm(s):return s.lower().replace('_',' ')
def hasmat(o,text):return o.type=='MESH' and any(text in norm(m.name) for m in o.data.materials)
def verts(o):return [o.matrix_world@v.co for v in o.data.vertices]
def triangles(o):
 o.data.calc_loop_triangles();vv=verts(o);return [(vv[t.vertices[0]],vv[t.vertices[1]],vv[t.vertices[2]]) for t in o.data.loop_triangles]
stone=next(o for o in bpy.context.scene.objects if hasmat(o,'stone countertop'));cloth=[o for o in bpy.context.scene.objects if hasmat(o,'grey drying textile') or (o.parent and 'Kitchen simplified countertop' in o.parent.name and hasmat(o,'grey plush textile'))] # includes sewn hems
st=triangles(stone);sv=[v for t in st for v in t];bvh=BVHTree.FromPolygons(sv,[(i,i+1,i+2) for i in range(0,len(sv),3)],all_triangles=True)
inside=[];crossings=[];support=[]
for o in cloth:
 for p in verts(o):
  q,n,index,d=bvh.find_nearest(p)
  if q is not None and (p-q).dot(n)<-.00015:inside.append({'point':list(p),'depth':d})
  if -p.y>=6.33 and p.z>.907:
   q,n,index,d=bvh.ray_cast(p+Vector((0,0,.02)),Vector((0,0,-1)),.1)
   if q is not None:support.append(p.z-q.z)
 for tri in triangles(o):
  for a,b in [(tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0])]:
   direction=b-a;length=direction.length
   if length<1e-7:continue
   q,n,index,d=bvh.ray_cast(a+direction.normalized()*1e-6,direction.normalized(),length-2e-6)
   if q is not None:crossings.append({'point':list(q),'length':length})
filterBody=next(o for o in bpy.context.scene.objects if hasmat(o,'joven filter white polymer'))
def bounds(points):return {'min':[min(p[k] for p in points) for k in range(3)],'max':[max(p[k] for p in points) for k in range(3)]}
fb=bounds(verts(filterBody));tap=[]
for o in bpy.context.scene.objects:
 if hasmat(o,'polished chrome') and o.parent and o.parent.name.startswith('Kitchen fixed'):
  tap.extend(p for p in verts(o) if 3.90<p.x<4.05 and .92<p.z<1.32 and -6.95<p.y<-6.60)
assert tap,'Tap vertices not found'
tb=bounds(tap);gap=tb['min'][0]-fb['max'][0]
window=[];sink=[]
for o in bpy.context.scene.objects:
 if o.type!='MESH' or not o.parent or not o.parent.name.startswith('Kitchen fixed'):continue
 for tri in triangles(o):
  if (hasmat(o,'satin black enamel') or hasmat(o,'black rubber')) and all(3.4<p.x<4.43 and 1.02<p.z<1.76 and 6.88<-p.y<7.0 for p in tri):window.append(tri)
 if hasmat(o,'brushed stainless'):
  sink.extend(p for p in verts(o) if 3.60<p.x<4.25 and .73<p.z<.93)
wv=[p for tri in window for p in tri];windowBVH=BVHTree.FromPolygons(wv,[(i,i+1,i+2) for i in range(0,len(wv),3)],all_triangles=True)
loose=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.parent and (o.parent.name.startswith('Kitchen separate water purifier') or (o.parent.name.startswith('Kitchen simplified countertop') and not any('black' in norm(m.name) for m in o.data.materials)))]
windowCrossings=0
for o in loose:
 for tri in triangles(o):
  for a,b in [(tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0])]:
   d=b-a;length=d.length
   if length>2e-6 and windowBVH.ray_cast(a+d.normalized()*1e-6,d.normalized(),length-2e-6)[0] is not None:windowCrossings+=1
assert window,'Window triangles not found'
# Restored original faucet versus the unchanged manufactured window frame.
tapWindowCrossings=0
for o in bpy.context.scene.objects:
 if not (hasmat(o,'polished chrome') and o.parent and o.parent.name.startswith('Kitchen fixed')):continue
 for tri in triangles(o):
  if not all(3.90<p.x<4.05 and .92<p.z<1.32 and 6.60<-p.y<6.95 for p in tri):continue
  for a,b in [(tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0])]:
   v=b-a;length=v.length
   if length>2e-6 and windowBVH.ray_cast(a+v.normalized()*1e-6,v.normalized(),length-2e-6)[0] is not None:tapWindowCrossings+=1
# Canister cannot be treated as supported simply because its Y anchor matches the counter.
filterSupport=[];filterUnsupported=[]
for i in range(16):
 a=i*math.tau/16;p=Vector(((fb['min'][0]+fb['max'][0])/2+.040*math.cos(a),(fb['min'][1]+fb['max'][1])/2+.040*math.sin(a),.928))
 q,n,index,d=bvh.ray_cast(p,Vector((0,0,-1)),.05)
 (filterSupport if q is not None else filterUnsupported).append(list(p))
# Check retained countertop items too: restoring the basin can expose their support conflicts.
otherSupport=[]
for name,mat,cx,cz,r in [('utensil crock','warm white polymer',4.18,6.84,.053),('green soap bottle','green soap polymer',3.88,6.83,.035)]:
 foot=[]
 for o in bpy.context.scene.objects:
  if not (hasmat(o,mat) and o.parent and o.parent.name.startswith('Kitchen simplified countertop')):continue
  foot.extend(p for p in verts(o) if abs(p.z-.908)<.00001 and abs(p.x-cx)<r and abs(-p.y-cz)<r)
 unique={tuple(round(float(v),7) for v in p):p for p in foot};miss=[];hit=[]
 for p in unique.values():
  q,n,index,d=bvh.ray_cast(p+Vector((0,0,.03)),Vector((0,0,-1)),.05)
  (miss if q is None else hit).append(list(p))
 assert unique,'Countertop object footprint not found: '+name
 otherSupport.append({'object':name,'actualFootprintSamples':len(unique),'supportedSamples':len(hit),'unsupportedSamples':len(miss),'unsupportedLocations':miss})
result={'result':'PASS' if not inside and not crossings and min(support)>-.00015 and max(support)<.007 and gap>.10 and windowCrossings==0 and not filterUnsupported and not tapWindowCrossings and not any(v['unsupportedSamples'] for v in otherSupport) else 'FAIL','otherRetainedCountertopSupport':otherSupport,'componentResults':{'otherCountertopSupport':'PASS' if not any(v['unsupportedSamples'] for v in otherSupport) else 'FAIL','cloth':'PASS' if not inside and not crossings else 'FAIL','filterCounterSupport':'PASS' if not filterUnsupported else 'FAIL','restoredTapVersusFixedWindowFrame':'PASS' if not tapWindowCrossings else 'FAIL','looseObjectsVersusWindowFrame':'PASS' if not windowCrossings else 'FAIL'},'units':'metres','coordinateSystem':'Blender X,-Z,Y from runtime','cloth':{'meshes':len(cloth),'verticesInsideStone':len(inside),'triangleEdgeCrossings':len(crossings),'stoneSupportSamples':len(support),'supportClearanceMin':min(support),'supportClearanceMax':max(support),'bounds':bounds([p for o in cloth for p in verts(o)]),'penetrations':inside[:10],'crossings':crossings[:10]},'windowContact':{'restoredTapTriangleEdgeCrossings':tapWindowCrossings,'restoredTapNote':'Original pre-Round 4 anchor restored; existing manufactured profile retained. Any conflict with the locked frame requires owner-approved correction, not another tap translation.','looseObjectTriangleEdgeCrossings':windowCrossings,'windowTriangles':len(window),'sinkRimZBounds':[min(-p.y for p in sink),max(-p.y for p in sink)],'counterFrontZ':6.31,'mainWindowFrameFrontZ':6.895,'expectedFrontLedge':.145,'expectedRearLedge':.010},'filterCounterSupport':{'supportedSamples':len(filterSupport),'unsupportedSamples':len(filterUnsupported),'unsupportedLocations':filterUnsupported,'note':'Downward rays from a 40 mm footprint ring must hit the unchanged stone, not the sink interior.'},'separateObjects':{'filterCanister':fb,'fixedSinkTap':tb,'horizontalBodyGap':gap,'filterOwnSmallOutlet':True,'whiteFlexibleHoseConnectsSeparateFilterToTapDiverter':True,'tapAnchorRound4':[3.95,.94,6.845],'tapAnchorRestored':[3.95,.94,6.90],'basinCenterRound4':[3.92,6.565],'basinCenterRestored':[3.92,6.67],'reason':'Restore pre-Round 4 basin/tap without changing cabinet/counter/window envelopes.'},'limit':'Exact exported mesh collision/support checks, not acceptance of artwork or full visual match.'}
(out/'kitchen-contact-proof.json').write_text(json.dumps(result,indent=2));print('KITCHEN_CONTACT',json.dumps(result),flush=True)
assert result['result']=='PASS'

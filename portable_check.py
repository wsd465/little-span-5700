import bpy,sys,json,math
from pathlib import Path
root=Path(sys.argv[sys.argv.index('--')+1]).resolve()
for j in range(1,7):
 name=f'SH0{j}0';bpy.ops.wm.open_mainfile(filepath=str(root/'01_project'/(name+'.blend')))
 s=bpy.context.scene;assert not bpy.data.libraries and not bpy.utils.blend_paths() and s.rigidbody_world.point_cache.is_baked
 assert s.camera.animation_data.action and len(s.objects['Bridge controls'].pose.bones)==10 and s.objects['SWEEP'].animation_data.action
 assert (s.render.resolution_x,s.render.resolution_y,s.render.fps,s.frame_start,s.frame_end,s.cycles.samples)==(1920,1080,24,1,240,24)
 orig=json.loads((root/'03_cache'/(name+'.json')).read_text());ang=[];err=0
 for f in range(1,241):
  s.frame_set(f);v=s.objects['Cherry'].matrix_world.translation
  err=max(err,max(abs(q-w) for q,w in zip(v,orig[f-1])))
  ang.append(math.degrees(math.atan2(s.camera.location.y,s.camera.location.x)))
 deg=sum((y-x+180)%360-180 for x,y in zip(ang,ang[1:]))
 assert j!=5 or abs(deg-360)<.1
 assert err<.0001
 print('PASS',name,'ball error',err,'azimuth',round(deg,6),'objects',len(s.objects),'materials',len(bpy.data.materials),'cache',s.rigidbody_world.point_cache.is_baked)
bpy.ops.wm.open_mainfile(filepath=str(root/'05_edit/Little_Span.blend'))
s=bpy.context.scene;paths=bpy.utils.blend_paths(absolute=False)
assert len(s.sequence_editor.strips)==7 and s.frame_end==1440
for p in paths:
 path=Path(bpy.path.abspath(p)).resolve()
 assert p.startswith('//') and path.is_relative_to(root) and path.is_file(),p
print('PASS 7 projects / 1440 frames / 0 missing /',len(paths),'relative references')

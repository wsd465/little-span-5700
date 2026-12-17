import bpy,json
from pathlib import Path
p=Path(__file__).resolve().parent
a=json.loads((p/'ball.json').read_text())
s=bpy.context.scene
b=[]
for f in range(1,241):
    s.frame_set(f);b.append(list(bpy.data.objects['Ball'].matrix_world.translation))
err=max(abs(u-v) for x,y in zip(a,b) for u,v in zip(x,y))
out=dict(version=bpy.app.version_string,baked=s.rigidbody_world.point_cache.is_baked,start=b[0],end=b[-1],cross=next(i for i,x in enumerate(b,1) if x[0]>=0),max_error=err,frames=len(b))
print('RESULT',out,flush=True)
(p/'test_results.json').write_text(json.dumps(out,indent=2))

import bpy,math,json,time,sys
from pathlib import Path
p=Path(__file__).resolve().parent
s=bpy.context.scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
s.render.fps=24
s.frame_start=1
s.frame_end=240
def body(name,location,dim,tilt=0,ball=False):
    if ball:bpy.ops.mesh.primitive_uv_sphere_add(radius=.32,location=location)
    else:bpy.ops.mesh.primitive_cube_add(size=1,location=location)
    o=bpy.context.object;o.name=name
    if not ball:o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.rotation_euler.y=tilt
    bpy.ops.rigidbody.object_add()
    rb=o.rigid_body;rb.type='ACTIVE' if ball else 'PASSIVE';rb.collision_shape='SPHERE' if ball else 'BOX'
    rb.friction=.6;rb.restitution=.02;rb.use_margin=True;rb.collision_margin=.001
    return o
body('Ramp',(0,0,-.1),(12,5,.2),.045)
for y in [-1,1]:body('Pier',(0,y,.6),(.85,.6,1.2))
body('Beam',(0,0,1.45),(.85,2.6,.5))
body('Stop',(3,0,.25),(.2,2,1))
ball=body('Ball',(-3,0,.46),None,ball=True)
w=s.rigidbody_world;w.substeps_per_frame=10;w.solver_iterations=15;c=w.point_cache;c.frame_start=1;c.frame_end=240
s.frame_set(1)
with bpy.context.temp_override(point_cache=c):bpy.ops.ptcache.bake(bake=True)
assert c.is_baked
def pos():
    a=[]
    for f in range(1,241):
        bpy.context.scene.frame_set(f);a.append(list(bpy.data.objects['Ball'].matrix_world.translation))
    return a
a=pos();s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(p/'Bridge_test.blend'))
print('Bridge test',a[0],a[119],a[-1],flush=True)
(p/'ball.json').write_text(json.dumps(a))

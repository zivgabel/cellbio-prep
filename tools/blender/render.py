"""blender -b --factory-startup -P tools/blender/render.py -- OUTDIR [ch01-1 ch02 ...]   renders figures (all when none is named) as PNG with alpha"""
import bpy, sys, os, time, traceback
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
import kit, scenes, terms
pr = None
av = sys.argv[sys.argv.index("--") + 1:]; out, want = av[0], av[1:]
for n, (w, h, f) in kit.FIGS.items():
    if want and not any(n == x or n.startswith(x + "-") for x in want): continue
    t = time.time(); kit.setup(w, h)
    p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "OPTIX"; p.refresh_devices()
    for d in p.devices: d.use = d.type == "OPTIX"
    try:
        f(); bpy.context.scene.render.filepath = os.path.join(out, n + ".png"); bpy.ops.render.render(write_still=True); print("FIG", n, round(time.time() - t, 1), flush=True)
    except Exception: print("FIGERROR", n); traceback.print_exc()

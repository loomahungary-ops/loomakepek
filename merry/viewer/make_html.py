"""Egyetlen, önálló HTML-be csomagolja a 3D látványtervet.
Használat: python make_html.py <data_dir> <bundle.js> <kimenet.html>"""
import base64, sys, pathlib
data, bundle, out = map(pathlib.Path, sys.argv[1:4])
t = (pathlib.Path(__file__).parent / "template.html").read_text(encoding="utf-8")
t = t.replace("/*META*/", (data / "meta.json").read_text())
t = t.replace("/*GLB*/", base64.b64encode((data / "merry.glb").read_bytes()).decode())
t = t.replace("/*BUNDLE*/", bundle.read_text(encoding="utf-8").replace("</script", "<\\/script"))
out.write_text(t, encoding="utf-8")
print(out, len(t) // 1024, "KiB")

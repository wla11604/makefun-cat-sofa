import pathlib
import shutil

src = pathlib.Path(__file__).with_name("cat.png")
out = pathlib.Path("/output/entry.png")
out.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out)
print(f"wrote {out} ({out.stat().st_size} bytes)")

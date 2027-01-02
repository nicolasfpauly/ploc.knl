"""Stage the single-file PLOC sources for HK 3.4 beta 35, leaving 3.3 intact."""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
root = Path(__file__).resolve().parents[1]
sdk = Path(os.environ["KENNEL"])
out = root.parent / "plugins/hundekraft-3.4/ploc.knl"
out.parent.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp) / "plugins/ploc"
    shutil.copytree(root / "plugins/ploc", src)
    manifest = json.loads((src / "plugin-standalone.json").read_text())
    manifest.update(plugin_api=3, version="0.7.0-hk35")
    (src / "plugin.json").write_text(json.dumps(manifest))
    # Migrate page flag access only in the standalone build.
    for path in [*src.glob("*.c"), *src.glob("*.h")]:
        s = path.read_text().replace("op1_eng_page[2]=op1_eng_page[3]=0;", "{op1_engine_page_set(3,0);op1_engine_page_set(2,0);}")
        s = re.sub(r"op1_eng_page\[(\d)\]=(?!=)([^;]+);", r"op1_engine_page_set(\1,\2);", s)
        s = re.sub(r"op1_eng_page\[(\d)\]", r"op1_engine_page_get(\1)", s)
        assert "op1_eng_page" not in s
        path.write_text(s)
    shutil.copytree(root / "tests", Path(tmp) / "tests")
    mock = Path(tmp)/"page.c"
    mock.write_text("""#include <stdint.h>
extern volatile uint8_t op1_eng_page[4];
int op1_engine_page_get(int i){return op1_eng_page[i];}
void op1_engine_page_set(int i,int v){op1_eng_page[i]=v;}
""")
    for name in ("standalone", "screen", "legacy_screen"):
        test = Path(tmp)/f"tests/test_ploc_{name}.c"
        if name != "standalone":
            test.write_text("int op1_engine_page_get(int); void op1_engine_page_set(int,int);\n" + ("#define op1_raster_line(...) ((void)0)\n" if name == "screen" else "") + test.read_text())
        subprocess.run(["clang", mock, "-DPLOC_STANDALONE", "-std=c11", "-O2", "-I", sdk/"synth_sdk", Path(tmp)/f"tests/test_ploc_{name}.c", "-lm", "-o", Path(tmp)/"test"], check=True)
        subprocess.run([Path(tmp)/"test"], check=True)
    subprocess.run([sys.executable, sdk/"tools/kennel/pack.py", src, "-o", out, "--toolchain", os.environ["TC"]], check=True)

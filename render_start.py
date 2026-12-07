"""Read-only cloud viewer; no connection to the desktop or research simulator."""
import os,sys
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
os.environ["UAV_READ_ONLY"]="true"
os.environ.setdefault("UAV_BIND_HOST","0.0.0.0")
from nicegui import app
@app.get("/healthz")
def health():
    return {"status":"ok","regions":["bundang","teheran"],"read_only":True}
from nicegui_dashboard.__main__ import main
if __name__=="__main__":
    sys.argv=[sys.argv[0],"app","--read-only","--data-root","data/results","--port",os.environ.get("PORT","10000")]
    main()

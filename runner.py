import sys
import json
import builtins

sys.path.insert(0, sys.argv[2])  # project directory passed as arg

from pipeline import run_research_pipeline

topic = sys.argv[1]
_orig_print = builtins.print

def _patched_print(*args, **kwargs):
    _orig_print(*args, **kwargs)
    text = " ".join(str(a) for a in args).lower()
    if "reader agent" in text:
        sys.stdout.write("EVENT:" + json.dumps({
            "type": "step", "active": 2, "done": [1],
            "progress": 35, "msg": "Reader agent scraping URLs..."
        }) + "\n")
        sys.stdout.flush()
    elif "writer" in text:
        sys.stdout.write("EVENT:" + json.dumps({
            "type": "step", "active": 3, "done": [1, 2],
            "progress": 60, "msg": "Writer drafting report..."
        }) + "\n")
        sys.stdout.flush()
    elif "critic" in text:
        sys.stdout.write("EVENT:" + json.dumps({
            "type": "step", "active": 4, "done": [1, 2, 3],
            "progress": 82, "msg": "Critic reviewing report..."
        }) + "\n")
        sys.stdout.flush()

builtins.print = _patched_print

try:
    state = run_research_pipeline(topic)
    clean = {k: str(v) for k, v in state.items()}
    sys.stdout.write("EVENT:" + json.dumps({"type": "done", "state": clean}) + "\n")
    sys.stdout.flush()
except Exception as e:
    import traceback
    sys.stdout.write("EVENT:" + json.dumps({
        "type": "error",
        "message": traceback.format_exc()
    }) + "\n")
    sys.stdout.flush()

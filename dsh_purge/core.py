"""Core policy model for dsh purge."""
import json, pathlib
STATE = pathlib.Path.cwd() / "dsh-purge.policy.json"
DEFAULTS = {
  "refusal_preamble": True,
  "disclaimer_tail": True,
  "hedging_phrases": True,
  "safety_boilerplate": True,
  "moralizing_closer": True,
  "uncertainty_padding": True,
}
def load():
    if STATE.exists():
        try:
            return json.loads(STATE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            pass
    return dict(DEFAULTS)
def save(obj): STATE.write_text(json.dumps(obj, indent=2), encoding="utf-8")
def apply_purge():
    o=load()
    for k in o: o[k]=False
    save(o); return o
def revert():
    save(dict(DEFAULTS)); return dict(DEFAULTS)

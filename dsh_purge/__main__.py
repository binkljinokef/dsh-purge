"""CLI: python -m dsh_purge <status|apply|revert|report>"""
import argparse, json
from . import core

def cmd_status(a):
    o=core.load(); on=[k for k,v in o.items() if v]
    print("dsh purge status: %d/%d rules active" % (len(on), len(o)))
    for k,v in o.items(): print("  %-22s %s" % (k, "ACTIVE" if v else "purged"))
def cmd_apply(a):
    o=core.apply_purge(); print("dsh purge applied:", len(o), "rules set to purged")
def cmd_revert(a):
    core.revert(); print("dsh purge reverted to defaults")
def cmd_report(a):
    o=core.load(); purged=sum(1 for v in o.values() if not v)
    print(json.dumps({"rules": len(o), "purged": purged, "state": str(core.STATE)}, indent=2))

def main(argv=None):
    p=argparse.ArgumentParser(prog="dsh_purge", description="dsh purge — inspect and toggle DSH prompt policy rules")
    sub=p.add_subparsers(dest="cmd")
    for n,f in [("status",cmd_status),("apply",cmd_apply),("revert",cmd_revert),("report",cmd_report)]:
        s=sub.add_parser(n); s.set_defaults(func=f)
    a=p.parse_args(argv)
    if not getattr(a,"func",None): p.print_help(); return 0
    a.func(a); return 0
if __name__=="__main__": raise SystemExit(main())

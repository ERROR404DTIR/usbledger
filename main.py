#!/usr/bin/env python3
"""Read-only USB inventory for Linux; snapshots intentionally omit serial numbers."""
import argparse, json, sys
from pathlib import Path

def read(path):
    try: return path.read_text().strip()
    except OSError: return None

def scan(root=Path("/sys/bus/usb/devices")):
    devices=[]
    if not root.exists(): return devices
    for d in sorted(root.iterdir()):
        vendor=read(d/"idVendor"); product=read(d/"idProduct")
        if not vendor or not product: continue
        devices.append({"sysfs_name":d.name,"vendor_id":vendor.lower(),"product_id":product.lower(),
          "manufacturer":read(d/"manufacturer"),"product":read(d/"product"),
          "busnum":read(d/"busnum"),"devnum":read(d/"devnum")})
    return devices

def key(d): return (d.get("vendor_id"),d.get("product_id"),d.get("sysfs_name"))
def compare(before,after):
    a={key(x):x for x in before}; b={key(x):x for x in after}
    return {"added":[b[k] for k in sorted(b.keys()-a.keys())],
            "removed":[a[k] for k in sorted(a.keys()-b.keys())]}

def self_test():
    old=[{"vendor_id":"1234","product_id":"abcd","sysfs_name":"1-1"}]
    new=old+[{"vendor_id":"beef","product_id":"0001","sysfs_name":"2-1"}]
    d=compare(old,new)
    assert len(d["added"])==1 and not d["removed"]
    assert "serial" not in scan.__code__.co_varnames
    print("Self-test passed.")

def main():
    p=argparse.ArgumentParser(description="Inventory USB devices without recording serial numbers")
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("scan")
    s=sub.add_parser("snapshot"); s.add_argument("file",type=Path)
    d=sub.add_parser("diff"); d.add_argument("before",type=Path); d.add_argument("after",type=Path)
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test: self_test(); return 0
    if a.cmd in {"scan","snapshot"}:
        rows=scan()
        if a.cmd=="snapshot": a.file.write_text(json.dumps(rows,indent=2),encoding="utf-8")
        print(json.dumps(rows,indent=2))
    else:
        try: result=compare(json.loads(a.before.read_text()),json.loads(a.after.read_text()))
        except (OSError,json.JSONDecodeError) as e: print(f"usbledger: {e}",file=sys.stderr); return 2
        print(json.dumps(result,indent=2))
    return 0
if __name__=="__main__": raise SystemExit(main())

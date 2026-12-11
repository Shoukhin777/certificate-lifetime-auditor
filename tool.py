# Created and owned by Shoukhin.
"""Evaluate normalized certificate lifetimes against an explicit UTC clock."""
import argparse
import datetime as dt
import json
import sys

def stamp(v):
    if not isinstance(v,str) or "T" not in v:
        raise ValueError("timestamp with explicit timezone required")
    try:
        t=dt.datetime.fromisoformat(v[:-1]+"+00:00" if v.endswith("Z") else v)
        if t.utcoffset() is None:raise ValueError("timezone required")
        return t.astimezone(dt.timezone.utc)
    except (ValueError,OverflowError):raise ValueError("invalid timestamp") from None

def audit(as_of,warning_days,certificates):
    now=stamp(as_of)
    if type(warning_days) is not int or not 0<=warning_days<=36500:
        raise ValueError("invalid warning window")
    if not isinstance(certificates,list):raise ValueError("certificate array required")
    counts=dict.fromkeys(("valid","expiring","expired","not_yet_valid"),0)
    rows=[];seen=set()
    for c in certificates:
        if not isinstance(c,dict):raise ValueError("invalid certificate entry")
        name=c.get("id")
        if not isinstance(name,str) or not name.strip() or name in seen:raise ValueError("invalid or duplicate ID")
        seen.add(name)
        a,b=stamp(c.get("not_before")),stamp(c.get("not_after"))
        if b<=a:raise ValueError("invalid validity window")
        seconds=(b-now).total_seconds()
        if now<a:state="not_yet_valid"
        elif now>b:state="expired"
        elif seconds<=warning_days*86400:state="expiring"
        else:state="valid"
        counts[state]+=1
        rows.append({"id":name,"state":state,"seconds_until_expiry":seconds,"expires_utc":b.isoformat()})
    return {"as_of_utc":now.isoformat(),"warning_days":warning_days,"counts":counts,
            "healthy":all(x["state"]=="valid" for x in rows),"certificates":sorted(rows,key=lambda x:(x["seconds_until_expiry"],x["id"]))}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:x=json.load(f)
        if not isinstance(x,dict):raise ValueError("object required")
        result=audit(x.get("as_of"),x.get("warning_days",30),x.get("certificates"))
        print(json.dumps(result,indent=2))
    except (OSError,ValueError):p.error("invalid certificate inventory")
    return 0 if result["healthy"] else 1
if __name__=="__main__":sys.exit(main())

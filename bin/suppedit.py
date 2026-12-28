import re
import time
from urllib.parse import quote


def _path(row):
    return "/servicesNS/nobody/" + quote(row.get("app") or "SA-ThreatIntelligence") + "/saved/eventtypes/" + quote("notable_suppression-" + row["suppression"], safe="")


def renew(service, row):
    s, until = row.get("search", ""), row.get("new_expiry", "")
    if not row.get("suppression") or not re.match(r"^\d{4}-\d{2}-\d{2}$", until or ""):
        return []
    epoch = int(time.mktime(time.strptime(until, "%Y-%m-%d"))) + 86399
    base = re.sub(r"\s*_time\s*<\s*\d+", "", s).strip()
    new = (base + " _time<" + str(epoch)).strip()
    if new == s.strip():
        return []
    return [("POST", _path(row), {"search": new}, "expiry -> " + until)]


def disable(service, row):
    if not row.get("suppression") or str(row.get("enabled")) == "no":
        return []
    return [("POST", _path(row), {"disabled": "1"}, "disable")]


def enable(service, row):
    if not row.get("suppression") or str(row.get("enabled")) == "yes":
        return []
    return [("POST", _path(row), {"disabled": "0"}, "enable")]


OPS = {"renew": renew, "disable": disable, "enable": enable}


if __name__ == "__main__":
    from restops import make_command, dispatch
    import sys
    dispatch(make_command(OPS), sys.argv, sys.stdin, sys.stdout, __name__)

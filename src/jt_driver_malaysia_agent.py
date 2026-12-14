# -*- coding: utf-8 -*-
'''JT-Driver-Malaysia 采集代理日志解析。'''
import re
import sys
from collections import Counter, defaultdict

AGENT_TAG = "jt-driver-malaysia-agent"
PROJECT_ID = "JT-Driver-Malaysia"
BRAND = "极兔速递"

LINE = re.compile(
    r"^(?P<ts>[\d\-T:+.]+)\s+(?P<lvl>\w+)\s+\[(?P<module>[^\]]+)\]\s+"
    r"brand=(?P<brand>\S+)\s+route=(?P<route>\S+)\s+driver_id=(?P<driver>\S+)\s+"
    r"waybill=(?P<waybill>\S+)\s+resp=(?P<resp>\d+)\s+cost=(?P<cost>\d+)ms"
)


def parse(path):
    rows = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            m = LINE.match(line.strip())
            if m:
                rows.append(m.groupdict())
    return rows


def summarize(rows):
    by_route = defaultdict(list)
    codes = Counter()
    for r in rows:
        by_route[r["route"]].append(int(r["cost"]))
        codes[r["resp"]] += 1
    out = {}
    for route, costs in by_route.items():
        costs.sort()
        out[route] = {
            "n": len(costs),
            "p50": costs[len(costs) // 2],
            "p95": costs[int(len(costs) * 0.95) - 1] if len(costs) > 1 else costs[0],
        }
    return {"agent": AGENT_TAG, "project": PROJECT_ID, "brand": BRAND,
            "routes": out, "codes": dict(codes)}


def main(argv):
    path = argv[argv.index("--file") + 1] if "--file" in argv else "logs/driver-agent-2026-12-12.log"
    rows = parse(path)
    print("%s project=%s brand=%s lines=%d" % (AGENT_TAG, PROJECT_ID, BRAND, len(rows)))
    if "--stat" in argv:
        s = summarize(rows)
        for route, v in sorted(s["routes"].items()):
            print("  %-24s n=%-5d p50=%-5d p95=%d" % (route, v["n"], v["p50"], v["p95"]))
        print("  codes:", s["codes"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

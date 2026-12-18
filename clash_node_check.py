#!/usr/bin/env python3
"""clash-node-check — latency-test every node in a Clash config.

Reads a Clash/Mihomo YAML config (the `proxies:` list), TCP-connects
to each node, and prints a sorted latency table. No PyYAML needed —
a small purpose-built parser handles the common config shapes
(block style and inline `{...}` style).

    python3 clash_node_check.py config.yaml
    python3 clash_node_check.py config.yaml --timeout 3 --json
    python3 clash_node_check.py --demo   # fake data, no network
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import socket
import sys
import time
from pathlib import Path


def parse_proxies(text: str) -> list[dict]:
    """Extract name/server/port/type from a Clash proxies: section."""
    nodes: list[dict] = []
    in_proxies = False
    current: dict | None = None

    def flush() -> None:
        nonlocal current
        if current and current.get("server") and current.get("port"):
            nodes.append(current)
        current = None

    for raw in text.splitlines():
        line = raw.rstrip()
        if re.match(r"^proxies\s*:", line):
            in_proxies = True
            continue
        if in_proxies and re.match(r"^[A-Za-z][\w-]*\s*:", line):
            flush()
            break
        if not in_proxies:
            continue

        stripped = line.strip()
        if stripped.startswith("- "):
            flush()
            current = {}
            stripped = stripped[2:].strip()
            if stripped.startswith("{"):  # inline style
                for pair in stripped.strip("{}").split(","):
                    if ":" in pair:
                        k, v = pair.split(":", 1)
                        current[k.strip()] = v.strip().strip("'\"")
                flush()
                continue
        if current is not None and ":" in stripped:
            k, v = stripped.split(":", 1)
            current[k.strip()] = v.strip().strip("'\"")
    flush()

    for node in nodes:
        try:
            node["port"] = int(node["port"])
        except (ValueError, TypeError):
            node["port"] = 0
        node.setdefault("name", node.get("server", "?"))
        node.setdefault("type", "?")
    return [n for n in nodes if n["port"]]


def tcp_latency(node: dict, timeout: float) -> dict:
    start = time.monotonic()
    try:
        with socket.create_connection((node["server"], node["port"]),
                                      timeout=timeout):
            ms = (time.monotonic() - start) * 1000
            return {**node, "ok": True, "ms": round(ms)}
    except OSError as exc:
        return {**node, "ok": False, "ms": None,
                "error": exc.strerror or str(exc)}


DEMO_RESULTS = [
    {"name": "LA-Reality", "type": "vless", "server": "example.com",
     "port": 443, "ok": True, "ms": 128},
    {"name": "Tokyo-SS", "type": "ss", "server": "jp.example.com",
     "port": 8388, "ok": True, "ms": 96},
    {"name": "Old-Node", "type": "trojan", "server": "dead.example.com",
     "port": 443, "ok": False, "ms": None, "error": "timed out"},
]


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0],
        epilog="Example: python3 clash_node_check.py config.yaml --timeout 3 --json")
    parser.add_argument("config", nargs="?", help="Clash/Mihomo YAML config path")
    parser.add_argument("--timeout", type=float, default=5,
                        help="per-node TCP timeout in seconds (default: 5)")
    parser.add_argument("--workers", type=int, default=20,
                        help="parallel checks (default: 20)")
    parser.add_argument("--json", action="store_true", help="output JSON")
    parser.add_argument("--demo", action="store_true",
                        help="print fake results, no config or network needed")
    args = parser.parse_args()

    if args.demo:
        results = [dict(r) for r in DEMO_RESULTS]
        if not args.json:
            print("DEMO MODE - fake data, no network")
    else:
        if not args.config:
            parser.error("config is required unless --demo is used")
        text = Path(args.config).read_text(encoding="utf-8", errors="replace")
        nodes = parse_proxies(text)
        if not nodes:
            print("No proxies found — is this a Clash config with a proxies: list?",
                  file=sys.stderr)
            return 2
        with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
            results = list(pool.map(lambda n: tcp_latency(n, args.timeout), nodes))
    results.sort(key=lambda r: (not r["ok"], r["ms"] or 10**9))

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        width = max(len(r["name"]) for r in results)
        for r in results:
            status = f"{r['ms']}ms" if r["ok"] else f"FAIL ({r['error']})"
            print(f"{r['name']:<{width}}  {r['type']:<10} "
                  f"{r['server']}:{r['port']}  {status}")
        alive = sum(r["ok"] for r in results)
        print(f"\n{alive}/{len(results)} nodes reachable")
    return 0 if any(r["ok"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())

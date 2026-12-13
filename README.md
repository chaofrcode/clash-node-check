# clash-node-check ⚡

Latency-test every node in a Clash / Mihomo config in one command.
Sorted table, dead nodes flagged, zero dependencies (no PyYAML —
a small built-in parser handles block and inline proxy styles).

```bash
python3 clash_node_check.py config.yaml
python3 clash_node_check.py config.yaml --timeout 3 --json
```

```
LA-Reality   vless      example.com:443    128ms
Tokyo-SS     ss         jp.example.com:8388  96ms
Old-Node     trojan     dead.example.com:443  FAIL (timed out)

2/3 nodes reachable
```

Exit code `0` if at least one node answers, `1` if all fail,
`2` if no proxies were found — cron-friendly for node monitoring.

Note: this measures raw TCP connect time to the node, not proxied
throughput. That's the right signal for "is this node alive and how
far away is it", without needing a running Clash core.

Python 3.9+ standard library only.

## License

MIT

# clash-node-check ⚡

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue) ![License: MIT](https://img.shields.io/badge/license-MIT-green) [![CI](https://github.com/chaofrcode/clash-node-check/actions/workflows/ci.yml/badge.svg)](https://github.com/chaofrcode/clash-node-check/actions/workflows/ci.yml)

> 一条命令测完 Clash 配置里所有节点的延迟，哪些还活着、哪些死了，一眼看清。
>
> Latency-test every node in your Clash / Mihomo config in one command; dead nodes are flagged.

**快速开始 / Quick start**（Python 3.9+，零依赖 / zero dependencies）：

```bash
git clone https://github.com/chaofrcode/clash-node-check.git && cd clash-node-check && python3 clash_node_check.py config.yaml
```

---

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

## Examples

Runnable examples with real output live in [`examples/`](examples/).

## License

MIT

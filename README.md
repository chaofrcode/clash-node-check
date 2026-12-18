# clash-node-check ⚡

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue) ![License: MIT](https://img.shields.io/badge/license-MIT-green) [![CI](https://github.com/chaofrcode/clash-node-check/actions/workflows/ci.yml/badge.svg)](https://github.com/chaofrcode/clash-node-check/actions/workflows/ci.yml)

> 一条命令测完 Clash 配置里所有节点的延迟，哪些还活着、哪些死了，一眼看清。
>
> Latency-test every node in your Clash / Mihomo config in one command; dead nodes are flagged.

**快速开始 / Quick start**（Python 3.9+，零依赖 / zero dependencies）：

```bash
git clone https://github.com/chaofrcode/clash-node-check.git && cd clash-node-check && python3 clash_node_check.py --demo  # fake data first, no config needed
python3 clash_node_check.py config.yaml  # then your real config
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

## 与替代方案对比 / How it compares

| | clash-node-check | Clash 面板测速 | ping |
|---|---|---|---|
| 前提 | 不用开 Clash 核心 | 核心运行中 | 无 |
| 对象 | 配置里全部节点批量 | 手动点 | 单个主机 |
| 输出 | 排序表+JSON+退出码 | 界面数字 | 原始延迟 |
| 测什么 | TCP 连接耗时（节点活没活） | 经代理延迟 | ICMP |

要真实经代理速度用面板；要批量筛死节点、接 cron 监控，用这个。

## 相关工具 / Related
[estate-doctor](https://github.com/chaofrcode/estate-doctor) · [ip-purity](https://github.com/chaofrcode/ip-purity) · [vless-link](https://github.com/chaofrcode/vless-link) · YouTube [Pipa工具实测](https://www.youtube.com/@PipaTools)

## License

MIT

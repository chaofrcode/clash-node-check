# Examples / 示例

`demo.yaml` has one reachable node and one dead one, so you can see
both outcomes:

```bash
python3 clash_node_check.py examples/demo.yaml --timeout 3
```

Real output (2026-12-15, timings will differ):

```
Example-HTTPS  vless      example.com:443  8ms
Dead-Node      trojan     127.0.0.1:9      FAIL (Connection refused)

1/2 nodes reachable
```

Exit code is 0 because at least one node answered. Point it at your
real config the same way:

```bash
python3 clash_node_check.py config.yaml
python3 clash_node_check.py config.yaml --timeout 3 --json
```

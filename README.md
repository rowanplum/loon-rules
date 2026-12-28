# loon-rules

个人 Loon 分流规则集。每个 `.lsr` 文件是一个分类，在 Loon 里订阅时自己选策略。

格式：一行一条，`类型,值`，文件里不写策略。

```text
DOMAIN-SUFFIX,example.com
DOMAIN,www.example.com
DOMAIN-KEYWORD,example
IP-CIDR,1.2.3.0/24,no-resolve
GEOIP,CN
```

## 规则文件

- `X.lsr` — X / Twitter（含 Grok）

# loon-rules

个人 Loon 分流规则集。每个 `.lsr` 文件是一个分类，策略在 Loon 里订阅时统一指定，文件里不写策略。

## 格式

一行一条规则，`类型,值`。`#` 开头的是注释。

```text
# 域名及全部子域名（最常用）
DOMAIN-SUFFIX,example.com

# 只匹配这一个域名
DOMAIN,www.example.com

# 域名包含关键词
DOMAIN-KEYWORD,example

# IP 段（no-resolve 表示不为它在本地查 DNS）
IP-CIDR,1.2.3.0/24,no-resolve
IP-CIDR6,2001:db8::/32,no-resolve

# 国家 / ASN
GEOIP,CN
IP-ASN,4134

# 按 App 标识 / URL 正则
USER-AGENT,SomeApp*
URL-REGEX,^https://example\.com/ads/
```

## 规则文件

- `X.lsr` — X / Twitter，订阅时选代理策略

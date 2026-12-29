# loon-rules

个人 Loon 分流规则集。

## 格式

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

| 规则文件 | 说明 | 导入 |
| :--- | :--- | :--- |
| [`Meta.lsr`](./Meta.lsr) | Meta 全家桶（Facebook / Instagram / WhatsApp / Threads / Muse 等） | [导入 Loon](https://www.nsloon.com/openloon/import?rules=https%3A%2F%2Fraw.githubusercontent.com%2Frowanplum%2Floon-rules%2Fmain%2FMeta.lsr) |
| [`X.lsr`](./X.lsr) | X / Grok（含 Grok Build） | [导入 Loon](https://www.nsloon.com/openloon/import?rules=https%3A%2F%2Fraw.githubusercontent.com%2Frowanplum%2Floon-rules%2Fmain%2FX.lsr) |

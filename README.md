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

<!-- BEGIN GENERATED: 规则文件表（勿手动编辑） -->

| 文件 | 名称 | 说明 | 订阅策略 | 规则数 | 订阅链接 |
|---|---|---|---|---|---|
| `X.lsr` | X / Twitter | X 主站、图片视频、短链接与 Grok | 全球手动策略（代理） | 6 | [raw](https://raw.githubusercontent.com/rowanplum/loon-rules/main/X.lsr) |

<!-- END GENERATED -->

## 怎么加新分类

1. 复制 `template.lsr.example`，改名为 `服务名.lsr`
2. 改文件头部的名称、说明、策略三行注释，再往下写规则
3. 提交推送即可，README 的规则表会由 GitHub Actions 自动更新，不用手动改

改已有分类也一样：只改对应的 `.lsr` 文件，说明和规则数会自动同步到上面的表格。

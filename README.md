# loon-rules

Personal Loon rule sets. Each `.lsr` file is one category; the policy is chosen in Loon when subscribing.

## Format

One rule per line, no policy in the file. Lines starting with `#` are comments.

```text
# Domain and all subdomains (most common)
DOMAIN-SUFFIX,example.com

# Exact domain only
DOMAIN,www.example.com

# Domain contains keyword
DOMAIN-KEYWORD,example

# IP range (add no-resolve to avoid local DNS lookup)
IP-CIDR,1.2.3.0/24,no-resolve
IP-CIDR6,2001:db8::/32,no-resolve

# Country / ASN
GEOIP,CN
IP-ASN,4134

# User-Agent / URL regex
USER-AGENT,SomeApp*
URL-REGEX,^https://example\.com/ads/
```

## Files

- `X.lsr` — X / Twitter, subscribe with proxy policy

#!/bin/sh
p="$1"; f="pages/$(echo "$p" | sed 's#^/en/enterprise-cloud@latest/##; s#/#__#g').md"
[ -s "$f" ] && exit 0
code=$(curl -sS -A "docs-reader" --max-time 40 -o "$f" -w "%{http_code}" "https://docs.github.com/api/article/body?pathname=$p")
[ "$code" = "200" ] || { echo "$code $p" >> fail.log; rm -f "$f"; }

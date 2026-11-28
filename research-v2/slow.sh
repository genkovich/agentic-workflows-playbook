#!/bin/sh
cd "$(dirname "$0")/raw"
: > slow.log
while read p; do
  f="pages/$(echo "$p" | sed 's#^/en/enterprise-cloud@latest/##; s#/#__#g').md"
  [ -s "$f" ] && continue
  n=0
  while :; do
    code=$(curl -s -A "docs-reader" --max-time 40 -o "$f" -w "%{http_code}" "https://docs.github.com/api/article/body?pathname=$p")
    [ "$code" = "200" ] && break
    rm -f "$f"; n=$((n+1))
    [ "$code" = "404" ] && { echo "404 $p" >> slow.log; break; }
    [ $n -ge 8 ] && { echo "GIVEUP $code $p" >> slow.log; break; }
    sleep $((20*n))
  done
  sleep 1.2
done < order.txt
echo DONE >> slow.log

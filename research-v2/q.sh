#!/bin/sh
# usage: q.sh "string" [width] [maxlines]  -- search docs source
cd "$(dirname "$0")/repo/docs"
grep -rnF -- "$1" content data | cut -c1-${2:-420} | head -${3:-8}
echo ---

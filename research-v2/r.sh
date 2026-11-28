#!/bin/sh
# usage: r.sh content/relative/path.md [grep-regex]
cd "$(dirname "$0")"
out=$(python3 render.py "repo/docs/content/$1" | grep -vE '^\s*$|^  - /|^redirect_from|^!\[|^\s+!\[|^contentType|^category|^versions|^  (feature|fpt|ghec|ghes)|^allowTitle|^shortTitle|^topics|^layout|^type:' | cut -c1-${W:-600})
if [ -n "$2" ]; then echo "$out" | grep -iE -- "$2"; else echo "$out"; fi

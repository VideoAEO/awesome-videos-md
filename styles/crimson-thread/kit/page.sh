for m in "$@"; do echo "<!doctype html><meta charset=utf-8><body><script src=ct.js></script><script src=bear.js></script><script src=cast.js></script><script src=$m.js></script>" > $m.html; done

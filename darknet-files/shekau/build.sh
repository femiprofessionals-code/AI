python3 - <<'P'
import json,glob
D={f[3:-7]:json.load(open(f)) for f in sorted(glob.glob('vo/*.w.json'))}
open('build/data.js','w').write('window.DATA='+json.dumps(D,ensure_ascii=False))
P
npx esbuild src/main.js --bundle --minify --outfile=build/main.js --log-level=error && npx esbuild src/style.css --bundle --outfile=build/style.css --loader:.woff2=dataurl --log-level=error
echo '<!doctype html><meta charset=utf8><link rel=stylesheet href=style.css><body><div id=st></div><script src=data.js></script><script src=main.js></script>' > build/index.html

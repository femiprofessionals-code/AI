# t/build.sh ep : bundle one episode (run from osama-series)
e=$1;python3 -I t/fake.py $e
npx esbuild src/main.js --bundle --minify --alias:@ep=$PWD/$e --outfile=$e/build/main.js --log-level=error && npx esbuild src/style.css --bundle --outfile=$e/build/style.css --loader:.woff2=dataurl --log-level=error
echo '<!doctype html><meta charset=utf8><link rel=stylesheet href=style.css><body><div id=st></div><script src=data.js></script><script src=main.js></script>' > $e/build/index.html

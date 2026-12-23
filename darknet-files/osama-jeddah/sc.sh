npx esbuild src/test.js --bundle --outfile=build/test.js --log-level=error || exit 1
rm -rf build/sc; for k in 0 1 2 3;do node scenes.mjs $k 4 "$@" & done;wait
montage -version >/dev/null 2>&1; ffmpeg -v error -y -pattern_type glob -i 'build/sc/*.jpg' -vf "scale=480:-1,tile=4x9:padding=4" -frames:v 1 build/sc.jpg

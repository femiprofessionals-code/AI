# render.sh EP : draw every frame of one episode (4 processes, resumes where it stopped)
cd $1; L=$(node -p "Object.keys(require('./script.json').chapters?require('./script.json').chapters:require('./script.json')).join(' ')")
R=$(echo $L|tr ' ' '\n'|grep reel|tr '\n' ' '); C=$(echo $L|tr ' ' '\n'|grep ch|tr '\n' ' ')
for k in 0 1 2 3;do node ../t/shot.mjs r $k 4 $R $C > build/r$k.log 2>&1 & done;wait;echo $1 drawn

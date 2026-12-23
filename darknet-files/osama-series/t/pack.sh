# pack.sh EP Folder-Name : stage deliverables under one named folder and zip it (no recompression)
cd $(dirname $0)/..; D=zip/$2; mkdir -p $D; for f in $1/deliver/*;do case $f in *.png) ;; *) ln -f $f $D/;; esac;done
(cd zip; python3 -c "import zipfile,sys,os;z=zipfile.ZipFile('$2.zip','w',zipfile.ZIP_STORED);[z.write(f'$2/'+f) for f in sorted(os.listdir('$2'))];z.close();print(zipfile.ZipFile('$2.zip').testzip())"); ls -la zip/$2.zip

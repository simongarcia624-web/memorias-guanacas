#!/bin/bash
# sube.sh "<mensaje>" archivo...  -> medios/14.../archivo
export GIT_AUTHOR_NAME=claude GIT_AUTHOR_EMAIL=noreply@anthropic.com GIT_COMMITTER_NAME=claude GIT_COMMITTER_EMAIL=noreply@anthropic.com
M="$1"; shift; D=14-nombres-de-los-pueblos/${DEST:-archivo}
for i in 1 2 3 4 5 6; do
 cd /home/claude; rm -rf m3; timeout 90 git clone -q --depth 1 --filter=blob:none --no-checkout --branch medios https://github.com/simongarcia624-web/memorias-guanacas m3 || continue
 cd m3; git read-tree HEAD
 for f in "$@"; do h=$(git hash-object -w "$f"); git update-index --add --cacheinfo 100644,$h,"$D/$(basename "$f")"; done
 t=$(git write-tree --missing-ok) && c=$(git commit-tree $t -p HEAD -m "$M") && timeout 200 git push -q origin $c:refs/heads/medios && { echo "subido $#"; git diff-tree -r --name-status HEAD $c | cut -c1 | sort | uniq -c; exit 0; }
 sleep 4
done; echo FALLO; exit 1

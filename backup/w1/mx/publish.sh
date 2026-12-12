#!/bin/bash
# 사용: bash publish.sh "커밋 메시지"  → 루트 데이터 생성, 소스 커밋, 데이터 전용 커밋+ours 병합, 스킨 스크립트 생성, 푸시. 마지막 줄에 커밋 해시 출력
set -e
cd /home/user/amgissam-data/backup/w1/mx && python3 mk_skin.py data
cd /home/user/amgissam-data
FILES="sdx_mx.js $(ls tqd_M[A-F][12].js)"
git add backup/w1/mx $FILES
git commit -qm "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo728uUGUinyJ5uJ34jv"
T=$(mktemp -d); export GIT_INDEX_FILE=$T/idx; git read-tree --empty
for f in $FILES; do git update-index --add --cacheinfo 100644,$(git hash-object -w $f),$f; done
TR=$(git write-tree); unset GIT_INDEX_FILE
OC=$(git commit-tree $TR -m "데이터 전용: $FILES")
git merge -q -s ours --allow-unrelated-histories -m "데이터 전용 커밋 연결(jsDelivr 50MB 회피)" $OC
cd backup/w1/mx && python3 mk_skin.py skin $OC && cd /home/user/amgissam-data
git add -A backup/w1/tskin backup/w1/mx
git commit -qm "MX 스킨 스크립트 갱신 ($OC)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo728uUGUinyJ5uJ34jv"
git push -q origin HEAD:claude/project-thread-54moyc 2>&1 | grep -iv "moved\|location\|amgissam-data.git" || true
echo DATA $OC; echo HEAD $(git rev-parse HEAD)

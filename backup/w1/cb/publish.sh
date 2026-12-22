#!/bin/bash
# 사용: bash publish.sh "메시지" → 빌드된 CB 데이터를 루트로, 소스 커밋, 데이터 전용 커밋 + ours 병합(jsDelivr 50MB 회피), 스킨 스크립트, 푸시
set -e
cd /home/user/amgissam-data/backup/w1/cb && for k in CB1 CB2; do python3 build.py $k >/tmp/cb_$k.log || { cat /tmp/cb_$k.log; exit 1; }; done && python3 mk_skin_cb.py data
cd /home/user/amgissam-data
FILES="sdx_cb.js $(ls tqd_CB[12].js)"
git add backup/w1/cb $FILES
git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo6zmAFEPFBcDq7ZRXPL"
T=$(mktemp -d); export GIT_INDEX_FILE=$T/idx; git read-tree --empty
for f in $FILES; do git update-index --add --cacheinfo 100644,$(git hash-object -w $f),$f; done
TR=$(git write-tree); unset GIT_INDEX_FILE
OC=$(git commit-tree $TR -m "데이터 전용: $FILES")
git merge -q -s ours --allow-unrelated-histories -m "데이터 전용 커밋 연결(jsDelivr 50MB 회피)" $OC
cd backup/w1/cb && python3 mk_skin_cb.py skin $OC && cd /home/user/amgissam-data
git add -A backup/w1/tskin/cb_block.js backup/w1/tskin/apply_cb.js backup/w1/cb
git commit -qm "CB 스킨 스크립트 갱신 ($OC)

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo6zmAFEPFBcDq7ZRXPL"
git push -q -u origin HEAD:claude/project-thread-4rkd5r 2>&1 | grep -iv "moved\|location\|amgissam-data.git" || true
echo DATA $OC; echo HEAD $(git rev-parse HEAD)

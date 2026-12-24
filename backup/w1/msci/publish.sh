#!/bin/bash
# 사용: bash publish.sh "메시지" → 빌드된 중등 과학 데이터를 루트로, 소스 커밋, 데이터 전용 커밋 + ours 병합(jsDelivr 50MB 회피), 스킨 스크립트, 푸시
set -e
cd /home/user/amgissam-data/backup/w1/msci && python3 mk_skin_ms.py data
cd /home/user/amgissam-data
FILES="sdx_msci.js $(ls tqd_S[A-F][12].js)"
git add backup/w1/msci $FILES
git commit -qm "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo71SPAzoBQTpbgdxZdq"
T=$(mktemp -d); export GIT_INDEX_FILE=$T/idx; git read-tree --empty
for f in $FILES; do git update-index --add --cacheinfo 100644,$(git hash-object -w $f),$f; done
TR=$(git write-tree); unset GIT_INDEX_FILE
OC=$(git commit-tree $TR -m "데이터 전용: $FILES")
git merge -q -s ours --allow-unrelated-histories -m "데이터 전용 커밋 연결(jsDelivr 50MB 회피)" $OC
cd backup/w1/msci && python3 mk_skin_ms.py skin $OC && cd /home/user/amgissam-data
git add -A backup/w1/tskin/msci_block.js backup/w1/tskin/apply_msci.js backup/w1/msci
git commit -qm "중등 과학 스킨 스크립트 갱신 ($OC)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo71SPAzoBQTpbgdxZdq"
for i in 1 2 3 4; do git push -q -u origin HEAD:claude/project-thread-yysp61 2>&1 | grep -iv "moved\|location\|amgissam-data.git" && break || sleep $((i*2)); done
echo DATA $OC; echo HEAD $(git rev-parse HEAD)

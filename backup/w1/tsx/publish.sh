#!/bin/bash
# 사용: bash publish.sh "커밋 메시지" → 루트 데이터 생성, 소스 커밋, 데이터 전용 커밋+ours 병합, 스킨 스크립트 생성, 푸시
set -e
cd /home/user/amgissam-data/backup/w1/tsx && python3 mk_skin.py data
cd /home/user/amgissam-data
FILES="sdx_ts1.js tqd_Z1.js tqd_Z2.js"
git add backup/w1/tsx/*.py backup/w1/tsx/*.md backup/w1/tsx/*.sh backup/w1/tsx/data $FILES
git commit -qm "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo6zFBxAHuTzmmhgmNWg"
T=$(mktemp -d); export GIT_INDEX_FILE=$T/idx; git read-tree --empty
for f in $FILES; do git update-index --add --cacheinfo 100644,$(git hash-object -w $f),$f; done
TR=$(git write-tree); unset GIT_INDEX_FILE
OC=$(git commit-tree $TR -m "데이터 전용: $FILES")
git merge -q -s ours --allow-unrelated-histories -m "데이터 전용 커밋 연결(jsDelivr 50MB 회피)" $OC
cd backup/w1/tsx && python3 mk_skin.py skin $OC && cd /home/user/amgissam-data
git add backup/w1/tskin/ts1_block.js backup/w1/tskin/apply_ts1.js
git commit -qm "통합사회1 스킨 스크립트 갱신 ($OC)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo6zFBxAHuTzmmhgmNWg"
for i in 1 2 3 4; do git push -q -u origin HEAD:claude/project-thread-4kw3l9 2>&1 | grep -iv "moved\|location\|amgissam-data.git" && break || sleep $((i*2)); done
echo DATA $OC; echo HEAD $(git rev-parse HEAD)

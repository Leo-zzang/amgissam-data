#!/bin/bash
# 사용: bash publish.sh "커밋 메시지"
# 루트 데이터 생성 → 소스 커밋 → 데이터 전용 커밋 + ours 병합(jsDelivr 50MB 회피) → 스킨 스크립트(tskin/apply_isc.js) 생성 → 푸시
set -e
MSG=$1; BR=$(git -C "$(dirname "$0")" branch --show-current)
TAIL="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo72iS6cwLA8VaSRemhk"
cd "$(dirname "$0")"; python3 mk_skin.py data
cd ../../..
FILES="sdx_isc.js tqd_N1.js tqd_N2.js"
git add -A backup/w1/isc $FILES
git commit -qm "$MSG

$TAIL"
T=$(mktemp -d); export GIT_INDEX_FILE=$T/idx; git read-tree --empty
for f in $FILES; do git update-index --add --cacheinfo 100644,$(git hash-object -w $f),$f; done
TR=$(git write-tree); unset GIT_INDEX_FILE
OC=$(git commit-tree $TR -m "데이터 전용: $FILES

$TAIL")
git merge -q -s ours --allow-unrelated-histories -m "데이터 전용 커밋 연결(jsDelivr 50MB 회피)

$TAIL" $OC
(cd backup/w1/isc && python3 mk_skin.py skin $OC)
git add -A backup/w1/tskin
git commit -qm "통합과학1 스킨 스크립트 갱신 ($OC)

$TAIL"
for i in 1 2 3 4; do git push -q -u origin HEAD:$BR && break || sleep $((i*2)); done
echo DATA $OC; echo HEAD $(git rev-parse HEAD)

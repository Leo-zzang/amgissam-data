#!/bin/bash
# 사용: bash backup/w1/publish.sh 폴더 "루트 데이터 파일들" "커밋 메시지" [스킨 만드는 스크립트=mk_skin.py]
# 예:   bash backup/w1/publish.sh hs1q "sdx_hs1.js tqd_A1.js tqd_B1.js" "한국사1 보강"
# 루트 데이터 생성 → 소스 커밋 → 데이터 전용 커밋 + ours 병합(jsDelivr 50MB 회피) → 스킨 스크립트(tskin/apply_*.js) 생성 → 푸시
set -e
DIR=$1; FILES=$2; MSG=$3; MK=${4:-mk_skin.py}
W1=$(cd "$(dirname "$0")" && pwd); BR=$(git -C "$W1" branch --show-current)
TAIL="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo72iS6cwLA8VaSRemhk"
(cd "$W1/$DIR" && python3 $MK data)
cd "$W1/../.."
git add -A "backup/w1/$DIR" backup/w1/publish.sh $FILES
git commit -qm "$MSG

$TAIL"
T=$(mktemp -d); export GIT_INDEX_FILE=$T/idx; git read-tree --empty
for f in $FILES; do git update-index --add --cacheinfo 100644,$(git hash-object -w $f),$f; done
TR=$(git write-tree); unset GIT_INDEX_FILE
OC=$(git commit-tree $TR -m "데이터 전용: $FILES

$TAIL")
git merge -q -s ours --allow-unrelated-histories -m "데이터 전용 커밋 연결(jsDelivr 50MB 회피)

$TAIL" $OC
(cd "$W1/$DIR" && python3 $MK skin $OC)
git add -A backup/w1/tskin
git commit -qm "스킨 스크립트 갱신: $DIR ($OC)

$TAIL"
for i in 1 2 3 4; do git push -q -u origin HEAD:$BR && break || sleep $((i*2)); done
echo DATA $OC; echo HEAD $(git rev-parse HEAD)

#!/bin/bash
# 사용: bash publish.sh "메시지" → 빌드된 고2 국어 데이터를 루트로, 소스 커밋, 데이터 전용 커밋 + ours 병합(jsDelivr 50MB 회피), 스킨 스크립트, 푸시
set -e
cd /home/user/amgissam-data/backup/w1/kor2 && python3 mk_skin_kor.py data
cd /home/user/amgissam-data
FILES="sdx_kor.js $(ls tqd_K[EF][12].js) fonts/oldhangul.woff2"
git add backup/w1/kor2 $FILES
git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo6yfgZcmNnMHyZzwQ8W"
T=$(mktemp -d); export GIT_INDEX_FILE=$T/idx; git read-tree --empty
for f in $FILES; do git update-index --add --cacheinfo 100644,$(git hash-object -w $f),$f; done
TR=$(git write-tree); unset GIT_INDEX_FILE
OC=$(git commit-tree $TR -m "데이터 전용: $FILES")
git merge -q -s ours --allow-unrelated-histories -m "데이터 전용 커밋 연결(jsDelivr 50MB 회피)" $OC
cd backup/w1/kor2 && python3 mk_skin_kor.py skin $OC && cd /home/user/amgissam-data
git add -A backup/w1/tskin/kor_block.js backup/w1/tskin/apply_kor.js backup/w1/kor2
git commit -qm "고2 국어 스킨 스크립트 갱신 ($OC)

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo6yfgZcmNnMHyZzwQ8W"
for i in 1 2 3 4; do git push -q -u origin HEAD:refs/heads/claude/project-thread-hsn5by 2>&1 | grep -iv "moved\|location\|amgissam-data.git" && break || sleep $((i*2)); done
echo DATA $OC; echo HEAD $(git rev-parse HEAD)

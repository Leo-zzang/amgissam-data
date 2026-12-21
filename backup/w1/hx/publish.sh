#!/bin/bash
# 사용: bash publish.sh "메시지" → 빌드된 CA·PS·CM·CN 데이터를 루트로, 소스 커밋, 데이터 전용 커밋 + ours 병합(jsDelivr 50MB 회피), 스킨 스크립트, 푸시
set -e
# 미적분Ⅰ·확통 스레드(se7h58)와 hx를 같이 씀 → 올리기 전에 그쪽 브랜치를 먼저 병합
cd /home/user/amgissam-data && git fetch -q origin claude/project-thread-se7h58 && git merge --no-edit -q FETCH_HEAD
cd /home/user/amgissam-data/backup/w1/hx && for k in CA1 CA2 PS1 PS2 CM1 CM2 CN1 CN2; do python3 build.py $k >/dev/null; done && python3 mk_skin_hx.py data
cd /home/user/amgissam-data
FILES="sdx_hx.js $(ls tqd_CA[12].js tqd_PS[12].js tqd_CM[12].js tqd_CN[12].js)"
git add backup/w1/hx $FILES
git commit -qm "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo6zhHaqJQui4EtYd6U2"
T=$(mktemp -d); export GIT_INDEX_FILE=$T/idx; git read-tree --empty
for f in $FILES; do git update-index --add --cacheinfo 100644,$(git hash-object -w $f),$f; done
TR=$(git write-tree); unset GIT_INDEX_FILE
OC=$(git commit-tree $TR -m "데이터 전용: $FILES")
git merge -q -s ours --allow-unrelated-histories -m "데이터 전용 커밋 연결(jsDelivr 50MB 회피)" $OC
cd backup/w1/hx && python3 mk_skin_hx.py skin $OC && cd /home/user/amgissam-data
git add -A backup/w1/tskin/hx_block.js backup/w1/tskin/apply_hx.js backup/w1/hx
git commit -qm "HX 스킨 스크립트 갱신 ($OC)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmXo6zhHaqJQui4EtYd6U2"
git push -q -u origin HEAD:claude/project-thread-wn3ihf 2>&1 | grep -iv "moved\|location\|amgissam-data.git" || true
echo DATA $OC; echo HEAD $(git rev-parse HEAD)

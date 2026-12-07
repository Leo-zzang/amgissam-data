// 적용 대기(티스토리 로그아웃으로 저장 실패): 요점정리 줄 정렬 + W 라벨 + ▶ 제목줄
rep("cur==='k'||ns)","cur==='k'||ns||cur==='W')");
rep("<ul>${n[3].map(x=>`<li>${hl(x)}<\\/li>`).join('')}","<ul>${n[3].map(x=>`<li${/^▶/.test(x)?' class=\"sec\"':''}>${hl(x)}<\\/li>`).join('')}");
// CSS: .nt 배경줄 제거 → ul에 34px 줄, li line-height 34px, li.sec 체크 없음 (v6b 뒤에 넣어야 우선 적용)

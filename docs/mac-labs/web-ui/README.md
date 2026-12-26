# 웹 UI·브라우저 자동화 · Mac 실험

[전체 실험](../README.md) · [프로젝트별 색인](../projects.md)

화면에 남은 검색 결과, 키보드 초점, 저장 상태를 직접 확인한다.
[01](01-latest-search-wins.md)에서 입력과 응답 순서를 비교하고 [04](04-empty-list-timeline.md)에서 빈 화면의 원인을 좁힌다. 자동화가 목적이라면 [16](16-bookshelf-button-shuffle.md)에서 버튼을 고른 뒤 [17](17-verify-before-claiming-saved.md)에서 저장된 ID를 확인한다.

번호는 전체 실행 순서다. 표의 제목을 열어 **해당 파일 하나만** 새 저장소에 `LAB.md`로 복사한다.
다른 실험을 먼저 실행할 필요는 없다.

| 번호 | 실험 | 도구 | 준비 부담 | 원래 코드 |
| ---: | --- | --- | --- | --- |
| 01 | [검색어를 지웠는데 왜 잠시 뒤에 옛 결과가 돌아올까?](01-latest-search-wins.md) | solid + svelte | 낮음 | `08-B` |
| 04 | [빈 목록을 2초 더 기다리면 언제 오답이 될까?](04-empty-list-timeline.md) | agent-browser + chrome-devtools-mcp | 보통 | `07-B` |
| 07 | [세 번째 검색 결과를 닫고 키 하나로 네 번째에 갈 수 있을까?](07-focus-after-details.md) | svelte + ui | 낮음 | `08-A` |
| 14 | [보관 버튼 색이 바뀐 날, 테스트는 사라진 책도 찾아낼까?](14-bookshelf-after-reload.md) | cypress + e2e | 보통 | `14-B` |
| 15 | [검색 결과가 없을 때 추천 문구 하나로 재입력을 줄일 수 있을까?](15-empty-search-second-chance.md) | flutter + svelte | 보통 | `08-C` |
| 16 | [책 세 권을 거꾸로 놓아도 같은 책을 보관할까?](16-bookshelf-button-shuffle.md) | agent-browser + browser-use | 보통 | `07-A` |
| 17 | [이름이 둘 다 go라면 ‘저장했습니다’보다 어떤 질문이 나을까?](17-verify-before-claiming-saved.md) | NOCA + browser-use + agent-browser | 높음 | `X7` |
| 24 | [슬라이드의 마지막 링크까지 갔다가 키보드만으로 돌아올 수 있을까?](24-keyboard-return-trip.md) | frontend-slides + impeccable | 보통 | `03-B` |

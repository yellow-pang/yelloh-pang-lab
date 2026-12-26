# API·데이터베이스 · Mac 실험

[전체 실험](../README.md) · [프로젝트별 색인](../projects.md)

응답 도착 시간, 중복 처리, 데이터의 동일성과 인덱스를 검증한다.
[03](03-testclient-wire-gap.md)과 [12](12-first-line-through-proxy.md)는 같은 응답이 어디에서 지연되는지를 다룬다. [26](26-one-message-two-screens.md)에서 중복을 그림으로 설명한 다음 [20](20-lost-bookmark-reply.md)에서 재전송을 구현해 본다.

번호는 전체 실행 순서다. 표의 제목을 열어 **해당 파일 하나만** 새 저장소에 `LAB.md`로 복사한다.
다른 실험을 먼저 실행할 필요는 없다.

| 번호 | 실험 | 도구 | 준비 부담 | 원래 코드 |
| ---: | --- | --- | --- | --- |
| 03 | [내부 테스트가 통과하면 첫 줄도 제때 도착했다고 볼 수 있을까?](03-testclient-wire-gap.md) | fastapi + starlette | 낮음 | `10-D` |
| 12 | [세 줄을 하나씩 보냈는데 브라우저에는 왜 한꺼번에 뜰까?](12-first-line-through-proxy.md) | fastapi + nginx | 보통 | `10-C` |
| 20 | [책갈피 저장 응답을 잃어버리고 다시 눌렀을 때 몇 줄이 남을까?](20-lost-bookmark-reply.md) | fastapi + supabase | 보통 | `10-A` |
| 21 | [검색 서버를 Python에서 Go로 바꿔도 앱은 같은 칸을 고치라고 할까?](21-search-error-contract.md) | fastapi + fiber | 보통 | `10-B` |
| 22 | [사라진 Star 두 건, 이름 대신 ID로 대조하면 어디로 갔을까?](22-star-identity-diff.md) | alasql + elasticsearch | 보통 | `11-A` |
| 26 | [서버에 한 줄만 저장한 ‘도착했어’가 왜 폰에 두 번 뜰까?](26-one-message-two-screens.md) | system-design-101 + system-design-notes | 낮음 | `20-B` |
| 31 | [438행짜리 표에 인덱스를 더하면 드문 분류를 더 빨리 찾을까?](31-hypothetical-index-trial.md) | hypopg + pigsty | 높음 | `11-B` |

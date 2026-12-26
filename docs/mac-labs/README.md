# 새 저장소 하나로 끝내는 Mac 실험 72편

[주제별 폴더](#topics) · [프로젝트 이름으로 찾기](projects.md) · [준비 부담이 낮은 실험](#light) · [관심사별 순서](#routes) · [전체 목록](#all) · [새 문서 확인](#history)

**첫 저장소는 [01번 · latest-search-wins](web-ui/01-latest-search-wins.md)다.** 검색어는 ‘화면 미러링’인데 목록은 왜 ‘화면’으로 돌아갈까?
두 번 입력하고 응답 순서만 바꾸면 고장 장면을 재현할 수 있다. 수정 전후의 그림 두 장과 요청 번호가 적힌 표 한 장으로 설명할 수 있다.
먼저 한 편을 끝낸 뒤 다음 저장소를 연다. 72개를 차례로 설치하는 과정이 아니다.

<a id="topics"></a>

## 주제별 폴더

| 주제 | 실험 수 | 첫 실험 | 무엇을 확인하나 |
| --- | ---: | --- | --- |
| [웹 UI·브라우저 자동화](web-ui/README.md) | 8 | [01](web-ui/01-latest-search-wins.md) | 화면에 남은 검색 결과, 키보드 초점, 저장 상태를 직접 확인한다. |
| [코드 검증·AI 리뷰](coding/README.md) | 8 | [02](coding/02-rename-without-losing-flags.md) | 명세와 테스트가 AI의 구현·검토 실수를 얼마나 잡아내는지 본다. |
| [API·데이터베이스](backend/README.md) | 7 | [03](backend/03-testclient-wire-gap.md) | 응답 도착 시간, 중복 처리, 데이터의 동일성과 인덱스를 검증한다. |
| [로컬 AI·에이전트 평가](ai-agents/README.md) | 7 | [09](ai-agents/09-gguf-korean-fit.md) | 모델이 돌아가는지와 답이 정확한지, 모호할 때 되묻는지를 구분한다. |
| [문서 검색·RAG·예측](search-data/README.md) | 8 | [06](search-data/06-table-beside-text.md) | 문서 변환부터 검색 근거와 예측 오차까지 정답표로 대조한다. |
| [운영·관측·권한 관리](ops-security/README.md) | 10 | [28](ops-security/28-save-click-vs-commit.md) | 클릭과 완료, 실행과 정상 응답, 로그인과 권한을 따로 측정한다. |
| [블로그·학습·기록](writing/README.md) | 7 | [10](writing/10-can-readers-run-the-copy.md) | 글과 메모를 옮기고 다음 날에도 내용을 찾거나 설명할 수 있는지 본다. |
| [이미지·영상 제작과 재생](media/README.md) | 8 | [23](media/23-one-line-search-retry.md) | 소재를 만들고 수정하는 비용과 실제로 읽히고 재생되는 품질을 비교한다. |
| [좌표·지도·3D](vision-3d/README.md) | 6 | [08](vision-3d/08-box-resize-offset.md) | 좌표가 맞는지와 사람이 방향이나 형태를 알아보는지를 구분한다. |
| [모바일·기기 연동](devices/README.md) | 3 | [68](devices/68-rotation-state-trace.md) | 휴대전화와 컴퓨터에서 보이는 상태와 입력 결과가 일치하는지 확인한다. |

폴더는 한 실험이 다루는 주된 문제를 기준으로 정했다. 여러 주제에 걸친 실험도 파일은 한 곳에만 둔다.
번호는 전체 목록의 실행 순서이며 폴더에서 번호가 건너뛰어도 빠진 문서가 아니다.
예를 들어 `01`은 실행 순서, `08-B`는 원래 실험 코드, `latest-search-wins`는 새로 만들 저장소 이름이다.

<a id="light"></a>

## 준비 부담이 낮은 실험

도구가 준비되어 있다면 아래 질문부터 시작할 수 있다. 계정이나 모델이 없는 경우 대체 실험의 범위는 각 문서에 적었다.

- [01 · 검색어를 지웠는데 왜 잠시 뒤에 옛 결과가 돌아올까?](web-ui/01-latest-search-wins.md)
- [02 · 이름을 바꾼 책의 ‘읽어 봄’ 표시가 왜 옆 책으로 옮겨 갔을까?](coding/02-rename-without-losing-flags.md)
- [03 · 내부 테스트가 통과하면 첫 줄도 제때 도착했다고 볼 수 있을까?](backend/03-testclient-wire-gap.md)
- [05 · 이름만 바뀐 Star를 신규와 누락으로 두 번 세지 않으려면?](coding/05-star-diff-identity.md)
- [06 · PDF에서 ‘−3’을 찾았는데도 어느 칸의 숫자인지 틀릴 수 있을까?](search-data/06-table-beside-text.md)
- [07 · 세 번째 검색 결과를 닫고 키 하나로 네 번째에 갈 수 있을까?](web-ui/07-focus-after-details.md)
- [08 · 사진에 여백을 넣자 정답 상자가 밀렸다, 배율 말고 무엇이 빠졌을까?](vision-3d/08-box-resize-offset.md)
- [11 · 같은 파이썬 테스트가 새 폴더에서만 깨질 때 잠금 파일을 돌려놓으면 나을까?](coding/11-two-folders-one-lock.md)
- [25 · 360픽셀 화면에서도 누락 한 건이면 멈추라는 화살표가 보일까?](writing/25-missing-row-stop-slide.md)
- [26 · 서버에 한 줄만 저장한 ‘도착했어’가 왜 폰에 두 번 뜰까?](backend/26-one-message-two-screens.md)
- [42 · 지침에서 예시 한 줄을 빼도 공백이 든 노트로 제대로 이동할까?](coding/42-note-example-ablation.md)
- [43 · 영문 슬라이드에서 한 줄을 줄이면 ‘이 환경에서만’도 사라질까?](coding/43-shorter-copy-same-claim.md)
- [44 · 색상 한 줄을 바꿨는데 복제 수까지 달라진다면 어느 파일을 봐야 할까?](ops-security/44-helm-values-ownership.md)

## 파일 하나만 건네는 방법

1. 아래 목록에서 고른 **Markdown 하나**를 새 폴더에 `LAB.md`로 복사한다. 각 파일의 앞부분에 해당 저장소 이름으로 만드는 명령이 있다.
2. 에이전트의 작업 경로를 그 폴더로 바꾼다. 에이전트가 파일을 읽을 수 있으면 아래 한 문장만 보낸다. 파일을 직접 넘기는 환경이라면 파일 전체와 맨 아래 전용 프롬프트를 같이 보낸다.
3. `README.md`만 읽고 다시 실행해 본다. 글을 쓸 때는 `evidence/`의 첫 실패와 반례부터 연다. 결과가 기대와 달라도 검사가 그 차이를 설명하면 글감이 된다.

```text
이 폴더의 LAB.md를 끝까지 읽고 맨 아래 ‘실험 담당 에이전트에게’ 지시대로 구현과 검증을 진행해 줘. 문서 작성에서 끝내지 말고 실제 결과와 보류한 부분을 구분해 줘.
```

**완료 판단** · 새 폴더에서 재현 가능하고, 비교 양쪽의 원본 기록과 반례가 있으며, 자동 검증과 사람이 확인한 부분을 구별할 수 있어야 한다.
실제 장비가 없거나 사람이 참여하지 못했다면 관찰을 비워 둔다. 모의 결과만으로 제품이나 도구의 우열을 적지 않는다.

## 순서를 정한 기준

공개 Star 472개와 기존 분류별 65개·조합 7개를 다시 맞춰 봤다. 실험에서 다루는 저장소는 중복을 빼고 105개다.
목록의 번호는 **글을 완성해 볼 순서**다. 저장소의 품질이나 추천 점수가 아니다. 각 표의 코드는 원래 실험을 찾기 위한 식별자다.

- **먼저**: 비용이나 계정 없이 고장을 만들 수 있는가? 고친 뒤 같은 입력에서 달라진 점을 눈으로 확인할 수 있는가?
- **비슷하다면**: 검색, 검증, 문서 변환처럼 다음 프로젝트에도 그대로 쓸 원리가 남는가? 결과가 반대로 나와도 설명할 만한가?
- **나중에**: 별도 서버와 모델, 모바일 기기, 다음 날의 기억 또는 다른 사람의 관찰이 필요한가? 준비물이 있다면 앞쪽 번호를 건너뛰어도 된다.

환경을 확인한 날은 2026년 12월 26일이다. M4와 16GB 메모리, Node·Python·uv·FFmpeg·OrbStack을 기본 경로로 삼았다.
개별 도구의 설치 여부와 모델 적합성은 각 실험에서 다시 확인한다. 준비 부담은 상대적인 계획이며 시간이나 성공을 보장하지 않는다.

## 2026년 자료를 실험 질문으로 바꾼 이유

- **AI가 만든 코드를 어떻게 믿을까?** 2026년 개발자 설문의 AI 신뢰 질문 응답자 14,304명 중 48%가 쉽게 검증할 수 있을 때 믿는다고 답했다.[1] 05번에서는 같은 요청이라도 ‘같은 대상’의 기준을 주면 코드가 달라지는지 본다. 13번에서는 검토 의견 대신 실제로 실패하는 테스트를 남긴다.
- **작업이 끝났다는 말과 작업이 끝난 상태는 다르다.** 에이전트 평가 글은 답변 기록과 환경에 남은 결과를 구분한다.[2] 16·17번에서는 버튼을 누른 장면보다 새로고침한 보관함의 ID를 확인한다.
- **사용자 화면을 직접 확인한다.** Interop 2026은 대화상자 동작과 브라우저 간 접근성 검사에 주목한다.[3] 07번에서는 닫힌 뒤 키보드 초점이 어디로 가는지 기록한다. 여기서 제안한 테스트가 공식 호환성 시험이라는 뜻은 아니다.
- **Mac에서 돌아간다는 말에 조건을 붙인다.** WWDC26은 기기 내 추론과 평가 도구를 함께 다룬다.[4] 09번에서는 내 질문에 맞는 답이 나올 때까지 얼마나 기다리는지, 32·33번에서는 맥락 길이와 캐시가 그 경험을 바꾸는지 본다. 선택한 오픈소스의 성능은 직접 측정해야 한다.

<a id="routes"></a>

## 관심사별로 건너뛰기

- **사용자 화면과 HTTP**: [01](web-ui/01-latest-search-wins.md) → [04](web-ui/04-empty-list-timeline.md) → [03](backend/03-testclient-wire-gap.md) → [12](backend/12-first-line-through-proxy.md) · 입력 순서 → 빈 화면 → 두 종류의 테스트 → 중간 서버에서 생긴 지연
- **AI가 만든 코드 검증**: [02](coding/02-rename-without-losing-flags.md) → [05](coding/05-star-diff-identity.md) → [13](coding/13-midnight-patch-review.md) → [19](coding/19-search-callers-and-changes.md) · 판정 기준 → 명세 유무 → 리뷰의 가치 → 변경 범위
- **AI의 브라우저 조작**: [16](web-ui/16-bookshelf-button-shuffle.md) → [17](web-ui/17-verify-before-claiming-saved.md) → [41](ai-agents/41-ambiguous-name-holdout.md) · 옳은 버튼 → 옳은 대상 → 모호하면 되묻기
- **Mac에서 모델 선택**: [09](ai-agents/09-gguf-korean-fit.md) → [32](ai-agents/32-atlas-exception-position.md) → [33](ai-agents/33-shared-prefix-latency.md) · 기다린 시간 → 긴 문서의 정답률 → 같은 문장의 재사용
- **블로그를 옮기고 설명하기**: [06](search-data/06-table-beside-text.md) → [10](writing/10-can-readers-run-the-copy.md) → [23](media/23-one-line-search-retry.md) → [59](media/59-editable-search-caption.md) · 변환 손실 → 글 이전 → 화면 녹화 → 부분 수정
- **검색과 근거**: [27](search-data/27-detached-abstract-cards.md) → [36](search-data/36-pdf-subject-trace.md) → [37](search-data/37-catalog-paraphrase-test.md) → [38](search-data/38-name-or-purpose-search.md) · 실패 예제 → 사라진 주어 → 별칭의 효과 → 정확한 이름과 의미 검색
- **저장과 복구**: [20](backend/20-lost-bookmark-reply.md) → [22](backend/22-star-identity-diff.md) → [28](ops-security/28-save-click-vs-commit.md) → [63](ops-security/63-two-apps-private-shelves.md) · 중복 요청 → 동일성 → 완료 집계 → 소유자 구분
- **이미지와 3D**: [08](vision-3d/08-box-resize-offset.md) → [46](vision-3d/46-line-crossing-jitter.md) → [57](media/57-reopen-a-postcard.md) → [70](vision-3d/70-head-mesh-turntable.md) · 좌표 → 움직임 → 재현 가능한 제작 환경 → 돌려 볼 수 있는 모형

화살표는 읽는 순서다. 다음 파일은 앞 저장소 코드를 가져올 필요가 없다. 각 실험은 준비된 입력을 직접 만들 수 있게 작성했다.

<a id="all"></a>

## 01~10 · 먼저 글 한 편 끝내기

| 순서 | 실험과 코드 | Star 조합 | 준비 부담 | 이 실험을 고를 이유 |
| ---: | --- | --- | --- | --- |
| 01 | [검색어를 지웠는데 왜 잠시 뒤에 옛 결과가 돌아올까?](web-ui/01-latest-search-wins.md) · 08-B | solid + svelte | 낮음 | 응답을 역순으로 보내기만 해도 고장과 수정을 한 화면에서 나란히 보여 줄 수 있다. |
| 02 | [이름을 바꾼 책의 ‘읽어 봄’ 표시가 왜 옆 책으로 옮겨 갔을까?](coding/02-rename-without-losing-flags.md) · 14-A | zod + jest | 낮음 | 한 행씩 검사했을 때는 잡히지 않는 중복과 잘못 이어진 메모를 짧은 테스트로 보여 준다. |
| 03 | [내부 테스트가 통과하면 첫 줄도 제때 도착했다고 볼 수 있을까?](backend/03-testclient-wire-gap.md) · 10-D | fastapi + starlette | 낮음 | 같은 API를 두 경로로 호출해 초록색 테스트가 보장하는 범위를 그릴 수 있다. |
| 04 | [빈 목록을 2초 더 기다리면 언제 오답이 될까?](web-ui/04-empty-list-timeline.md) · 07-B | agent-browser + chrome-devtools-mcp | 보통 | 요청과 화면 이력을 나란히 놓으면 대기·빈 결과·오류·시간 초과를 가를 수 있다. |
| 05 | [이름만 바뀐 Star를 신규와 누락으로 두 번 세지 않으려면?](coding/05-star-diff-identity.md) · 02-A | OpenSpec + codex | 낮음 | 실제 이름 변경 두 건이 있어 AI가 만든 코드도 정답표로 채점할 수 있다. |
| 06 | [PDF에서 ‘−3’을 찾았는데도 어느 칸의 숫자인지 틀릴 수 있을까?](search-data/06-table-beside-text.md) · 16-B | markitdown + AFFiNE | 낮음 | 숫자는 남았지만 표의 열이나 단위가 사라지는지 원본 옆에 놓고 비교한다. |
| 07 | [세 번째 검색 결과를 닫고 키 하나로 네 번째에 갈 수 있을까?](web-ui/07-focus-after-details.md) · 08-A | svelte + ui | 낮음 | 마우스를 내려놓으면 초점이 사라진 순간을 키 입력 몇 번으로 다시 보여 줄 수 있다. |
| 08 | [사진에 여백을 넣자 정답 상자가 밀렸다, 배율 말고 무엇이 빠졌을까?](vision-3d/08-box-resize-offset.md) · 18-B | kornia + supervision | 낮음 | 정확한 좌표를 아는 도형으로 모델을 바꾸기 전에 바로잡을 오류를 설명한다. |
| 09 | [16GB 맥에 들어가는 두 GGUF, 한국어 숫자까지 덜 틀리는 쪽은 어느 쪽일까?](ai-agents/09-gguf-korean-fit.md) · 05-A | llmfit + llama.cpp | 보통 | 기기 사양과 실제 대기 시간의 차이를 이 Mac에서 직접 비교할 수 있다. 가중치 준비가 필요하다. |
| 10 | [HTML 글을 Hugo로 옮긴 뒤 복사한 예제도 같은 두 프로젝트를 찾을까?](writing/10-can-readers-run-the-copy.md) · X1 | markitdown + hugo + umami | 보통 | 직접 만든 연습용 글 한 편으로 블로그 이전의 가장 작은 검수 단위를 정한다. |

## 11~24 · 테스트가 놓친 사용자 행동 찾기

| 순서 | 실험과 코드 | Star 조합 | 준비 부담 | 이 실험을 고를 이유 |
| ---: | --- | --- | --- | --- |
| 11 | [같은 파이썬 테스트가 새 폴더에서만 깨질 때 잠금 파일을 돌려놓으면 나을까?](coding/11-two-folders-one-lock.md) · 14-C | worktrunk + uv | 낮음 | 폴더 두 개에서만 달라지는 실패를 재현해 설치 과정도 실험 조건으로 남긴다. |
| 12 | [세 줄을 하나씩 보냈는데 브라우저에는 왜 한꺼번에 뜰까?](backend/12-first-line-through-proxy.md) · 10-C | fastapi + nginx | 보통 | 응답을 빨리 만들었는데 화면은 늦는 현상을 줄별 도착 시각으로 보여 준다. |
| 13 | [한국 자정에 틀리는 날짜 함수, 다른 검토자가 새 반례를 찾을까?](coding/13-midnight-patch-review.md) · 02-D | codex + opencode | 보통 | 검토 의견 개수가 아니라 실행 가능한 날짜 반례가 늘었는지 확인한다. |
| 14 | [보관 버튼 색이 바뀐 날, 테스트는 사라진 책도 찾아낼까?](web-ui/14-bookshelf-after-reload.md) · 14-B | cypress + e2e | 보통 | 겉모습만 바꾼 화면과 저장이 깨진 화면을 동시에 비교해 회귀 검사의 가치를 묻는다. |
| 15 | [검색 결과가 없을 때 추천 문구 하나로 재입력을 줄일 수 있을까?](web-ui/15-empty-search-second-chance.md) · 08-C | flutter + svelte | 보통 | 같은 화면 폭에서 재입력과 버튼 선택을 비교한다. 두 웹 빌드와 첫 사용 관찰이 필요하다. |
| 16 | [책 세 권을 거꾸로 놓아도 같은 책을 보관할까?](web-ui/16-bookshelf-button-shuffle.md) · 07-A | agent-browser + browser-use | 보통 | 자동화의 성공 문구와 실제로 남은 항목을 비교한다. 모델 비용 변수를 분리해야 한다. |
| 17 | [이름이 둘 다 go라면 ‘저장했습니다’보다 어떤 질문이 나을까?](web-ui/17-verify-before-claiming-saved.md) · X7 | NOCA + browser-use + agent-browser | 높음 | 같은 이름의 실례가 있어 잘못된 저장을 잡아낼 수 있다. 격리 데스크톱 준비는 뒤로 뒀다. |
| 18 | [‘추천’ 한 줄에 주석을 달면 ‘직접 써 봄’까지 붙는 실수를 막을까?](coding/18-independent-badges-spec.md) · 02-C | OpenSpec + plannotator + codex | 보통 | 사람의 주석이 구현을 바꾼 지점을 네 가지 출력으로 설명한다. |
| 19 | [요약을 검색에서 빼면 내보내기 코드도 고쳐야 할까?](coding/19-search-callers-and-changes.md) · 02-B | GitNexus + opencode | 보통 | 코드 탐색 도구가 놓친 실제 호출 경로를 테스트 결과와 나란히 볼 수 있다. |
| 20 | [책갈피 저장 응답을 잃어버리고 다시 눌렀을 때 몇 줄이 남을까?](backend/20-lost-bookmark-reply.md) · 10-A | fastapi + supabase | 보통 | 중복 저장은 실생활에서 낯익다. DB 제약까지 확인해야 제대로 끝난다. |
| 21 | [검색 서버를 Python에서 Go로 바꿔도 앱은 같은 칸을 고치라고 할까?](backend/21-search-error-contract.md) · 10-B | fastapi + fiber | 보통 | 두 서버를 바꿔 끼워도 사용자가 보는 행동이 같은지를 검증한다. Go 준비가 필요하다. |
| 22 | [사라진 Star 두 건, 이름 대신 ID로 대조하면 어디로 갔을까?](backend/22-star-identity-diff.md) · 11-A | alasql + elasticsearch | 보통 | 실제 두 시점의 데이터로 저장 키 문제를 설명한다. 전체 비교에는 별도 검색 엔진이 든다. |
| 23 | [20초짜리 무음 사용법에 한 줄만 더하면 검색어를 그대로 따라 칠 수 있을까?](media/23-one-line-search-retry.md) · 17-A | Recordly + hyperframes | 보통 | 실패부터 복구까지 보여 주는 짧은 영상이 바로 글의 삽화가 된다. |
| 24 | [슬라이드의 마지막 링크까지 갔다가 키보드만으로 돌아올 수 있을까?](web-ui/24-keyboard-return-trip.md) · 03-B | frontend-slides + impeccable | 보통 | 도구가 발견한 문제와 키보드로 직접 겪은 불편이 얼마나 겹치는지 확인한다. |

## 25~33 · 원인을 그림과 시간으로 설명하기

| 순서 | 실험과 코드 | Star 조합 | 준비 부담 | 이 실험을 고를 이유 |
| ---: | --- | --- | --- | --- |
| 25 | [360픽셀 화면에서도 누락 한 건이면 멈추라는 화살표가 보일까?](writing/25-missing-row-stop-slide.md) · 03-A | diagram-design + frontend-slides | 낮음 | 한 장의 그림을 넣고 설명에서 사라진 예외 조건을 찾아낼 수 있다. |
| 26 | [서버에 한 줄만 저장한 ‘도착했어’가 왜 폰에 두 번 뜰까?](backend/26-one-message-two-screens.md) · 20-B | system-design-101 + system-design-notes | 낮음 | 코드보다 먼저 재전송을 그려 보며 중복 처리에 대한 오해를 확인한다. |
| 27 | [RAG가 숫자는 맞히고 논문 제목을 틀리면 어디부터 다시 읽어야 할까?](search-data/27-detached-abstract-cards.md) · 20-C | llm-course + production-agentic-rag-course | 보통 | 본문만 자르면 사라지는 제목을 직접 재현한 뒤 강의 예제에 적용한다. |
| 28 | [저장 버튼을 일곱 번 눌렀는데 왜 보관함에는 다섯 개만 남을까?](ops-security/28-save-click-vs-commit.md) · 13-A | umami + posthog | 높음 | 클릭과 저장 완료를 혼동하는 비용을 두 집계 화면에서 확인한다. 분석 환경이 필요하다. |
| 29 | [검색 결과가 없었다는 아홉 번 중 몇 번이나 서버가 빈 목록을 보냈을까?](ops-security/29-empty-error-or-closed.md) · 13-C | umami + loki | 보통 | 실행 기록과 사용자에게 보인 상태를 맞춰 데이터가 비는 이유를 해석한다. |
| 30 | [스무 건 중 딱 한 번 멈춘 검색을 로그에서 다시 찾을 수 있을까?](ops-security/30-one-slow-request.md) · 13-B | prometheus + loki | 보통 | 지표에서 개별 요청까지 찾아가는 과정을 보여 주지만 수집기 두 가지를 관리해야 한다. |
| 31 | [438행짜리 표에 인덱스를 더하면 드문 분류를 더 빨리 찾을까?](backend/31-hypothetical-index-trial.md) · 11-B | hypopg + pigsty | 높음 | 예상 비용과 실제 시간의 차이가 분명한 글감이다. 확장 설치가 가능한 별도 DB가 필요하다. |
| 32 | [지도책만 14일이라는 한 줄, 안내문 가운데로 옮기면 놓칠까?](ai-agents/32-atlas-exception-position.md) · 05-B | transformers + llama.cpp | 높음 | 긴 입력에서 정확히 어느 위치를 놓치는지 정답 문장으로 판정한다. 모델 형식을 맞춰야 한다. |
| 33 | [날짜 한 줄을 질문 앞으로 옮기면 같은 안내문을 다시 읽는 시간이 줄어들까?](ai-agents/33-shared-prefix-latency.md) · 05-C | omlx + llama.cpp | 높음 | 대화가 길어질수록 빨라진다는 인상을 실제 캐시 관측과 구분한다. 두 실행기가 필요하다. |

## 34~43 · AI가 찾은 근거와 틀린 답 검증하기

| 순서 | 실험과 코드 | Star 조합 | 준비 부담 | 이 실험을 고를 이유 |
| ---: | --- | --- | --- | --- |
| 34 | [오프라인 지원 표에서 ‘모름’은 어느 단계에서 ‘불가’로 바뀔까?](ai-agents/34-offline-claim-ledger.md) · 01-C | PraisonAI + open-webui | 보통 | 근거가 없는 항목을 불가로 단정하는 순간을 원문까지 거슬러 올라간다. |
| 35 | [검색 결과가 비었을 때, 두 번째 에이전트는 엉뚱한 추천만 골라낼까?](ai-agents/35-empty-search-second-look.md) · 01-A | open-webui + PraisonAI | 보통 | 답변 역할을 한 번 더 나누면 놓치는 정답도 늘어나는지 본다. |
| 36 | [‘지원한다’고 나온 PDF, 어느 도구 얘기인지 쪽수까지 맞을까?](search-data/36-pdf-subject-trace.md) · 04-A | PageIndex + ragflow | 높음 | 제목이 잘린 짧은 문단이 왜 반대 답으로 이어지는지 보여 준다. 색인 준비가 관건이다. |
| 37 | [‘휴대폰을 노트북에서 만지기’는 별칭만으로 찾을 수 있을까?](search-data/37-catalog-paraphrase-test.md) · 04-D | ragflow + PageIndex | 높음 | 검색 서버를 놓을 가치가 있는지 별칭표와 비교한다. 독립된 질문을 먼저 모아야 한다. |
| 38 | [제품명을 아는 사람과 용도만 기억하는 사람에게 같은 검색창을 줘도 될까?](search-data/38-name-or-purpose-search.md) · 11-C | elasticsearch + turbovec | 높음 | 정확한 이름과 모호한 표현에 다른 검색이 필요한지 같은 후보로 판단한다. 임베딩이 필요하다. |
| 39 | [검색 결과가 열 건인데 설명서에는 스무 건, 어느 파일을 고쳐야 할까?](search-data/39-search-default-conflict.md) · 04-C | graphify + ragflow | 높음 | 문서와 코드 중 누가 맞는지 실행 결과가 판정한다. 복수 색인 구성이 필요하다. |
| 40 | [장소만 바꾼 독서 모임, 일정을 거꾸로 넣으면 시각도 바뀔까?](ai-agents/40-reading-club-memory.md) · 04-B | graphiti + hindsight | 높음 | 기억을 고치는 것과 새로 입력하는 것을 분리한다. 두 기억 저장소의 초기화가 중요하다. |
| 41 | [go에서 배운 되묻기 규칙은 처음 보는 node에도 통할까?](ai-agents/41-ambiguous-name-holdout.md) · X4 | harness2 + knolo-core + mlflow | 높음 | 일반화 여부를 처음 보는 이름으로 묻는다. 세 도구에 평가 코드를 더해야 한다. |
| 42 | [지침에서 예시 한 줄을 빼도 공백이 든 노트로 제대로 이동할까?](coding/42-note-example-ablation.md) · 03-C | obsidian-skills + SkillEvaluator | 낮음 | 중복처럼 보이는 지침을 삭제하기 전에 열리지 않는 노트가 생기는지 확인한다. |
| 43 | [영문 슬라이드에서 한 줄을 줄이면 ‘이 환경에서만’도 사라질까?](coding/43-shorter-copy-same-claim.md) · 03-D | humanizer + frontend-slides | 낮음 | 문장을 줄이다 빠진 조건을 셀 수 있다. 영어 교정과 독해를 따로 본다. |

## 44~52 · 설정이나 시간이 바뀌어도 다시 확인하기

| 순서 | 실험과 코드 | Star 조합 | 준비 부담 | 이 실험을 고를 이유 |
| ---: | --- | --- | --- | --- |
| 44 | [색상 한 줄을 바꿨는데 복제 수까지 달라진다면 어느 파일을 봐야 할까?](ops-security/44-helm-values-ownership.md) · 12-C | ansible + helm | 낮음 | 배포하지 않고도 두 설정 파일의 우선순위를 최종 출력으로 판단할 수 있다. |
| 45 | [배너를 넣은 폴더와 뺀 폴더에서 검사 경고가 똑같다면 무엇을 더 확인할까?](ops-security/45-runtime-banner-check.md) · 15-B | infisical + trivy | 보통 | 파일 검사와 설정 공급의 역할 차이를 무해한 표식으로 구분한다. 로컬 관리 환경이 든다. |
| 46 | [선을 한 번 넘은 상자가 여러 번으로 보인다면, 좌표와 추적 번호 중 무엇을 볼까?](vision-3d/46-line-crossing-jitter.md) · 18-C | pytorch + supervision | 보통 | 움직이는 물체의 수와 통과 사건 수가 왜 다른지 합성 좌표로 확인한다. |
| 47 | [내일의 Star를 매일 0개로 예상해도 시계열 모델보다 덜 틀릴까?](search-data/47-star-count-zero-baseline.md) · 18-A | timesfm + pytorch | 높음 | 실측 기록이 이미 있지만 모델 설치 전에 예측 대상과 관측 가능 범위를 정해야 한다. |
| 48 | [지난주 같은 요일을 따라 쓰는 것보다 두 모델이 몰린 날을 덜 놓칠까?](search-data/48-star-forecast-replay.md) · X5 | xgboost + timesfm + mlflow | 높음 | 새 기간에 이전 결론이 유지되는지 본다. 본격적인 평가에는 추가 관측 기간이 필요하다. |
| 49 | [산책길에 떠올린 생각을 다음 날 찾으려면 첫마디를 어떻게 꺼내야 할까?](writing/49-walk-note-recall.md) · 16-A | Handy + logseq | 보통 | 사람이 직접 만든 음성 메모라 결과가 구체적이다. 다음 날 찾는 시간까지 재야 한다. |
| 50 | [가상 인덱스가 빠르다는 말을 다음 날에도 반박할 수 있을까?](writing/50-index-note-next-day.md) · 01-B | deer-flow + DeepTutor | 높음 | AI가 만든 설명의 빈틈을 다음 날 풀어 본 문제로 판단한다. 직접 채점이 필요하다. |
| 51 | [NOT NULL을 외우면 빈 문자열이 저장될지도 맞힐 수 있을까?](writing/51-definition-or-counterexample.md) · 20-A | backend-interview-question + anki | 높음 | 정의를 외우는 것과 응용하는 것의 차이를 볼 수 있다. 일주일 뒤 검사까지 기다려야 한다. |
| 52 | [하단 날짜는 무시하고 신청 마감이 하루 당겨진 것만 알릴 수 있을까?](writing/52-notice-deadline-diff.md) · 07-C | crawl4ai + n8n | 보통 | 알림이 쌓이는 이유를 간단한 본문 수정으로 재현한다. 워크플로 도구와 수집기가 필요하다. |

## 53~64 · 제작 도구와 격리 환경이 있을 때

| 순서 | 실험과 코드 | Star 조합 | 준비 부담 | 이 실험을 고를 이유 |
| ---: | --- | --- | --- | --- |
| 53 | [지도를 흑백으로 줄여도 물길 끝과 산책로 끝을 구별할 수 있을까?](vision-3d/53-gray-river-legend.md) · 09-C | awesome-design-md + prettymaps | 보통 | 지도에서 색을 걷어 냈을 때 무엇이 사라지는지 보여 준다. 경로와 판독 조건을 맞춰야 한다. |
| 54 | [갈림길 두 곳을 한꺼번에 보여 주면 첫 회전을 더 자주 틀릴까?](vision-3d/54-two-turn-plaza.md) · 09-A | prettymaps + manim | 높음 | 갈림길 설명의 실패를 관찰하려면 지도와 처음 보는 독자가 함께 필요하다. |
| 55 | [강을 확대했다가 돌아올 때 작은 전체 지도가 다리를 다시 찾는 데 도움이 될까?](vision-3d/55-river-zoom-return.md) · 09-B | pixel-biosphere + prettymaps | 보통 | 기준점을 잃는 순간을 시각화한다. 서로 다른 지형을 같은 비교군으로 쓰면 안 된다. |
| 56 | [5초 안에 다 못 읽는 검색 안내는 화면을 늘릴까, 문장을 줄일까?](media/56-silent-caption-budget.md) · 06-C | OpenMontage + voicebox | 보통 | 화면을 길게 보여 줄지 문장을 줄일지 결정할 수 있다. 처음 읽는 사람의 관찰이 필요하다. |
| 57 | [그림 작업을 JSON으로 저장했는데 왜 다른 창에서는 열기만 될까?](media/57-reopen-a-postcard.md) · 06-B | ComfyUI + ComfyUI-Manager | 높음 | 다시 열리지 않는 작업 흐름을 재현한다. 격리된 생성 환경 두 개가 필요하다. |
| 58 | [가방 색을 먼저 정하면 세 장짜리 콘티를 몇 장 덜 그릴까?](media/58-rainy-bag-storyboard.md) · 06-D | OpenMontage + ComfyUI | 높음 | 다시 만드는 장면을 셀 수 있지만 시각적 일관성은 사람이 판단해야 한다. |
| 59 | [15초 소개 영상에서 검색어 한 줄을 고치려면 배경도 다시 만들어야 할까?](media/59-editable-search-caption.md) · X3 | cinetic + ComfyUI + hyperframes | 높음 | 같은 수정 요청을 두 편집 방식에 적용한다. 렌더링과 소재 준비를 끝내야 비교가 된다. |
| 60 | [컨테이너는 실행 중인데 왜 엉뚱한 첫 화면이 뜰까?](ops-security/60-running-but-wrong-page.md) · 12-A | ansible + arcane | 높음 | 실제 응답과 관리 화면의 차이를 확인한다. 개인 컨테이너와 분리할 환경이 먼저다. |
| 61 | [메모 세 줄을 요약하는 데 작업 폴더 전체의 쓰기 권한이 필요할까?](ops-security/61-memo-folder-scope.md) · 15-A | nono + openshell | 높음 | 요약 결과와 허용 범위를 함께 검사한다. 지원되는 격리 환경이 없으면 검증을 보류한다. |
| 62 | [로그인은 그대로 둔 채 설정 수정 권한만 거둘 수 있을까?](ops-security/62-login-versus-edit-rights.md) · 15-C | authentik + infisical | 높음 | 신원과 권한을 구분할 수 있다. 별도 관리 화면 두 곳에 연습 역할을 만들어야 한다. |
| 63 | [두 앱에서 로그인은 이어져도 A가 지운 go는 B의 보관함에 남을까?](ops-security/63-two-apps-private-shelves.md) · X6 | keycloak + fastapi + mongo | 높음 | 두 계정의 저장 결과까지 검증하는 종합편이다. 로그인과 DB를 따로 점검해야 한다. |
| 64 | [같은 태그를 다시 배포하면 어제 보던 A 화면으로 돌아갈까?](ops-security/64-tag-rollback-proof.md) · 12-B | harbor + coolify | 높음 | 이미지 식별값으로 복구를 증명한다. 별도 등록소와 배포 환경이 있는 날에 잡는다. |

## 65~72 · 추가 기기나 실행 환경을 확보한 뒤

| 순서 | 실험과 코드 | Star 조합 | 준비 부담 | 이 실험을 고를 이유 |
| ---: | --- | --- | --- | --- |
| 65 | [사진 두 장의 이름이 같아도 옮긴 메모에 맞는 그림이 뜰까?](writing/65-two-photos-one-name.md) · 16-C | localsend + logseq | 높음 | 두 번째 기기가 있어야 경로가 살아남았는지 확인할 수 있다. |
| 66 | [촬영 날짜만 기억날 때와 장면만 기억날 때, 파일 이름을 어떻게 지을까?](media/66-find-six-silent-clips.md) · 17-C | immich + jellyfin | 높음 | 미디어 사본과 두 개의 서가를 준비한 뒤에야 탐색 조건을 맞출 수 있다. |
| 67 | [같은 한글 자막인데 왜 재생 기기를 바꾸면 받침과 줄바꿈이 달라질까?](media/67-korean-caption-playback.md) · 17-B | hyperframes + jellyfin | 높음 | 두 번째 재생 장치가 있어야 기기별 자막 차이라는 본래 질문을 다룰 수 있다. |
| 68 | [폰을 돌린 뒤 사라진 검색어는 휴대전화에서도 지워졌을까?](devices/68-rotation-state-trace.md) · 19-A | scrcpy + escrcpy | 높음 | 기기 회전과 창 크기 변경의 차이는 실제 Android 기기가 있어야 글이 된다. |
| 69 | [폰에 ‘화면 미러링 2회’를 넣을 때 손이 덜 가면 오타도 줄까?](devices/69-korean-input-roundtrip.md) · 19-B | escrcpy + scrcpy | 높음 | 한글 입력 손실을 직접 확인하려면 본인 기기와 입력기 조합이 필요하다. |
| 70 | [정면이 꼭 맞는 가상 얼굴도 옆으로 돌리면 왜 턱선이 달라질까?](vision-3d/70-head-mesh-turntable.md) · X2 | GNM + three.js | 높음 | 구조와 시각 품질을 분리할 수 있지만 출력 형식 확인과 3D 변환 코드가 선행한다. |
| 71 | [찻잔에서 김만 피워 달랬는데 왜 창틀까지 움직일까?](media/71-steam-or-camera.md) · 06-A | ComfyUI + LTX-2 | 높음 | 지원 환경과 가중치가 확보된 뒤에야 장면의 일관성을 눈으로 비교할 수 있다. |
| 72 | [폰을 가로로 돌려도 녹화 화면에 버튼과 설명을 함께 남길 수 있을까?](devices/72-phone-demo-window-zones.md) · 19-C | PowerToys + scrcpy | 높음 | 원래의 창 배치 비교에는 Windows와 Android가 모두 필요하다. Mac 대체판은 별도로 판단한다. |

<a id="history"></a>

## 새 문서 확인하기

저장소 루트에서 실행한다. ZIP에는 Git 이력이 없다. 첫 명령은 아직 추적하지 않는 파일, 두 번째는 커밋으로 추가된 실험과 추가 날짜, 세 번째는 한 주제의 수정 내역이다.

```sh
git ls-files --others --exclude-standard -- docs/mac-labs/
git log --diff-filter=A --date=short --format='%ad %h %s' --name-only -- 'docs/mac-labs/*/[0-9]*.md'
git log --oneline -- docs/mac-labs/web-ui/
```

새 실험에는 가장 큰 번호 다음부터 새 번호를 붙이고 기존 번호와 파일명을 유지한다.
해당 주제 폴더의 목차, 이 페이지의 전체 목록과 개수, [프로젝트별 색인](projects.md)을 함께 갱신한다.
개별 계획서는 폴더 밖의 파일 없이도 실행할 수 있어야 한다. 기준 데이터·판정 방법·전용 프롬프트는 계획서 안에 둔다.

## 글을 올리기 전에

- 글 제목의 질문에 답하는 실제 파일은 어디 있는가? 성공 장면뿐 아니라 실패나 변화가 없던 조건도 남겼는가?
- 화면이 바뀐 이유를 코드 한 곳이나 측정값 한 줄까지 거슬러 올라갈 수 있는가?
- 다른 사람이 같은 입력으로 같은 판정을 낼 수 있는가? 개인 식별 정보, 인증값, 권한 없는 자료는 없는가?
- 측정 결과, 직접 느낀 점, 아직 검증하지 못한 다음 질문을 구별했는가?

## 우선순위를 정할 때 읽은 자료

[1] 2026 개발자 설문 · AI 답변 검증 방식

<https://survey.stackoverflow.co/2026/ai/data>

[2] 에이전트 평가에서 실제 종료 상태를 확인하는 방법

<https://www.anthropic.com/research/demystifying-evals-for-ai-agents>

[3] Interop 2026 · 웹 접근성 테스트와 브라우저 호환성

<https://web.dev/blog/interop-2026?hl=ko>

[4] WWDC26 · 기기 내 모델 실행과 평가 도구

<https://developer.apple.com/wwdc26/guides/machine-learning>

# 문서 검색·RAG·예측 · Mac 실험

[전체 실험](../README.md) · [프로젝트별 색인](../projects.md)

문서 변환부터 검색 근거와 예측 오차까지 정답표로 대조한다.
[06](06-table-beside-text.md)에서 표를 옮긴 뒤 [27](27-detached-abstract-cards.md)과 [36](36-pdf-subject-trace.md)에서 근거가 어디서 끊기는지 확인한다. 수치 예측은 [47](47-star-count-zero-baseline.md)과 [48](48-star-forecast-replay.md)에 입력 자료가 들어 있다.

번호는 전체 실행 순서다. 표의 제목을 열어 **해당 파일 하나만** 새 저장소에 `LAB.md`로 복사한다.
다른 실험을 먼저 실행할 필요는 없다.

| 번호 | 실험 | 도구 | 준비 부담 | 원래 코드 |
| ---: | --- | --- | --- | --- |
| 06 | [PDF에서 ‘−3’을 찾았는데도 어느 칸의 숫자인지 틀릴 수 있을까?](06-table-beside-text.md) | markitdown + AFFiNE | 낮음 | `16-B` |
| 27 | [RAG가 숫자는 맞히고 논문 제목을 틀리면 어디부터 다시 읽어야 할까?](27-detached-abstract-cards.md) | llm-course + production-agentic-rag-course | 보통 | `20-C` |
| 36 | [‘지원한다’고 나온 PDF, 어느 도구 얘기인지 쪽수까지 맞을까?](36-pdf-subject-trace.md) | PageIndex + ragflow | 높음 | `04-A` |
| 37 | [‘휴대폰을 노트북에서 만지기’는 별칭만으로 찾을 수 있을까?](37-catalog-paraphrase-test.md) | ragflow + PageIndex | 높음 | `04-D` |
| 38 | [제품명을 아는 사람과 용도만 기억하는 사람에게 같은 검색창을 줘도 될까?](38-name-or-purpose-search.md) | elasticsearch + turbovec | 높음 | `11-C` |
| 39 | [검색 결과가 열 건인데 설명서에는 스무 건, 어느 파일을 고쳐야 할까?](39-search-default-conflict.md) | graphify + ragflow | 높음 | `04-C` |
| 47 | [내일의 Star를 매일 0개로 예상해도 시계열 모델보다 덜 틀릴까?](47-star-count-zero-baseline.md) | timesfm + pytorch | 높음 | `18-A` |
| 48 | [지난주 같은 요일을 따라 쓰는 것보다 두 모델이 몰린 날을 덜 놓칠까?](48-star-forecast-replay.md) | xgboost + timesfm + mlflow | 높음 | `X5` |

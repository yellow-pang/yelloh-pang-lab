# 로컬 AI·에이전트 평가 · Mac 실험

[전체 실험](../README.md) · [프로젝트별 색인](../projects.md)

모델이 돌아가는지와 답이 정확한지, 모호할 때 되묻는지를 구분한다.
로컬 모델을 고른다면 [09](09-gguf-korean-fit.md) → [32](32-atlas-exception-position.md) → [33](33-shared-prefix-latency.md) 순으로 용량·정확도·지연을 살핀다. 답변을 검토하는 역할에 관심이 있다면 [34](34-offline-claim-ledger.md) → [35](35-empty-search-second-look.md) → [41](41-ambiguous-name-holdout.md) 순으로 본다.

번호는 전체 실행 순서다. 표의 제목을 열어 **해당 파일 하나만** 새 저장소에 `LAB.md`로 복사한다.
다른 실험을 먼저 실행할 필요는 없다.

| 번호 | 실험 | 도구 | 준비 부담 | 원래 코드 |
| ---: | --- | --- | --- | --- |
| 09 | [16GB 맥에 들어가는 두 GGUF, 한국어 숫자까지 덜 틀리는 쪽은 어느 쪽일까?](09-gguf-korean-fit.md) | llmfit + llama.cpp | 보통 | `05-A` |
| 32 | [지도책만 14일이라는 한 줄, 안내문 가운데로 옮기면 놓칠까?](32-atlas-exception-position.md) | transformers + llama.cpp | 높음 | `05-B` |
| 33 | [날짜 한 줄을 질문 앞으로 옮기면 같은 안내문을 다시 읽는 시간이 줄어들까?](33-shared-prefix-latency.md) | omlx + llama.cpp | 높음 | `05-C` |
| 34 | [오프라인 지원 표에서 ‘모름’은 어느 단계에서 ‘불가’로 바뀔까?](34-offline-claim-ledger.md) | PraisonAI + open-webui | 보통 | `01-C` |
| 35 | [검색 결과가 비었을 때, 두 번째 에이전트는 엉뚱한 추천만 골라낼까?](35-empty-search-second-look.md) | open-webui + PraisonAI | 보통 | `01-A` |
| 40 | [장소만 바꾼 독서 모임, 일정을 거꾸로 넣으면 시각도 바뀔까?](40-reading-club-memory.md) | graphiti + hindsight | 높음 | `04-B` |
| 41 | [go에서 배운 되묻기 규칙은 처음 보는 node에도 통할까?](41-ambiguous-name-holdout.md) | harness2 + knolo-core + mlflow | 높음 | `X4` |

# 코드 검증·AI 리뷰 · Mac 실험

[전체 실험](../README.md) · [프로젝트별 색인](../projects.md)

명세와 테스트가 AI의 구현·검토 실수를 얼마나 잡아내는지 본다.
[02](02-rename-without-losing-flags.md)에서 먼저 정답을 손으로 만들고 [05](05-star-diff-identity.md)에서 그 기준을 명세로 전달한다. [13](13-midnight-patch-review.md)에서는 검토 의견을 실제 실패하는 테스트로 바꿔 본다.

번호는 전체 실행 순서다. 표의 제목을 열어 **해당 파일 하나만** 새 저장소에 `LAB.md`로 복사한다.
다른 실험을 먼저 실행할 필요는 없다.

| 번호 | 실험 | 도구 | 준비 부담 | 원래 코드 |
| ---: | --- | --- | --- | --- |
| 02 | [이름을 바꾼 책의 ‘읽어 봄’ 표시가 왜 옆 책으로 옮겨 갔을까?](02-rename-without-losing-flags.md) | zod + jest | 낮음 | `14-A` |
| 05 | [이름만 바뀐 Star를 신규와 누락으로 두 번 세지 않으려면?](05-star-diff-identity.md) | OpenSpec + codex | 낮음 | `02-A` |
| 11 | [같은 파이썬 테스트가 새 폴더에서만 깨질 때 잠금 파일을 돌려놓으면 나을까?](11-two-folders-one-lock.md) | worktrunk + uv | 낮음 | `14-C` |
| 13 | [한국 자정에 틀리는 날짜 함수, 다른 검토자가 새 반례를 찾을까?](13-midnight-patch-review.md) | codex + opencode | 보통 | `02-D` |
| 18 | [‘추천’ 한 줄에 주석을 달면 ‘직접 써 봄’까지 붙는 실수를 막을까?](18-independent-badges-spec.md) | OpenSpec + plannotator + codex | 보통 | `02-C` |
| 19 | [요약을 검색에서 빼면 내보내기 코드도 고쳐야 할까?](19-search-callers-and-changes.md) | GitNexus + opencode | 보통 | `02-B` |
| 42 | [지침에서 예시 한 줄을 빼도 공백이 든 노트로 제대로 이동할까?](42-note-example-ablation.md) | obsidian-skills + SkillEvaluator | 낮음 | `03-C` |
| 43 | [영문 슬라이드에서 한 줄을 줄이면 ‘이 환경에서만’도 사라질까?](43-shorter-copy-same-claim.md) | humanizer + frontend-slides | 낮음 | `03-D` |

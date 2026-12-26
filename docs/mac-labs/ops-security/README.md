# 운영·관측·권한 관리 · Mac 실험

[전체 실험](../README.md) · [프로젝트별 색인](../projects.md)

클릭과 완료, 실행과 정상 응답, 로그인과 권한을 따로 측정한다.
로그와 지표를 보려면 [28](28-save-click-vs-commit.md) → [29](29-empty-error-or-closed.md) → [30](30-one-slow-request.md), 권한 경계를 보려면 [61](61-memo-folder-scope.md) → [62](62-login-versus-edit-rights.md) → [63](63-two-apps-private-shelves.md) 순서가 좋다. [60](60-running-but-wrong-page.md)과 [64](64-tag-rollback-proof.md)는 배포 상태와 복구를 확인한다.

번호는 전체 실행 순서다. 표의 제목을 열어 **해당 파일 하나만** 새 저장소에 `LAB.md`로 복사한다.
다른 실험을 먼저 실행할 필요는 없다.

| 번호 | 실험 | 도구 | 준비 부담 | 원래 코드 |
| ---: | --- | --- | --- | --- |
| 28 | [저장 버튼을 일곱 번 눌렀는데 왜 보관함에는 다섯 개만 남을까?](28-save-click-vs-commit.md) | umami + posthog | 높음 | `13-A` |
| 29 | [검색 결과가 없었다는 아홉 번 중 몇 번이나 서버가 빈 목록을 보냈을까?](29-empty-error-or-closed.md) | umami + loki | 보통 | `13-C` |
| 30 | [스무 건 중 딱 한 번 멈춘 검색을 로그에서 다시 찾을 수 있을까?](30-one-slow-request.md) | prometheus + loki | 보통 | `13-B` |
| 44 | [색상 한 줄을 바꿨는데 복제 수까지 달라진다면 어느 파일을 봐야 할까?](44-helm-values-ownership.md) | ansible + helm | 낮음 | `12-C` |
| 45 | [배너를 넣은 폴더와 뺀 폴더에서 검사 경고가 똑같다면 무엇을 더 확인할까?](45-runtime-banner-check.md) | infisical + trivy | 보통 | `15-B` |
| 60 | [컨테이너는 실행 중인데 왜 엉뚱한 첫 화면이 뜰까?](60-running-but-wrong-page.md) | ansible + arcane | 높음 | `12-A` |
| 61 | [메모 세 줄을 요약하는 데 작업 폴더 전체의 쓰기 권한이 필요할까?](61-memo-folder-scope.md) | nono + openshell | 높음 | `15-A` |
| 62 | [로그인은 그대로 둔 채 설정 수정 권한만 거둘 수 있을까?](62-login-versus-edit-rights.md) | authentik + infisical | 높음 | `15-C` |
| 63 | [두 앱에서 로그인은 이어져도 A가 지운 go는 B의 보관함에 남을까?](63-two-apps-private-shelves.md) | keycloak + fastapi + mongo | 높음 | `X6` |
| 64 | [같은 태그를 다시 배포하면 어제 보던 A 화면으로 돌아갈까?](64-tag-rollback-proof.md) | harbor + coolify | 높음 | `12-B` |

# CLAUDE.md

Claude Code가 이 저장소에서 작업할 때 읽는 안내 문서입니다.
문서 작성 규칙의 기준은 `AGENTS.md`이며, 아래 import로 함께 불러옵니다.
이 파일에는 Claude Code와 Orca에서 작업할 때 필요한 내용만 덧붙입니다.

@AGENTS.md

## 응답 언어

- 사용자와의 대화, 진행 상황 보고, 작업 요약은 한국어로 작성한다.
- 일본어·중국어 등 다른 언어를 설명 본문에 섞지 않는다.
- 명령어, 코드, 파일 경로, 모델용 프롬프트는 원문 언어를 유지하고 코드 블록이나 인라인 코드로 구분한다.

## 저장소 성격

- 관심이 가는 공개 프로젝트를 모은 개인 GitHub Star 카탈로그다. `AGENTS.md`와 `docs/maintenance.md`를 따른다.
- `data/stars.json`에서 분류·요약·검색어를 관리한다. `note`는 사용자가 직접 쓴 공개 의견만 담고 자동 갱신 시 보존한다. `README.md`와 `stars/`는 생성 결과다.
- Python 3.9 이상과 표준 라이브러리를 사용한다. GitHub와 비교하거나 동기화할 때만 인증된 `gh`가 필요하다.

## Orca worktree에서 작업할 때

Orca는 작업마다 별도의 git worktree(같은 저장소를 다른 폴더에 펼친 작업 사본)를 만들고 그 안에서 Claude Code를 실행한다.

- 현재 작업 폴더가 해당 worktree다. 다른 worktree나 원본 checkout(`/Users/tro/dev/yelloh-pang-lab`)의 파일을 수정하지 않는다.
- 작업을 시작하면 `git status --short`와 `git branch --show-current`로 현재 브랜치와 변경 상태를 먼저 확인한다.
- 여러 worktree가 같은 문서를 동시에 고치면 합칠 때 충돌이 생긴다. 특히 카탈로그 원본과 생성 결과은 한 worktree에서만 수정한다.
- worktree 삭제, 브랜치 삭제, `git reset --hard`처럼 작업 내용을 지우는 동작은 사용자가 요청한 경우에만 한다.

## Git 작업

- 스테이징, 커밋, 푸시, PR 생성은 사용자가 승인한 경우에만 한다.
- 커밋 메시지는 기존 기록과 같은 형식을 따른다.
  - 제목: `docs: ` 뒤에 한국어로 무엇을 왜 바꿨는지 쓴다. 예: `docs: 공개 GitHub Star 목록과 용도별 분류 갱신`
  - 본문: 필요하면 `- `로 시작하는 한국어 목록으로 변경 목적을 적는다.
- 관련 없는 파일을 한 커밋에 섞지 않는다.

## 작업 마무리 점검

- `git diff --check`로 줄 끝 공백 등 형식 문제를 확인한다.
- 새로 추가하거나 바꾼 상대 링크가 실제 파일을 가리키는지 확인한다.
- `python3 scripts/catalog.py check --strict`로 분류와 생성 결과를 점검한다.
- 완료 보고에는 바꾼 파일, 확인한 내용, 남은 일을 짧게 적는다.

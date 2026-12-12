# Star 목록 관리

[처음으로](../README.md) · [전체 목록](../stars/all.md) · [분류 기준](classification-rules.md)

이 저장소는 공개 Star를 다시 찾기 위한 목록이다. 블로그 글을 작성하거나 게시 상태를 추적하지 않는다.
아래 명령은 저장소 최상위 폴더에서 실행한다. Python 3.9 이상이면 검색·생성·검증에 추가 패키지가 필요 없다.

## 찾기

[전체 목록](../stars/all.md)에서 브라우저의 찾기 기능을 쓰거나 아래처럼 검색한다.
검색어를 여럿 주면 이름·요약·태그·언어·공개 메모에 모든 단어가 들어간 항목을 찾는다. 영문 대소문자는 구분하지 않는다.
특정 분류에서만 찾으려면 `--category` 뒤에 [분류 키](classification-rules.md)를 붙인다. 분류만 지정하면 해당 항목을 모두 보여준다.

```sh
python3 scripts/catalog.py find 음성 합성
python3 scripts/catalog.py find --category monitoring 로그 수집
python3 scripts/catalog.py find 브라우저 Python
```

## 새 Star 반영하기

1. GitHub CLI(`gh`)에서 로그인한 계정을 확인한다. `data/stars.json`의 `owner`와 같아야 한다.
2. 아래 두 명령으로 변경을 먼저 살펴본다. `sync`만 실행하면 파일을 쓰지 않는다.

```sh
gh auth status
python3 scripts/catalog.py sync
```

3. 반영하려면 `python3 scripts/catalog.py sync --apply`를 실행한다. **이 단계는 JSON만 바꾼다.** GitHub의 Star나 예약 작업을 변경하지 않는다.
4. [원본](../data/stars.json)에서 `"category": "review"`로 새 항목을 찾는다. 공식 README와 예제를 읽고 `category`, `summary`, `tags`를 채운다. 새 이름이나 소개가 바뀐 프로젝트는 기존 설명이 여전히 맞는지도 확인한다.
5. 다음 명령으로 읽기용 문서를 만들고 검증한다.

```sh
python3 scripts/catalog.py build
python3 scripts/catalog.py check --strict
git diff --check
git status --short
```

일부 분류를 나중으로 미루면 `check`로 구조만 확인한다. `--strict`는 `review`가 하나라도 남으면 실패한다.
`check --live`는 GitHub를 다시 조회해 현재 공개 항목, 순서와 수집 필드까지 비교한다. 글 내용의 정확성은 별도 검토가 필요하다.

## 무엇을 편집하나?

- `data/stars.json`: `stars` 배열의 한 항목이 한 저장소다. `id`는 이름·소유자가 바뀌었을 때 같은 저장소인지 구분하는 기준이다.
- `name`, `starred_at`, `language`, `archived`, `description`은 GitHub에서 가져온다. URL은 `name`에서 만든다. 날짜는 원본에 UTC로 저장하고 화면에서 한국 시간으로 표시한다. 변동이 잦은 인기 순위는 관리하지 않는다.
- `category`, `summary`, `tags`, `note`는 직접 편집한다. **메모는 공개 문서에도 표시된다.** 민감한 정보나 개인 연락처를 넣지 않는다. 이름이 바뀌어도 같은 ID라면 이 필드들을 유지한다.
- `data/categories.json`: 분류 키와 화면 이름을 정한다. 키 변경 시 해당 항목과 분류 기준도 함께 수정한다. 비어 있는 카테고리는 목차에 노출하지 않는다.
- `README.md`, `stars/all.md`, `stars/recent.md`, `stars/categories/*.md`는 생성 결과다. 표를 직접 고치지 않는다. 최근 목록은 최대 30개이며 분류별 목록은 프로젝트 이름순이다.

## 목록에서 빠진 항목

API 응답이 비었거나 중복 ID가 있으면 갱신을 중단한다. 이전 ID가 사라진 경우에도 곧바로 삭제하지 않는다.
계정과 조회 상태를 확인하고 한 번 더 조회한다. 원인을 모를 때는 Star를 해제했다고 단정하지 않는다.

제외가 맞으면 `sync --apply` 뒤에 `--allow-missing`과 실제로 확인한 숫자 ID를 공백으로 구분해 붙인다. 빠진 ID 전체와 정확히 일치해야 한다.
해당 항목에 메모가 있으면 별도로 보관하고 직접 비우기 전까지 처리를 중단한다. 비공개로 바뀐 자료는 공개 목록에 남기지 않는다.

## 이전 글 다시 보기

개편 직전의 Git 커밋은 `cc17af378c1ab99d55f343dcee684fe4b738d18f`다.
이전 개별 글과 초안, 템플릿은 해당 시점의 파일로 열람할 수 있다. 현재 작업 파일을 바꾸지 않고 확인하는 예시다.

```sh
git ls-tree -r --name-only cc17af378c1ab99d55f343dcee684fe4b738d18f -- repositories
git show cc17af378c1ab99d55f343dcee684fe4b738d18f:repositories/ai-agent/hermes-agent.md
```

관리 스크립트를 수정한 경우 `python3 -B -m unittest discover -s scripts -v`로 네트워크를 사용하지 않는 테스트를 실행한다.

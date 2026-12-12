# Star 목록 관리

[처음으로](../README.md) · [전체 목록](../stars/all.md) · [분류 기준](classification-rules.md)

Star는 관심의 표시다. 직접 써 보거나 추천한 프로젝트만 모은 목록은 아니다.
아래 명령은 저장소 최상위 폴더에서 실행한다. Python 3.9 이상이면 검색·생성·검증에 추가 패키지가 필요 없다.

## 찾기

[전체 목록](../stars/all.md)이나 [용도별 목록](../README.md#용도별로-찾기)에서 브라우저의 찾기 기능을 쓴다.
터미널에서는 `find`로 이름·요약·태그·언어·내 생각을 함께 검색한다.
여러 단어를 입력하면 모두 포함한 항목만 찾는다. 영문 대소문자는 구분하지 않는다.

특정 분류만 보려면 목록 끝에 표시된 `--category`와 [분류 키](classification-rules.md)를 붙인다.
`--thoughts`는 내 생각을 남긴 프로젝트, `--tried`는 직접 써 봤다고 표시한 프로젝트, `--recommended`는 추천 표시를 한 프로젝트만 찾는다.
검색어 없이도 쓸 수 있고, 옵션을 함께 쓰면 모든 조건에 맞는 항목만 나온다.

```sh
python3 scripts/catalog.py find 음성 합성
python3 scripts/catalog.py find --category monitoring 로그 수집
python3 scripts/catalog.py find 브라우저 Python
python3 scripts/catalog.py find --thoughts
python3 scripts/catalog.py find --thoughts --category generation 음성
python3 scripts/catalog.py find --tried
python3 scripts/catalog.py find --recommended
python3 scripts/catalog.py find --tried --recommended
```

## 내 생각 남기기

1. [원본](../data/stars.json)에서 `name`으로 프로젝트를 찾는다. `summary`는 기능 설명이므로 그대로 둔다.
2. 그 항목의 `"note": ""`에 직접 쓴 문장을 넣는다. 어떤 점이 눈에 들어왔는지, 어떤 문제를 풀 때 다시 떠올릴지 짧게 적는다. 남길 말이 없으면 비워 둔다.
3. 아래 명령으로 목록을 다시 만들고 확인한다. 의견만 바꿀 때는 GitHub와 동기화할 필요가 없다.

```sh
python3 scripts/catalog.py build
python3 scripts/catalog.py check --strict
python3 scripts/catalog.py find --thoughts
```

**`note`는 원본 JSON과 목록에 모두 공개된다.** 민감한 정보나 개인 연락처는 적지 않는다.
AI는 사용자가 지정한 프로젝트와 공개할 문장만 반영한다. 감상이나 사용 경험, 추천 이유를 대신 쓰지 않는다.

내용이 있으면 요약 아래에 **내 생각**으로 표시하고, `stars/thoughts.md`에 최근 Star 순으로 모은다.
빈 문자열이나 공백만 있으면 표시하지 않는다. 마지막 의견을 지우고 다시 생성하면 모음 링크와 자동 생성한 모음 문서만 사라진다.

## 직접 써 본 프로젝트와 추천 표시하기

[원본](../data/stars.json)에서 표시할 프로젝트를 찾아 `note`와 같은 위치에 원하는 필드만 추가한다.
마지막 필드 뒤에 새 필드를 붙일 때는 기존 줄 끝에 쉼표를 넣는다.

- `"tried": true` → **직접 써 봄**
- `"recommended": true` → **추천**

사용과 추천은 별개다. 둘 다 선택하면 저장소 이름 아래에 **직접 써 봄 · 추천**으로 표시한다.
`note`가 없어도 표시할 수 있고, 표시만으로는 내 생각 모음에 들어가지 않는다.
필드를 생략하거나 `false`로 두면 표시하지 않는다. 미사용이나 비추천이라는 뜻은 아니다.

두 표시 모두 공개되므로 작성자가 직접 선택한다. 변경 후에는 위와 같이 `build`와 `check --strict`를 실행한다.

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
- `category`, `summary`, `tags`, `note`, `tried`, `recommended`는 이름이나 소유자가 바뀌어도 같은 ID라면 동기화할 때 그대로 유지한다.
- `data/categories.json`: 분류 키와 화면 이름을 정한다. 키 변경 시 해당 항목과 분류 기준도 함께 수정한다. 비어 있는 카테고리는 목차에 노출하지 않는다.
- `README.md`와 `stars/`의 목록은 생성 결과다. 표를 직접 고치지 않는다. 최근 목록은 최대 30개이며 분류별 목록은 프로젝트 이름순이다.

## 목록에서 빠진 항목

API 응답이 비었거나 중복 ID가 있으면 갱신을 중단한다. 이전 ID가 사라진 경우에도 곧바로 삭제하지 않는다.
계정과 조회 상태를 확인하고 한 번 더 조회한다. 원인을 모를 때는 Star를 해제했다고 단정하지 않는다.

제외가 맞으면 `sync --apply` 뒤에 `--allow-missing`과 실제로 확인한 숫자 ID를 공백으로 구분해 붙인다. 빠진 ID 전체와 정확히 일치해야 한다.
빠진 항목에 `note`나 사용·추천 표시가 남아 있으면 `--allow-missing`으로도 제외할 수 없다.
자동 갱신을 멈추고, 작성자가 직접 보관 여부와 처리 방법을 결정한다. 비공개로 바뀐 자료는 공개 목록에 남기지 않는다.

## 스크립트 확인

관리 스크립트를 수정한 경우 `python3 -B -m unittest discover -s scripts -v`로 네트워크를 사용하지 않는 테스트를 실행한다.

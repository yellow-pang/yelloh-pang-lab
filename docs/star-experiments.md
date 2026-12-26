# GitHub Star로 해 보는 72가지 실험

[카탈로그](../README.md) · [조합 실험 7개](#combos) · [분류별 실험](#topics) · [바로 실행할 예제](#pilot) · [실험 기록 양식](#record) · [참고한 글](#reading)

직접 해 보려면 [Mac 실험 목록](mac-labs/README.md)에서 `08-B`, `X1` 같은 실험 코드를 검색하세요.
도구 이름만 기억난다면 [프로젝트별 색인](mac-labs/projects.md)에서 실행 계획과 에이전트 프롬프트를 찾을 수 있습니다.
별자리 지도를 예로 든 [화면 디자인 도구](design-tools.md)와 [3D 장면 제작 도구](threejs-tools.md) 안내에서는 작업에 따라 어떤 프로젝트를 살펴볼지 비교합니다.

“휴대폰 화면을 컴퓨터에 띄우던 게 뭐였지?”

이 카탈로그에서 `휴대폰 화면`으로 찾으면 한 건도 나오지 않는다.
`화면 미러링`으로 바꾸면 scrcpy와 Escrcpy가 나온다.
그렇다면 검색어를 두세 개 더 넣으면 될까? 사용자가 실제로 쓰는 표현을 먼저 모아야 할까?
이 질문은 별도의 검색 서버를 설치하지 않고도 시험해 볼 수 있다.

2026년 12월 20일에는 `6f0cb41`의 공개 Star 438개에서 프로젝트 94개를 골라 분류별 실험 65개를 만들었다.
12월 25일에는 [카탈로그](../data/stars.json)가 472개로 늘었다.
새로 들어온 34개 중 11개를 기존 도구와 엮어 [조합 실험 7개](#combos)를 추가했다.
두 묶음에 등장하는 프로젝트는 중복을 빼고 105개다.

**직접 실행한 것은 예비 실험 A~E의 로컬 계산이다.**
나머지 72개는 직접 검증해 볼 제안이다. Star한 이유나 사용 후기, 추천 표시가 아니다.
프로젝트 이름을 누르면 해당 저장소의 원문을 볼 수 있다. 번호가 붙은 글은 실험 방법을 고를 때 참고한 자료다.

## 하나만 골라 시작한다면

첫 실험으로는 [A. 빈 검색을 살리는 별칭](#pilot-a)을 권한다.
이미 놓친 표현이 있고, 원본을 건드리지 않고도 결과를 바꿔 볼 수 있다.
지난주에 찾고 싶었던 도구 하나를 떠올리고, **이름을 확인하기 전에** 그때 썼을 법한 말을 적는다.
우선 그 한 문장으로 시작한다.

| 해 보고 싶은 일 | 첫 결과물 | 그다음에 할 일 | 멈춰도 되는 지점 |
| --- | --- | --- | --- |
| 이름 없이도 Star 다시 찾기 | [A](#pilot-a)에서 놓친 질문표 | [08-C](#lab-08-c) 재검색 버튼 → [04-D](#lab-04-d) 문서 검색 → [11-C](#lab-11-c) 글자와 의미 비교 | 새 질문도 별칭만으로 풀리면 서버를 추가하지 않는다. |
| 검색 실패를 줄인 20초 사용법 만들기 | [17-A](#lab-17-a) 무음 화면 녹화 | [06-C](#lab-06-c) 장면별 내레이션 → [17-B](#lab-17-b) 기기별 재생 | 무음으로 한 번에 따라 하면 내레이션은 선택이다. |
| 로컬 AI가 자료를 제대로 읽는지 확인하기 | [05-A](#lab-05-a) 내 기기의 측정표 | [05-B](#lab-05-b) 가운데 숨은 예외 → [04-A](#lab-04-a) 근거 쪽수 → [01-A](#lab-01-a) 검토 역할 | 근거를 정확히 찾지 못하면 역할을 더 나누기 전에 입력을 고친다. |
| 이름이 바뀌어도 내 기록을 지키기 | [B](#pilot-b) 실제로 이름이 바뀐 두 행 | [02-A](#lab-02-a) 명세 → [14-A](#lab-14-a) 중복 검사 → [11-A](#lab-11-a) 저장 방식 대조 | 로컬 비교만으로 충분하면 검색 엔진은 필요 없다. |
| 검색이 느린 날의 원인 찾기 | [07-B](#lab-07-b) 브라우저 요청 기록 | [13-C](#lab-13-c) 오류 구분 → [13-B](#lab-13-b) 느린 요청 → [10-C](#lab-10-c) 전송 지연 | 어느 구간에서 기다리는지 재현하면 그 구간만 고친다. |
| 예측 모델을 써야 할지 판단하기 | [C](#pilot-c) 세 기준의 오차표 | [18-A](#lab-18-a) 같은 날짜로 모델 대조 → [20-A](#lab-20-a) 반례 카드 | 사용하려는 날에 이득이 없으면 모델을 운영하지 않는다. |

<a id="combos"></a>

## 새 Star로 이어 보는 실험 7개

처음이라면 [D에서 이름이 같은 저장소 두 개](#pilot-d)를 찾아 [X7](#lab-x7)의 연습 화면에 올려 보자.
`go`라는 글자만 보고는 어느 쪽을 저장해야 할지 알 수 없다.
같은 입력으로 [X4](#lab-x4)에서는 에이전트가 언제 되물어야 할지, [X6](#lab-x6)에서는 두 사람의 보관함이 뒤섞이지 않는지 확인할 수 있다.

| 만들고 싶은 결과 | 함께 쓸 프로젝트 | 먼저 볼 실험 |
| --- | --- | --- |
| [X1. 코드와 그림이 살아 있는 블로그 글](#lab-x1) | MarkItDown · Hugo · Umami | [16-B 문서 변환](#lab-16-b) |
| [X2. 돌려 보며 확인하는 3D 머리 모형](#lab-x2) | GNM · Three.js | [18-B 좌표 확인](#lab-18-b) |
| [X3. 한 장면만 바꿀 수 있는 15초 소개 영상](#lab-x3) | Cinetic · ComfyUI · HyperFrames | [06-D 콘티](#lab-06-d) |
| [X4. 헷갈릴 때 되묻는 검색 도우미](#lab-x4) | Harness² · Knolo · MLflow | [D 중복 이름](#pilot-d) |
| [X5. 다음 날 분류할 양을 예상하는 비교표](#lab-x5) | XGBoost · TimesFM · MLflow | [E 다음 6일](#pilot-e) |
| [X6. 두 앱에서 쓰는 개인 보관함](#lab-x6) | Keycloak · FastAPI · MongoDB | [15-C 역할 구분](#lab-15-c) |
| [X7. 같은 이름의 두 항목을 구별하는 자동화](#lab-x7) | NOCA · browser-use · agent-browser | [07-A 저장 확인](#lab-07-a) |

각 조합은 독립적으로 시작할 수 있다. 표의 앞 실험을 모두 끝낼 필요는 없다.
프로젝트 이름 대신 아래에 적힌 파일과 판정 기준부터 정하면 어디까지 직접 만들어야 하는지 가늠하기 쉽다.

<a id="topics"></a>

## 분류별 실험 찾기

Star 수는 2026년 12월 25일 기준이다. 오른쪽 실험 수에는 [조합 실험](#combos)을 중복해서 세지 않았다.

| 분류 | 전체 Star | 분류별 실험 | 여기서 생각해 볼 문제 |
| --- | ---: | ---: | --- |
| [01 AI 에이전트·개인 비서](#cat-01) | 31 | 3 | 답변보다 반례가 필요한 순간 |
| [02 AI 코딩·코드 리뷰](#cat-02) | 28 | 4 | 고치기 전에 무엇을 알려 줄까 |
| [03 Skills·MCP·플러그인](#cat-03) | 73 | 4 | 스킬을 늘렸는데 결과가 나아졌을까 |
| [04 지식 검색·RAG·에이전트 기억](#cat-04) | 18 | 4 | 정답이 있는데 못 찾는 이유 |
| [05 AI 모델·로컬 추론](#cat-05) | 22 | 3 | 내 컴퓨터에서 돌아간다는 말의 기준 |
| [06 이미지·영상·음성 생성](#cat-06) | 11 | 4 | 생성 버튼을 누른 뒤 어디까지 완성할까 |
| [07 브라우저·작업 자동화](#cat-07) | 18 | 3 | 브라우저가 성공이라고 말할 때 |
| [08 프론트엔드·UI](#cat-08) | 14 | 3 | 찾다가 되돌아와도 길을 잃지 않는 화면 |
| [09 디자인·그래픽·3D](#cat-09) | 12 | 3 | 그림만 보고 이해할 수 있을까 |
| [10 백엔드·API](#cat-10) | 21 | 4 | 한 번 눌렀는데 왜 두 건이 생길까 |
| [11 데이터베이스·검색 엔진](#cat-11) | 8 | 3 | 검색 결과를 믿기 전에 |
| [12 인프라·배포](#cat-12) | 19 | 3 | 다시 만들거나 되돌릴 수 있는 배포 |
| [13 모니터링·로그](#cat-13) | 5 | 3 | 서버는 멀쩡한데 사용자는 포기한 이유 |
| [14 개발 도구·테스트](#cat-14) | 43 | 3 | 깨져야 할 때 깨지는 테스트 |
| [15 보안·개인정보](#cat-15) | 23 | 3 | 필요한 권한만 남기기 |
| [16 생산성·협업·문서](#cat-16) | 30 | 3 | 메모를 남기는 날보다 다시 찾는 날 |
| [17 미디어 편집·유틸리티](#cat-17) | 19 | 3 | 내보낸 영상이 다른 화면에서도 읽힐까 |
| [18 데이터 분석·머신러닝](#cat-18) | 17 | 3 | 예측과 영상 분석에 비교 기준 만들기 |
| [19 운영체제·하드웨어·시스템](#cat-19) | 17 | 3 | 휴대전화와 컴퓨터 사이에서 잃어버리는 것 |
| [20 학습·참고 자료](#cat-20) | 43 | 3 | 읽은 내용을 다음에 써먹는 방법 |

## 연결 방식과 준비할 것

- **지원**: 공식 자료에서 확인한 연동이나 기반 관계가 있다. 현재 기기에서 조합 전체가 실행된다는 보장은 아니다.
- **수동**: 문장, 그림, 파일을 사람이 옮긴다. 별도 연동을 가정하지 않는다.
- **대조**: 같은 입력을 두 도구에서 따로 실행한다. 둘을 설치만 하면 서로 연결된다는 뜻이 아니다.
- **직접 연결**: 형식을 맞추는 코드, 서버 설정 또는 데이터 전달 과정을 직접 만들어야 한다.

각 항목의 준비물은 이미 사용할 수 있는 환경을 전제로 적었다.
모델·API 비용, GPU 메모리, 사용할 파일의 권한과 재배포 조건을 먼저 확인한다.
개인 자료를 외부로 전송하지 않는다. 외부 스킬과 확장 기능은 내용을 검토하기 전에 실행하지 않는다.
연습에는 공개 자료의 사본이나 직접 만든 가상 데이터만 쓴다. 결과 파일명은 제안이며 원본 카탈로그와 별도 폴더에 둔다.

처음에는 **나머지를 고정하고 조건 하나만** 바꾼다.
두 도구에서 모델이나 설정까지 달라졌다면 ‘이 구성에서 본 차이’로만 기록한다.
속도를 재면 첫 실행과 반복 실행을 나누고, 실패한 시도도 남긴다. 모델의 답은 정답을 보기 전에 저장한다.

<a id="pilot"></a>

## 이 저장소에서 바로 실행하는 예비 실험

저장소 최상위 폴더에서 아래 명령을 각각 실행한다. Python 3 표준 라이브러리와 Git만 쓴다.

[A 검색어](#pilot-a) · [B 이름 변경](#pilot-b) · [C 기존 28일](#pilot-c) · [D 같은 이름](#pilot-d) · [E 다음 6일](#pilot-e)

A와 C의 표는 `6f0cb41`의 438개, D와 E는 12월 25일의 472개를 기준으로 삼았다.
이 네 명령은 현재 파일을 읽으므로 이후 실행 결과는 달라질 수 있다. B는 지정한 두 커밋이 로컬에 있어야 한다.
예제는 원본 파일을 바꾸지 않고, GitHub나 외부 모델을 호출하지 않는다.

<a id="pilot-a"></a>

### A. 검색 결과가 없을 때만 다른 표현을 제안하면?

[`find`](../scripts/catalog.py)는 입력한 단어가 모두 들어간 항목을 찾는다.
아래에서는 결과가 비었을 때만, 미리 적은 다른 표현을 한 번 시도했다.
오른쪽은 자동으로 정답을 알아낸 결과가 아니다. **정한 규칙대로 다시 찾아본 결과**다.

| 처음 쓴 말 | 원래 결과 | 대체 표현과 그 결과 |
| --- | --- | --- |
| 휴대폰 화면 | 0건 | 화면 미러링 → scrcpy, Escrcpy |
| 접속 통계 | 0건 | 방문 통계 → umami |
| 색인 가정 | 0건 | 가상 인덱스 → hypopg |
| 지구본 | gods-eye-view | 재시도 안 함. 행성을 만들고 싶었다면 다른 답이 필요하다. |
| 로그 수집 / 락 경합 | 각각 loki / pg-lock-tracer | 그대로 유지 |
| 화면 미러링 로그 | 0건 | 바꿀 규칙이 없으므로 그대로 0건 |

```sh
python3 -B - <<'PY'
from scripts.catalog import find
import json
rows = json.load(open("data/stars.json", encoding="utf-8"))["stars"]
alias = {"휴대폰 화면": "화면 미러링", "접속 통계": "방문 통계", "색인 가정": "가상 인덱스"}
for q in [*alias, "지구본", "로그 수집", "락 경합", "화면 미러링 로그"]:
    hits = find(rows, q.split())
    retry = alias.get(q) if not hits else None
    extra = find(rows, retry.split()) if retry else []
    print(q, [r["name"] for r in hits], "→", [r["name"] for r in extra])
PY
```

**다음 판단.** `지구본`에 결과가 하나 있다는 사실은 의도를 맞혔다는 뜻이 아니다.
지구를 관찰하려는지, 가상의 행성을 만들려는지 묻는 선택지를 넣어 보자.
반대로 긴 검색어를 마음대로 줄여서 결과를 채우지는 않는다.
별칭을 만들 때 본 세 질문은 평가에서 빼고 [04-D](#lab-04-d)에서 새 질문으로 비교한다.

<a id="pilot-b"></a>

### B. 추가 25개와 누락 2개가 왜 추가 23개와 누락 0개로 바뀔까?

같은 두 시점의 목록을 비교했다. 이름 기준으로는 추가 25개와 누락 2개, ID 기준으로는 추가 23개와 누락 0개다.
차이를 만든 것은 다음 두 항목이다.

| 저장소 ID | 이전 이름 | 다음 이름 |
| --- | --- | --- |
| `1084853233` | `VoltAgent/awesome-agent-skills` | `VoltAgent/claude-code-skills` |
| `1332461149` | `nightly-labs/openbot` | `openbot-hub/openbot` |

```sh
python3 -B - <<'PY'
import json, subprocess

def snapshot(commit):
    data = subprocess.check_output(["git", "show", f"{commit}:data/stars.json"])
    return {r["id"]: r["name"] for r in json.loads(data)["stars"]}

a, b = snapshot("5dbbe2a"), snapshot("6f0cb41")
for key, x, y in [("name", set(a.values()), set(b.values())), ("id", set(a), set(b))]:
    print(key, "추가", len(y-x), "누락", len(x-y))
for i in sorted(a.keys() & b.keys()):
    if a[i] != b[i]:
        print(i, a[i], "→", b[i])
PY
```

**다음 판단.** 이름을 저장 키로 쓰면 두 건의 연속성이 끊긴다.
[02-A](#lab-02-a)에서는 이 자료를 입력으로 쓰되 정답을 숨긴다.
[14-A](#lab-14-a)에서는 실제 기록을 편집하지 말고 가상 표시가 있는 연습 행을 하나 더 만든다.

<a id="pilot-c"></a>

### C. 매일 0개라고 답하는 편이 더 정확하다면?

2026년 11월 21일~12월 18일의 28일을 한국 시간으로 나눴다.
현재 목록에 남은 Star를 누른 날짜 기준이며, 그 사이 해제된 기록까지 복원한 통계가 아니다.
예측과 관측의 차이에서 부호를 떼고 평균을 냈다. 값이 작을수록 하루에 틀린 개수가 적다.

| 다음 날 예상값 | 전체 28일 평균 절대 오차 | 실제로 Star가 있던 16일의 오차 |
| --- | ---: | ---: |
| 매일 0개 | 2.43 | 4.25 |
| 전날과 같은 개수 | 2.64 | 3.81 |
| 지난주 같은 요일의 개수 | 2.50 | 2.62 |

```sh
python3 -B - <<'PY'
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
kst = timezone(timedelta(hours=9))
s = json.load(open("data/stars.json", encoding="utf-8"))["stars"]
daily = Counter(datetime.fromisoformat(r["starred_at"].replace("Z", "+00:00")).astimezone(kst).date() for r in s)
end = datetime.fromisoformat("2026-12-18").date()
for lead in (0, 1, 7):
    days = [end - timedelta(days=j) for j in range(27, -1, -1)]
    errors = [abs(daily[d] - (daily[d-timedelta(days=lead)] if lead else 0)) for d in days]
    active = [e for d, e in zip(days, errors) if daily[d] > 0]
    print(lead, len(days), round(sum(errors)/len(days), 2), len(active), round(sum(active)/len(active), 2))
PY
```

**다음 판단.** 전체 오차가 가장 작았던 0개 예측은 정작 활동한 날에는 가장 많이 틀렸다.
오른쪽 열은 결과를 본 뒤 원인을 살피는 용도다. 예측할 때 내일 활동할지는 미리 알 수 없다.
분류할 자료가 유난히 많은 날을 알고 싶다면, [18-A](#lab-18-a) 전에 ‘몇 개 이상을 바쁜 날로 볼지’부터 기록한다.
이 표에는 TimesFM을 실행한 수치가 없다.

<a id="pilot-d"></a>

### D. `go`를 저장하면 어느 쪽이 남을까?

소유자를 뺀 저장소 이름을 대소문자 구분 없이 묶었다.
2026년 12월 25일의 472개 중 **이름 7개가 겹쳤고, 해당 저장소는 22개**였다.
이름마다 한 행만 남기는 방식으로 저장하면 15개가 빠진다. 실제 카탈로그에서는 지우지 않았다.

```sh
python3 -B - <<'PY'
from collections import defaultdict
import json
rows = json.load(open("data/stars.json", encoding="utf-8"))["stars"]
by_name = defaultdict(list)
for row in rows:
    short = row["name"].split("/", 1)[1].casefold()
    by_name[short].append((row["name"], row["id"]))
clashes = {k: v for k, v in by_name.items() if len(v) > 1}
print("겹치는 이름", len(clashes), "관련 저장소", sum(map(len, clashes.values())))
print("짧은 이름을 키로 쓰면 잃는 행", len(rows) - len(by_name))
for name, repo_id in sorted(clashes.get("go", [])):
    print(name, repo_id)
PY
```

| 사용자가 한 말 | 기대하는 행동 | 저장소 ID |
| --- | --- | --- |
| Go 언어의 컴파일러가 있는 쪽 | `golang/go` 선택 | `23096959` |
| 웹 요청 경로를 정하는 풀스택 프레임워크 | `laravel/go` 선택 | `1452032226` |
| go를 보관해 줘 | 두 용도 중 어느 쪽인지 묻고 저장은 보류 | 없음 |

이 세 문장은 직접 만든 시험 입력이다. 위 명령으로 확인한 것은 짧은 이름이 같아도 ID는 다르다는 사실이다.
[X4](#lab-x4)에서는 질문을, [X6](#lab-x6)에서는 ID를, [X7](#lab-x7)에서는 최종 저장 상태를 재사용한다.

<a id="pilot-e"></a>

### E. 지난 28일의 결론이 다음 6일에도 맞을까?

[C](#pilot-c)의 비교 방식을 그대로 두고, 한국 시간 2026년 12월 19일부터 24일까지만 따로 계산했다.
이 기간에 Star를 누르고 이번 목록에 남아 있는 수는 날짜순으로 **0, 0, 10, 4, 8, 12개**다.
하루 앞을 계산할 때마다 그 전날까지의 관측값을 사용했다. 6일 치를 한 번에 예측한 값은 아니다.

| 기준 | 날짜순 예상 개수 | 평균 절대 오차 | 하루 최대 오차 |
| --- | --- | ---: | ---: |
| 매일 0개 | 0, 0, 0, 0, 0, 0 | 5.67 | 12 |
| 전날과 같은 개수 | 2, 0, 0, 10, 4, 8 | 4.33 | 10 |
| 지난주 같은 요일의 개수 | 1, 0, 7, 4, 0, 9 | 2.50 | 8 |

```sh
python3 -B - <<'PY'
from collections import Counter
from datetime import date, datetime, timedelta, timezone
import json
rows = json.load(open("data/stars.json", encoding="utf-8"))["stars"]
kst = timezone(timedelta(hours=9))
counts = Counter(datetime.fromisoformat(r["starred_at"].replace("Z", "+00:00"))
                 .astimezone(kst).date() for r in rows)
days = [date(2026, 12, 19) + timedelta(days=i) for i in range(6)]
print("실제", [counts[d] for d in days])
for shift in (0, 1, 7):
    preds = [counts[d - timedelta(days=shift)] if shift else 0 for d in days]
    errors = [abs(counts[d] - p) for d, p in zip(days, preds)]
    print(shift, preds, f"{sum(errors) / len(days):.2f}", max(errors))
PY
```

앞선 28일에는 매일 0개라고 했을 때 전체 오차가 가장 작았다. 이번 6일에는 지난주 같은 요일을 쓰는 편이 나았다.
다만 12월 23일에는 이 방식도 0개로 예상해 8개를 놓쳤다.
[X5](#lab-x5)에서 모델을 추가할 때는 평균 외에 가장 많이 놓친 날도 본다. 이 표는 두 모델의 성능표가 아니다.

<a id="cat-01"></a>

## 01. AI 에이전트·개인 비서

[이 분류의 Star 31개](../stars/categories/agent.md) · [분류 목록](#topics) · [기록 양식](#record)

여러 조사 에이전트를 운영한 개발자들은 병렬 탐색의 이점과 토큰 비용을 함께 기록했다.[1] 여기서는 답변 길이 대신 사람이 원문을 다시 열어야 했던 횟수를 센다.

<a id="lab-01-a"></a>

### 01-A. 검색 결과가 없을 때 다른 말을 제안해도 될까?

[open-webui/open-webui](https://github.com/open-webui/open-webui) + [MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI)

**대조** · 준비: 모델 1개와 두 실행 환경

Open WebUI는 한 번에 답하고, PraisonAI는 검색어를 고르는 역할과 엉뚱한 후보를 빼는 역할로 나눈다.

1. 예비 실험 A의 질문과 후보 이름·요약만 `cases.md`에 옮긴다.
   정답은 감추고 한 대화에 질문마다 후보 두 개까지, 없으면 없다고 답하게 한다.
2. 같은 자료를 두 역할에 차례로 준다.
   검토자는 원문에서 근거 한 줄을 찾지 못하면 후보를 지운다.
   모델과 전체 출력 한도는 맞춘다.

**남길 것** · `picks.csv`에 질문별 정답 포함, 틀린 후보, 호출 수를 적는다.
‘지구본’처럼 뜻이 갈리면 확인 질문도 별도 표시한다.

**생각해 볼 점** · 두 번째 역할이 잘못된 후보를 걸렀나, 정답까지 지웠나?
차이가 없다면 한 번만 물어도 된다.

<a id="lab-01-b"></a>

### 01-B. 조사 노트 한 장을 읽고 내일도 설명할 수 있을까?

[bytedance/deer-flow](https://github.com/bytedance/deer-flow) + [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor)

**수동** · 준비: 공개 문서 2개와 모델

DeerFlow로 서로 다른 자료에서 조사한 메모를 만들고 DeepTutor로 그 메모의 빈틈을 묻는다.

1. 가상 인덱스와 실제 인덱스의 차이를 HypoPG의 README와 PostgreSQL 실행 계획 문서로 조사한다.
   원문 문단과 연결한 `index.md` 한 장만 남기고, 문장을 직접 대조한다.
2. 그 노트를 학습 자료로 제공해 ‘무엇을 측정할 수 없는가’ 등 응용 문제 세 개를 만든다.
   다음 날 자료 없이 풀고 원문을 보고 채점한다.

**남길 것** · `quiz.md`에 틀린 답마다 원문 근거를 단다.
원문에도 답이 없는 문제는 학습자의 오답이 아니라 출제 오류로 분리한다.

**생각해 볼 점** · 개념을 몰랐나, 조사 단계에서 중요한 단서가 사라졌나?
후자면 문제 수를 늘리지 말고 노트를 고친다.

<a id="lab-01-c"></a>

### 01-C. 초안과 근거를 분리하면 검토가 쉬워질까?

[MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI) + [open-webui/open-webui](https://github.com/open-webui/open-webui)

**수동** · 준비: 공개 설명문 4개

PraisonAI가 자료별로 기능과 한계를 뽑고 Open WebUI의 새 대화에서 한 문장씩 대조한다.

1. 네 설명문을 한 번에 읽혀 ‘오프라인 사용 가능 여부’ 표를 만든다.
   설치 때만 연결이 필요한 경우와 실행 중 연결을 구분한다.
2. 이번에는 자료별로 `주장 / 근거 / 모름`을 먼저 적게 한다.
   표와 원문을 새 대화에 넘기고 근거가 없는 칸을 비운다.

**남길 것** · `offline.md`에 근거가 있는 칸 수와 사람이 고친 칸 수를 남긴다.
‘언급 없음’을 ‘불가’로 바꾼 칸은 오답이다.

**생각해 볼 점** · 검토자가 결론을 먼저 봐서 원문의 반례를 놓친다면, 다음에는 근거만 먼저 보여 주면 어떨까?

<a id="cat-02"></a>

## 02. AI 코딩·코드 리뷰

[이 분류의 Star 28개](../stars/categories/coding.md) · [분류 목록](#topics) · [기록 양식](#record)

Simon Willison은 코딩 도구에 맥락을 직접 주고, 작성된 코드는 사람이 실행해 확인하는 과정을 설명한다.[2] 아래 실험은 이 저장소가 아닌 일회용 복사본에서 한다.
커밋과 네트워크 접근은 허용하지 않는다.

<a id="lab-02-a"></a>

### 02-A. 저장소 이름이 바뀌어도 같은 Star로 셀까?

[Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) + [openai/codex](https://github.com/openai/codex)

**수동** · 준비: 작은 JSON 비교 함수와 모델

OpenSpec으로 변경 규칙을 적고 Codex가 별도 폴더에 비교 함수를 만든다.

1. 예비 실험 B에 있는 두 시점의 목록에서 `id`, `name`만 준 뒤 ‘새로 들어오고 빠진 프로젝트를 찾아줘’라고 맡긴다.
   예비 실험 B의 실측 정답은 주지 않는다.
2. 깨끗한 복사본에서 `같은 ID의 이름 변경은 이동, 같은 이름이라도 다른 ID면 별개`라는 명세를 추가해 다시 만든다.
   두 번째 조건은 가상 행으로 별도 검사한다.

**남길 것** · `changes.json`에서 신규 23·누락 0·이름 변경 2를 확인한다.
빈 입력도 정상 삭제로 처리하지 않아야 한다.

**생각해 볼 점** · 실수의 원인이 모델이었나, ‘같은 프로젝트’라는 말에 기준이 없었나?

<a id="lab-02-b"></a>

### 02-B. 검색 필드를 바꾸면 어디까지 고쳐야 할까?

[abhigyanpatwari/GitNexus](https://github.com/abhigyanpatwari/GitNexus) + [anomalyco/opencode](https://github.com/anomalyco/opencode)

**수동** · 준비: 호출 관계가 있는 예제 앱

GitNexus가 찾아낸 호출 관계를 OpenCode의 수정 계획과 대조한다.

1. 예제에 웹 검색, CLI 검색, 내보내기 세 경로를 둔다.
   요약에만 있는 단어를 준비하고 에이전트에게 수정할 파일만 먼저 적게 한다.
2. 그래프에서 검색 함수의 호출자를 찾아 `impact.md`로 넘긴다.
   요약을 검색 대상에서 빼고 세 경로를 직접 실행한다.
   내보내기에는 요약이 남아야 한다.

**남길 것** · `impact.csv`에 예상 영향과 실제로 달라진 경로를 나란히 적는다.
그래프에 없던 동적 호출도 기록한다.

**생각해 볼 점** · 호출 관계가 곧 수정 범위인가?
호출하지만 동작을 그대로 둬야 했던 곳을 짚어 본다.

<a id="lab-02-c"></a>

### 02-C. 긴 계획을 읽기보다 한 줄에 이의를 달면 어떨까?

[Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) + [backnotprop/plannotator](https://github.com/backnotprop/plannotator) + [openai/codex](https://github.com/openai/codex)

**수동** · 준비: 명세 Markdown과 검토 화면

OpenSpec의 요구사항을 Plannotator에서 검토하고 확정한 문장만 Codex에 건넨다.

1. ‘직접 사용과 추천을 표시한다’는 명세로 미리보기 함수를 만들게 한다.
   표시 없음, 각각 하나, 둘 다인 입력을 준비한다.
2. ‘둘은 독립이며 표시가 없다고 반대 뜻은 아니다’라는 주석을 해당 줄에 달고 명세에 반영한 뒤 새 복사본에서 같은 작업을 시킨다.

**남길 것** · `marks.md`에 네 조합의 출력과 수정 요청 횟수를 적는다.
주석이 최종 명세에 빠졌다면 구현 전에 멈춘다.

**생각해 볼 점** · 주석 자체가 유용했나, 반례를 주석에 쓰는 과정이 유용했나?

<a id="lab-02-d"></a>

### 02-D. 같은 도구에 두 번 맡기는 대신 다른 도구로 검토할까?

[openai/codex](https://github.com/openai/codex) + [anomalyco/opencode](https://github.com/anomalyco/opencode)

**대조** · 준비: 같은 예제의 복사본 2개

Codex의 패치와 자체 검토를 남기고 OpenCode에는 같은 패치와 요구사항만 보여 준다.

1. 날짜를 한국 시간으로 묶는 함수의 변경본에 UTC 자정 근처와 한국 자정 근처의 입력을 둔다.
   작성자에게 반례를 요청한다.
2. 다른 검토자에게 기존 답을 감추고 같은 시간 한도로 실패하는 입력만 요청한다.
   각 반례를 원본과 변경본 양쪽에서 실행한다.

**남길 것** · `counterexamples.json`에는 실제로 재현되는 사례와 예상 날짜만 남긴다.
모델이 다르면 도구 효과로 단정하지 않는다.

**생각해 볼 점** · 추가 검토가 새 경계값을 찾았나, 같은 설명을 되풀이했나?

<a id="cat-03"></a>

## 03. Skills·MCP·플러그인

[이 분류의 Star 73개](../stars/categories/skills.md) · [분류 목록](#topics) · [기록 양식](#record)

스킬 설계 글은 먼저 짧은 설명을 보고 필요할 때 본문을 읽는 방식을 소개한다.[3] 어떤 스킬을 고를지와 그 스킬이 일을 잘하는지는 따로 확인한다.
설치 전에 지침과 실행 파일부터 읽는다.

<a id="lab-03-a"></a>

### 03-A. 복잡한 동기화 과정을 세 장으로 설명하기

[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) + [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides)

**수동** · 준비: HTML을 열 브라우저와 코딩 도구

diagram-design은 흐름도 한 장, frontend-slides는 같은 내용을 넘겨 보는 발표 자료로 만든다.

1. `조회 → 누락 확인 → 분류 → 생성`에 ‘누락 시 중단’ 갈래를 추가한 `flow.md`를 작성한다.
   먼저 문장만 세 장으로 나눈다.
2. 흐름도의 SVG를 복사하거나 화면을 그림으로 저장해 두 번째 장에 넣는다.
   360px 너비에서 범례와 갈래가 남는지 확인한다.

**남길 것** · `deck.html`을 다시 열고 처음 보는 사람이 ‘어느 때 멈춰야 하나’를 틀리지 않고 짚는지 본다.
가로 스크롤도 기록한다.

**생각해 볼 점** · 그림이 순서를 보여 줬나, 글보다 더 작게 읽어야 할 상자만 늘렸나?

<a id="lab-03-b"></a>

### 03-B. 자동 점검이 깨끗하면 손으로도 쓸 수 있을까?

[zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) + [pbakaus/impeccable](https://github.com/pbakaus/impeccable)

**수동** · 준비: 브라우저와 키보드

frontend-slides로 짧은 발표를 만들고 Impeccable의 화면 점검 의견 중 하나만 반영한다.

1. 링크 두 개와 긴 코드 한 줄이 있는 세 장을 만든다.
   키보드만으로 마지막 장의 링크에 갔다가 돌아오는 과정을 녹화한다.
2. 점검에서 발견한 초점 표시나 넘침 문제 하나만 고친다.
   같은 너비와 확대율에서 같은 경로를 반복한다.

**남길 것** · `before.html`, `after.html`과 키 입력 순서를 남긴다.
마지막 링크가 보이고 역방향 이동도 되면 해당 수정은 유지한다.

**생각해 볼 점** · 보기에는 깔끔해졌는데 조작 횟수는 늘지 않았나?

<a id="lab-03-c"></a>

### 03-C. 중복으로 보이는 지침을 빼도 노트가 열릴까?

[obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) + [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator)

**수동** · 준비: 복사한 스킬 파일과 빈 연습 노트

SkillEvaluator로 노트 작성 지침을 살피고 obsidian-skills의 Markdown 규칙을 기준으로 결과를 확인한다.

1. 원본을 바꾸지 말고 복사본에서 정적 검사와 수동 중복 표시를 한다.
   중복 분석 기능은 별도 모델이 필요할 수 있다.
2. 반복처럼 보이는 예시 한 개만 뺀 사본을 만든다.
   각각으로 속성, 공백 있는 파일명 링크, 인용 블록을 가진 같은 노트를 만든다.

**남길 것** · `note-a.md`, `note-b.md`를 실제로 열어 이동과 표시를 확인한다.
두 파일의 링크가 같은 대상을 열어야 한다.

**생각해 볼 점** · 반복 문장은 불필요했나, 읽는 사람이 놓치기 쉬운 예외를 보여 줬나?

<a id="lab-03-d"></a>

### 03-D. 영문 설명을 짧게 고치면 주의사항도 사라질까?

[blader/humanizer](https://github.com/blader/humanizer) + [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides)

**수동** · 준비: 직접 쓴 영문 문단 한 개

영문용 Humanizer로 문단을 편집하고 frontend-slides에서 원문과 수정본을 같은 틀에 넣는다.

1. 직접 측정한 수치, 실행 환경, 아직 확인하지 못한 조건을 한 문단에 넣고 세 항목을 따로 적는다.
2. 다듬은 문단을 같은 글꼴과 폭으로 표시한다.
   제목을 가리고 각 화면을 읽은 뒤 세 조건을 다시 적어 본다.

**남길 것** · `copy-review.md`에 누락된 조건과 줄 수를 남긴다.
한 줄 줄여도 ‘이 환경에서만’이 빠지면 원문을 유지한다.

**생각해 볼 점** · 문장을 잘라야 하나, 한 화면에 담아야 할 주장을 줄여야 하나?

<a id="cat-04"></a>

## 04. 지식 검색·RAG·에이전트 기억

[이 분류의 Star 18개](../stars/categories/memory.md) · [분류 목록](#topics) · [기록 양식](#record)

검색한 문서를 답변 재료로 쓰는 방식을 RAG라고 한다.
문단에 출처 맥락을 덧붙인 검색 실험에서 아이디어를 빌렸다.[4] 검색 목록에 정답이 있었는지부터 확인한 뒤 답변을 읽는다.

<a id="lab-04-a"></a>

### 04-A. ‘지원한다’는 문장에서 주어가 사라진다면

[VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) + [infiniflow/ragflow](https://github.com/infiniflow/ragflow)

**대조** · 준비: 목차가 있는 PDF와 색인 환경 두 개

PageIndex는 목차를 따라가고 RAGFlow에서는 문단별 검색 결과를 살핀다.

1. 직접 만든 6쪽 PDF에서 두 도구의 이름은 절 제목에만 쓰고, 본문 한쪽에는 ‘지원한다’, 다른 쪽에는 ‘지원하지 않는다’고 쓴다.
   정답 쪽수를 적어 둔다.
2. 같은 질문을 양쪽에 던진 다음 각 문단 앞에 도구 이름과 절 제목을 붙인 두 번째 PDF로 반복한다.
   도구별 전후를 먼저 비교한다.

**남길 것** · `pages.csv`에 근거 쪽수, 실제 인용 쪽수, 답을 분리한다.
인용 쪽이 틀리면 문장이 맞아도 재검토한다.

**생각해 볼 점** · 검색기를 갈아야 할까, 문서를 잘라도 주어가 남도록 쓰면 될까?

<a id="lab-04-b"></a>

### 04-B. 지난주 계획과 오늘 결정을 구별할까?

[getzep/graphiti](https://github.com/getzep/graphiti) + [hindsightai/hindsight](https://github.com/hindsightai/hindsight)

**대조** · 준비: 독립된 기억 저장소와 모델

Graphiti의 시간 정보와 Hindsight에서 회상한 기록을 같은 사건표에 맞춰 본다.

1. 가상 독서 모임의 ‘월요일 7시로 제안 → 화요일 8시로 확정 → 장소만 변경’을 각기 다른 날짜와 함께 넣는다.
2. 두 환경에서 ‘첫 제안’, ‘지금 시각과 장소’, ‘정해지지 않은 회비’를 묻는다.
   새 공간에는 입력 순서만 뒤집고 날짜는 유지한다.

**남길 것** · `timeline.md`에 근거 날짜를 붙인다.
회비는 미정이고, 마지막 장소 변경이 확정 시각까지 바꾸지 않아야 한다.

**생각해 볼 점** · 최신에 입력한 기록과 사건이 일어난 시각 중 무엇을 따르는가?

<a id="lab-04-c"></a>

### 04-C. 코드와 설명서가 다를 때 어디를 먼저 보여 줄까?

[Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) + [infiniflow/ragflow](https://github.com/infiniflow/ragflow)

**대조** · 준비: 작은 공개 예제와 문서 검색 환경

Graphify로 문서와 코드의 관계를 찾고 RAGFlow로 설명서 문단을 찾는다.

1. 작은 검색 함수의 기본 제한을 10으로 두고 안내문에만 20이라고 적는다.
   실행 결과를 `actual.txt`로 먼저 저장한다.
2. 함수를 텍스트로도 내보내 양쪽이 같은 자료를 보게 한다.
   ‘기본 몇 건인가’와 ‘어느 파일을 고쳐야 하나’를 따로 묻는다.

**남길 것** · `evidence.md`에 두 숫자의 파일 위치와 실제 반환 수를 붙인다.
모순을 함께 보여 주는지 확인한다.

**생각해 볼 점** · 검색 결과를 한 문장으로 합치는 순간, 사용자가 알아야 할 충돌이 사라지지 않았나?

<a id="lab-04-d"></a>

### 04-D. 표현만 바꾼 질문이 안 잡히면 벡터 검색이 필요할까?

[infiniflow/ragflow](https://github.com/infiniflow/ragflow) + [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex)

**대조** · 준비: 카탈로그 발췌 PDF와 질문지

RAGFlow와 PageIndex에 같은 용도별 안내서를 주고 기존 `find` 검색과 비교한다.

1. 예비 실험 A의 실패 사례 세 개는 연습용이다.
   별도로 열 개의 프로젝트를 골라 이름과 태그를 쓰지 않은 질문 열 개를 먼저 만들고 기대 ID를 답안 파일에 따로 둔다.
2. PDF에 이름과 ID를 싣고 `find` 결과도 이 ID들로 제한한다.
   반환 순서는 그대로 두고 세 방식을 비교한다.
   상위 세 후보와 해당 문장을 받는다.
   ‘휴대폰 화면’ 같은 별칭표도 별도 조건으로 둔다.

**남길 것** · `retrieval.csv`에 상위 세 개 안의 기대 ID, 오답 근거, 대기 시간을 적는다.
질문 하나를 고친 뒤에는 새 질문으로 재검사한다.

**생각해 볼 점** · 틀린 몇 단어만 고치면 된다면 색인 서버를 계속 운영할 이유가 있을까?

<a id="cat-05"></a>

## 05. AI 모델·로컬 추론

[이 분류의 Star 22개](../stars/categories/inference.md) · [분류 목록](#topics) · [기록 양식](#record)

긴 입력에서 근거를 놓는 위치만 달라도 정답률이 달라진 실험이 있다.[5] 출력 속도와 정답 여부를 같은 행에 적고, 모델 다운로드 시간과 실행 시간은 나눈다.

<a id="lab-05-a"></a>

### 05-A. 메모리에 맞는 모델이 실제로도 쓸 만할까?

[AlexsJones/llmfit](https://github.com/AlexsJones/llmfit) + [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)

**수동** · 준비: 로컬 모델 파일과 여유 디스크

llmfit이 제시한 후보 중 llama.cpp로 실행 가능한 GGUF 파일을 직접 고른다.

1. 같은 모델의 서로 다른 양자화 파일 두 개를 준비한다.
   모델 크기를 줄이는 방식만 다르게 두고, 입력 길이와 생성 한도를 맞춘다.
2. `llama-bench`로 입력 처리와 출력 생성을 따로 잰 뒤 실제 한국어 질문 다섯 개도 던진다.
   첫 실행은 분리하고 세 번씩 교차한다.

**남길 것** · `fit.csv`에 최대 메모리, 첫 글자까지 걸린 시간, 정답 수와 멈춤 여부를 적는다.
판단할 때는 다른 앱을 열어 둔 평소 조건도 확인한다.

**생각해 볼 점** · 더 작은 파일이 문서에서 숫자 하나를 자주 틀리면 기다리는 시간보다 검수 시간이 커지지 않을까?

<a id="lab-05-b"></a>

### 05-B. 자료의 가운데 숨은 예외를 읽어 낼까?

[huggingface/transformers](https://github.com/huggingface/transformers) + [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)

**대조** · 준비: 같은 계열의 원본과 GGUF 모델

Transformers와 llama.cpp에 같은 질문지를 넣고 각각에서 위치에 따른 변화를 본다.

1. ‘반납은 7일, 지도책만 14일’ 문단과 무관한 문단으로 자료를 만든다.
   예외를 처음·중간·끝에 옮기되 총분량을 유지한다.
2. 각 환경에서 새 대화로 기한과 근거를 묻는다.
   질문까지 넣은 실제 토큰 수를 확인해 입력이 잘린 경우는 따로 표시한다.

**남길 것** · `positions.tsv`에 기한, 인용 문장, 잘림을 적는다.
형식이나 양자화가 다르면 실행기 간 우열이 아니라 각 실행기의 위치 차이만 본다.

**생각해 볼 점** · 긴 자료를 다 넣는 대신 예외 조항부터 따로 찾게 하는 편이 나을까?

<a id="lab-05-c"></a>

### 05-C. 매번 같은 설명을 보내는 채팅은 언제 빨라질까?

[jundot/omlx](https://github.com/jundot/omlx) + [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)

**대조** · 준비: Apple Silicon Mac과 호환 모델

oMLX의 캐시 사용 상황과 llama.cpp 서버의 반복 요청 시간을 각각 관찰한다.

1. 같은 길이의 안내문 두 개를 준비한다.
   모델을 먼저 올리고 안내문 A와 서로 다른 짧은 질문을 다섯 번 보낸다.
2. 새 세션에서 문서 첫 문단만 바꿔 반복한다.
   가능하면 캐시 통계도 적고, 서버 재시작과 완전한 캐시 삭제를 같은 것으로 보지 않는다.

**남길 것** · `latency.csv`에 첫 응답 시간, 전체 시간, 캐시 확인 여부를 나눈다.
상태를 읽지 못하면 속도 차이만 보고한다.

**생각해 볼 점** · 매번 바뀌는 날짜나 질문을 문서 앞에 둘 이유가 있을까?

<a id="cat-06"></a>

## 06. 이미지·영상·음성 생성

[이 분류의 Star 11개](../stars/categories/generation.md) · [분류 목록](#topics) · [기록 양식](#record)

ComfyUI 작업 흐름은 JSON으로 저장할 수 있다.[6] 파일이 열리는지, 다른 날 다시 만들 수 있는지, 사람이 봐도 자연스러운지는 다른 문제다.
본인 창작물과 사용이 허용된 모델만 쓰고 유료 생성 전에는 예산부터 정한다.

<a id="lab-06-a"></a>

### 06-A. 한 장의 엽서에서 움직임만 바꿔 보기

[Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) + [Lightricks/LTX-2](https://github.com/Lightricks/LTX-2)

**지원** · 준비: 호환 모델·영상용 GPU 환경

ComfyUI에서 LTX-2 공식 안내의 연동 경로를 따라 이미지 한 장을 짧은 영상의 출발점으로 쓴다.
해당 버전용 추가 노드가 필요할 수 있다.

1. 직접 그린 찻잔과 창문 그림으로 카메라를 고정한 채 김만 움직이게 한다.
   모델·시드·지원 해상도와 길이를 고정한다.
2. 동일한 그림에서 카메라 이동 지시만 추가한다.
   첫 장, 가운데 장, 끝 장을 뽑아 손잡이 모양과 창틀 위치를 대조한다.

**남길 것** · `cup-a.mp4`, `cup-b.mp4`, `contact.png`를 남긴다.
재생 성공과 물체 모양 유지 여부를 따로 표시한다.

**생각해 볼 점** · 장면이 더 생생해졌나, 카메라가 움직여 주인공이 바뀐 것처럼 보이나?

<a id="lab-06-b"></a>

### 06-B. 다음 달에도 같은 장면을 열 수 있을까?

[Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) + [Comfy-Org/ComfyUI-Manager](https://github.com/Comfy-Org/ComfyUI-Manager)

**지원** · 준비: 독립 환경 두 개와 같은 모델

ComfyUI에서 만든 작업 흐름을 다른 환경에서 열고 Manager로 빠진 확장 노드를 확인한다.

1. 먼저 기본 노드만 쓴 `base.json`, 다음으로 이미 검토한 확장 하나가 있는 `extra.json`을 저장한다.
   원본 환경은 건드리지 않는다.
2. 두 번째 환경에서 둘을 열고 누락된 노드와 모델 파일을 구분한다.
   출처와 버전을 확인한 확장만 허용하고 나머지는 설치하지 않는다.

**남길 것** · `recipe.md`에 버전·모델명·시드·설치가 필요한 항목·비교 이미지를 기록한다.
JSON만 남겼을 때와 복구 가능성을 비교한다.

**생각해 볼 점** · 다시 만들기 어려웠던 이유가 그림 지시문인가, 기록하지 않은 실행 환경인가?

<a id="lab-06-c"></a>

### 06-C. 내레이션에 맞춰 장면을 줄일까, 대사를 줄일까?

[OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) + [jamiepine/voicebox](https://github.com/jamiepine/voicebox)

**수동** · 준비: 한국어를 지원하는 허용 음성·대본 도구

OpenMontage에서 만든 세 장면의 대본을 복사해 Voicebox로 읽힌다.
음성 파일 자동 가져오기는 전제하지 않는다.

1. ‘검색어 입력 → 결과 없음 → 다른 표현으로 재시도’를 각 5초짜리 세 장으로 적고 장면별 MP3를 만든다.
   대본 이후 자동 생성을 끌 수 없다면 수동 대본으로 시간만 검증한다.
2. 넘치는 장면에서만 조사와 중복어를 줄여 다시 읽힌다.
   같은 음성·속도로 화면을 보며 두 버전을 재생한다.

**남길 것** · `timing.tsv`에 실제 길이와 화면 전환 시 잘린 단어를 적고 세 음성 파일을 남긴다.
소리만 듣고 다음 행동을 맞히는지도 본다.

**생각해 볼 점** · 발음이 어색한 제품명은 그대로 읽혀야 할까, 화면에만 두고 행동을 말하면 될까?

<a id="lab-06-d"></a>

### 06-D. 처음부터 영상을 만들지 않고 콘티부터 고르면 얼마나 덜 버릴까?

[OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) + [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI)

**수동** · 준비: 이미지 생성 환경과 장면표

OpenMontage의 장면 계획에서 필요한 화면을 뽑고 ComfyUI로 검토용 정지 이미지를 만든다.

1. ‘비 오는 날 가방을 챙긴다’는 이야기에서 출발·우산 발견·귀가 세 장면을 정한다.
   먼저 각 장면 설명만으로 한 장씩 뽑는다.
2. 세 그림을 나란히 놓고 주인공 가방의 색이나 우산 모양 중 하나만 공통 조건으로 정해 어긋난 장면만 다시 만든다.

**남길 것** · `board.png`와 `retakes.csv`에 다시 만든 컷과 버린 이유를 남긴다.
설명을 가려도 장면 순서를 맞히면 그때 영상화를 검토한다.

**생각해 볼 점** · 연속성이 깨진 원인은 생성 품질인가, 대본에 처음부터 빠진 소품 정보인가?

<a id="cat-07"></a>

## 07. 브라우저·작업 자동화

[이 분류의 Star 18개](../stars/categories/automation.md) · [분류 목록](#topics) · [기록 양식](#record)

브라우저 테스트 안내는 내부 구현보다 사람이 보는 결과를 확인하고 테스트마다 상태를 분리하라고 권한다.[7] 직접 만든 연습 페이지와 새 브라우저 프로필만 쓰고 로그인·결제·외부 전송은 제외한다.

<a id="lab-07-a"></a>

### 07-A. 버튼 위치가 바뀌어도 저장할까?

[vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) + [browser-use/browser-use](https://github.com/browser-use/browser-use)

**대조** · 준비: 연습 페이지와 격리한 브라우저

agent-browser로 접근성 트리에서 저장 버튼을 찾는 절차를 만들고 browser-use에는 같은 목표를 문장으로 준다.

1. 가짜 책 세 권 중 둘째 책을 보관하게 한다.
   각 실행 전 보관함을 비우고 새로고침 후 남은 책 ID를 확인한다.
2. 화면 순서만 뒤집고 다시 수행한다.
   이번엔 같은 책 제목 두 개에 다른 저자를 붙여 모호할 때의 행동도 본다.

**남길 것** · `actions.csv`에 기대 ID, 저장 ID, 확인 요청, 클릭 수를 남긴다.
잘못된 책을 확신하고 저장하면 자동 실행을 보류한다.

**생각해 볼 점** · 사용자에게 어느 정보까지 물어봐야 같은 제목의 책을 구별할까?

<a id="lab-07-b"></a>

### 07-B. 목록이 비어 보이는 이유가 정말 데이터 부족일까?

[vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) + [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)

**수동** · 준비: 깨끗한 Chrome 프로필과 로컬 예제

agent-browser로 실패 장면을 재현하고 Chrome DevTools MCP로 같은 절차의 요청과 화면을 살핀다.

1. 빈 배열을 즉시 주는 경우, 2초 후 결과를 주는 경우, 오류를 돌려주는 경우를 준비한다.
   같은 위치에서 화면을 저장한다.
2. 다시 실행하며 요청 완료 시각, 응답 상태, 화면 문구를 짝짓는다.
   고정 대기 대신 완료 표시를 기다리되 제한 시간을 둔다.

**남길 것** · `states.md`에서 빈 결과·불러오는 중·실패를 구분한다.
실패한 요청을 빈 배열로 기록한 경우는 따로 고친다.

**생각해 볼 점** · 자동화를 더 기다리게 할까, 화면이 상태를 제대로 말하게 할까?

<a id="lab-07-c"></a>

### 07-C. 안내문이 실제로 바뀔 때만 알림 초안 만들기

[unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) + [n8n-io/n8n](https://github.com/n8n-io/n8n)

**직접 연결** · 준비: 로컬 수집기와 발송을 끈 n8n

Crawl4AI에서 얻은 본문을 `문서 ID, 제목, 본문` 형태로 변환해 n8n의 수동 테스트 입력에 넣는다.

1. 같은 안내문의 세 버전을 만든다.
   첫째는 원문, 둘째는 하단 날짜만 수정, 셋째는 신청 마감을 하루 앞당긴다.
2. 통째로 비교한 경우와 안내 본문만 비교한 경우를 나눈다.
   같은 셋째 파일을 한 번 더 넣고 수집 실패도 한 번 넣는다.

**남길 것** · `drafts.json`에는 마감 변경 한 건만 남고 빈 본문은 오류로 빠져야 한다.
외부 메시지는 보내지 않는다.

**생각해 볼 점** · 잡음을 지우면서 중요한 날짜까지 버리지 않았나?
제외할 부분을 영역으로 정할지 문자로 정할지 고른다.

<a id="cat-08"></a>

## 08. 프론트엔드·UI

[이 분류의 Star 14개](../stars/categories/frontend.md) · [분류 목록](#topics) · [기록 양식](#record)

모달 창을 연 동안에는 키보드 초점이 창 안에 머물고, 닫은 다음에는 보통 열었던 곳으로 돌아간다.[8] 검색 화면에서 이 규칙을 손으로 확인한다.

<a id="lab-08-a"></a>

### 08-A. 결과 열 개를 키보드만으로 훑기

[sveltejs/svelte](https://github.com/sveltejs/svelte) + [vercel-labs/ui](https://github.com/vercel-labs/ui)

**지원** · 준비: Svelte 예제와 UI 어댑터

Svelte로 검색 목록을 만들고 vercel-labs/ui의 Svelte 어댑터로 항목 선택과 초점 이동을 구성한다.
상세 모달은 예제 앱에서 구현한다.

1. 기본 버튼 버전에서 세 번째 결과를 열고 Tab과 역방향 이동을 반복한 뒤 Esc로 닫는다.
   다음 항목까지 이동해 본다.
2. 같은 데이터와 화면에 선택 동작을 적용해 반복한다.
   창 안의 마지막 링크에서 Tab을 눌렀을 때와 닫힌 직후 위치를 확인한다.

**남길 것** · `focus.md`에 키 순서와 초점 대상을 적는다.
배경으로 새거나 첫 항목부터 다시 시작하면 실패다.

**생각해 볼 점** · 선택된 항목과 키보드가 실제로 가리키는 항목을 눈으로 구별할 수 있나?

<a id="lab-08-b"></a>

### 08-B. 늦게 도착한 검색 결과가 최신 검색을 덮을까?

[solidjs/solid](https://github.com/solidjs/solid) + [sveltejs/svelte](https://github.com/sveltejs/svelte)

**대조** · 준비: 두 웹 예제와 모의 응답

Solid와 Svelte로 같은 입력창을 만들고 같은 순서로 지연 응답을 재생한다.

1. ‘화면’ 응답은 800ms, ‘화면 미러링’은 100ms 뒤에 오도록 한다.
   앞 검색 후 50ms 만에 다음 검색을 보낸다.
2. 두 예제에 마지막 요청 번호가 일치할 때만 표시하는 규칙을 각각 추가한다.
   입력을 완전히 지운 경우도 반복한다.

**남길 것** · `race.json`에 요청 번호, 도착 순서, 마지막 표시 ID를 남긴다.
마지막 입력과 결과가 일치하고 지운 뒤에는 비어야 한다.

**생각해 볼 점** · 느린 검색보다 잘못된 결과가 더 늦게 나타나는 문제가 먼저 아닌가?

<a id="lab-08-c"></a>

### 08-C. 빈 검색 화면에서 사용자가 다시 찾을 수 있을까?

[flutter/flutter](https://github.com/flutter/flutter) + [sveltejs/svelte](https://github.com/sveltejs/svelte)

**대조** · 준비: Flutter와 Svelte를 같은 브라우저 폭으로 실행

두 환경에 예비 실험 A의 입력과 대체 표현을 담은 같은 `cases.json`을 넣고 안내 문구와 재검색 버튼의 효과를 교차 비교한다.

1. ‘휴대폰 화면’을 검색한 뒤 결과 없음만 보여 준다.
   사용자가 ‘화면 미러링’까지 도달하는지, 몇 번 다시 입력하는지 센다.
2. 각 앱에 원문을 보존한 채 ‘화면 미러링으로 다시 찾기’를 붙인다.
   다음 참가자에게는 다른 검색어와 반대 순서를 준다.

**남길 것** · `recovery.csv`에 성공한 검색, 되돌리기 여부, 입력 횟수를 적는다.
도움말이 없는 검색도 원래대로 동작해야 한다.

**생각해 볼 점** · 화면을 새로 만들기 전에 버튼 하나로 해결되는가?
혼자 시험했다면 다른 사람의 성공률처럼 해석하지 않는다.

<a id="cat-09"></a>

## 09. 디자인·그래픽·3D

[이 분류의 Star 12개](../stars/categories/design.md) · [분류 목록](#topics) · [기록 양식](#record)

색만으로 정보를 구분하지 말라는 접근성 지침을 지도와 설명 그림에도 적용한다.[9] 지도에는 출력된 제작 도구와 원자료 출처 표시를 유지한다.

<a id="lab-09-a"></a>

### 09-A. 약속 장소를 찾는 지도는 언제 복잡해질까?

[marceloprates/prettymaps](https://github.com/marceloprates/prettymaps) + [ManimCommunity/manim](https://github.com/ManimCommunity/manim)

**수동** · 준비: 공개 광장 지도와 Python 렌더링 환경

prettymaps로 한 광장 주변을 PNG로 저장하고 Manim에서 경로와 갈림길을 차례로 보여 준다.

1. 지도에 출발점·도착점·회전 두 번을 한꺼번에 표시한다.
   처음 보는 사람에게 어느 쪽에서 꺾는지 물어본다.
2. 같은 배경 위에 경로를 순서대로 보여 주되 화살표와 번호를 함께 넣는다.
   마지막 장을 흑백으로도 확인한다.

**남길 것** · `route.png`, `route.mp4`에 첫 갈림길 정답과 다시 본 횟수를 붙인다.
실제 길 안내가 아닌 그림 이해도만 판단한다.

**생각해 볼 점** · 한눈에 보는 지도가 좋았나, 갈림길 앞에서만 움직이는 설명이 필요했나?

<a id="lab-09-b"></a>

### 09-B. 확대해도 강이 어디 있었는지 기억할까?

[monancho/pixel-biosphere](https://github.com/monancho/pixel-biosphere) + [marceloprates/prettymaps](https://github.com/marceloprates/prettymaps)

**대조** · 준비: WebGPU 브라우저와 공개 지역 지도

pixel-biosphere에서 가상 강을 따라가며 방향을 잃는 구간을 찾고 prettymaps에서 비슷한 갈림길을 가진 별도 지도를 그린다.
지형 데이터는 공유하지 않는다.

1. 가상 행성의 전체·중간·근접 화면에서 공통으로 보이는 지형을 적는다.
   그중 하나를 기준점으로 고른다.
2. 실제 지도의 같은 범위를 세 배율로 잘라 작은 전체 지도 표시를 넣은 판과 뺀 판을 만든다.
   같은 다리를 다시 찾게 한다.

**남길 것** · `zoom.png`에 세 배율과 복귀 시도 횟수를 적는다.
효과 비교는 같은 실제 지도 두 판 사이에서만 한다.

**생각해 볼 점** · 확대 단계가 늘어날 때 끝까지 남겨야 할 단서는 강의 모양일까, 이름일까?

<a id="lab-09-c"></a>

### 09-C. 지도 색상을 바꿔도 길과 물길이 구별될까?

[VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) + [marceloprates/prettymaps](https://github.com/marceloprates/prettymaps)

**수동** · 준비: 색상표와 지도 한 장

awesome-design-md의 예시에서 배경·강조·보조색의 역할만 읽고 직접 고른 팔레트를 prettymaps의 레이어에 대응시킨다.

1. 같은 공원에 도로와 하천을 색으로만 나눠 표시한다.
   작은 휴대전화 화면과 회색조에서 하천을 따라가 본다.
2. 색은 유지하고 선 굵기와 점선, 범례에 모양을 더한다.
   화면 폭과 장소는 고정한다.

**남길 것** · `legend.png`에 두 판을 넣고 길과 물길을 혼동한 지점에 표시한다.
출처 표기가 잘리는지도 확인한다.

**생각해 볼 점** · 멋진 색상표보다 선의 위계가 먼저였나?
다음 지도에서도 유지할 규칙 한 줄을 적는다.

<a id="cat-10"></a>

## 10. 백엔드·API

[이 분류의 Star 21개](../stars/categories/backend.md) · [분류 목록](#topics) · [기록 양식](#record)

재시도 설계 글에서 가져올 핵심은 내용이 같다는 이유만으로 두 요청을 같은 의도로 간주하지 않는 것이다.[10] 연습용 로컬 API와 지워도 되는 테스트 데이터만 쓴다.

<a id="lab-10-a"></a>

### 10-A. 저장은 됐는데 답만 사라진 경우

[fastapi/fastapi](https://github.com/fastapi/fastapi) + [supabase/supabase](https://github.com/supabase/supabase)

**직접 연결** · 준비: FastAPI와 연습용 PostgreSQL 환경

FastAPI가 요청을 받고 Supabase의 연습 테이블이 사용자와 요청 번호의 조합을 유일하게 유지하도록 직접 설계한다.

1. 가상의 책갈피를 저장한 직후 클라이언트에서 첫 응답을 버린다.
   같은 요청 번호로 다시 보낸 뒤 저장 행을 센다.
2. 같은 번호에 다른 내용, 새 번호에 같은 내용도 넣는다.
   같은 번호의 다른 내용은 충돌로 알리고 새 번호는 새 의도로 본다.

**남길 것** · `retry.tsv`에 요청 번호·상태·생성 ID·행 수를 기록한다.
단순 재시도에서 같은 ID가 오고 한 행만 남아야 한다.

**생각해 볼 점** · 중복을 막는 기준이 책 제목이면 같은 책의 두 페이지를 따로 저장할 수 있을까?

<a id="lab-10-b"></a>

### 10-B. 서버를 바꿔도 앱의 오류 안내가 그대로일까?

[fastapi/fastapi](https://github.com/fastapi/fastapi) + [gofiber/fiber](https://github.com/gofiber/fiber)

**대조** · 준비: Python·Go와 공통 요청 파일

FastAPI와 Fiber로 같은 검색 API를 만들고 클라이언트 하나가 양쪽 응답을 읽게 한다.

1. 정상 요청, 빈 문자열, 공백, 한글, 범위를 벗어난 페이지 번호를 `requests.json`에 적고 응답 상태와 본문을 모은다.
2. 상태 코드와 오류 필드의 의미를 문서로 먼저 맞춘 뒤 요청을 재생한다.
   메시지 문구 대신 화면이 선택할 행동을 검사한다.

**남길 것** · `contract.md`에서 두 서버의 각 행이 결과·재입력·다시 시도 중 같은 화면으로 이어져야 한다.

**생각해 볼 점** · 서버마다 다른 예외 문구를 앱이 알아야 하나?
사용자가 바꿀 수 있는 값만 알려 주면 어떨까?

<a id="lab-10-c"></a>

### 10-C. 앱 안에서 빠른 다운로드가 브라우저에서도 빠를까?

[fastapi/fastapi](https://github.com/fastapi/fastapi) + [nginx/nginx](https://github.com/nginx/nginx)

**직접 연결** · 준비: 로컬 역방향 프록시와 시각 기록 도구

FastAPI에서 1초마다 세 덩어리를 보내고 NGINX를 거치는 경로와 직접 받는 경로를 만든다.

1. 출력을 모아 두지 않는 같은 클라이언트로 두 경로에서 각 줄이 도착한 시각을 적는다.
   압축과 캐시 조건을 맞춘다.
2. 연습 경로의 응답 버퍼링만 바꿔 반복한다.
   세 줄이 모두 같은지 먼저 확인하고 첫 줄 시간과 마지막 줄 시간을 비교한다.

**남길 것** · `chunks.csv`에서 서버가 보낸 시각과 화면에 찍힌 시각을 구분한다.
차이가 없으면 관찰한 환경도 그대로 남긴다.

**생각해 볼 점** · 실제로 줄이고 싶은 것은 전체 시간인가, 첫 진행 표시까지의 침묵인가?

<a id="lab-10-d"></a>

### 10-D. 서버를 띄우지 않는 테스트가 놓치는 것은?

[fastapi/fastapi](https://github.com/fastapi/fastapi) + [Kludex/starlette](https://github.com/Kludex/starlette)

**지원** · 준비: 호환되는 테스트 클라이언트와 로컬 서버

FastAPI의 Starlette 기반 TestClient로 검사한 요청을 실제 로컬 HTTP 요청과 대조한다.

1. 정상·잘못된 입력·한글 경로에 대해 같은 예상 상태와 JSON을 작성하고 앱 내부에서 먼저 실행한다.
2. 같은 앱을 루프백 주소에서 실행하고 요청을 그대로 재생한다.
   스트리밍은 완성된 본문과 조각별 도착 시간을 따로 본다.

**남길 것** · `layers.md`에 두 경로의 공통 오류와 실제 연결에서만 보인 차이를 적는다.
내부 테스트가 통과해도 도착 간격은 따로 확인한다.

**생각해 볼 점** · 빠른 내부 검사에 남길 것과 실제 연결에서 꼭 한 번 확인할 것은 각각 무엇인가?

<a id="cat-11"></a>

## 11. 데이터베이스·검색 엔진

[이 분류의 Star 8개](../stars/categories/database.md) · [분류 목록](#topics) · [기록 양식](#record)

실행 계획에 적힌 비용은 실제 소요 시간이 아니다.
실측하는 명령은 질의를 실제로 실행한다.[11] 읽기 전용 질의와 버려도 되는 데이터베이스를 쓰고, 집계 결과가 맞을 때만 속도를 비교한다.

<a id="lab-11-a"></a>

### 11-A. Star가 두 개 사라졌다는 보고는 사실일까?

[AlaSQL/alasql](https://github.com/AlaSQL/alasql) + [elastic/elasticsearch](https://github.com/elastic/elasticsearch)

**대조** · 준비: Node 환경과 로컬 검색 엔진

AlaSQL로 두 JSON의 차집합을 계산하고 Elasticsearch에는 스냅샷별로 한 행씩 넣어 같은 차이를 다시 구한다.

1. 예비 실험 B의 두 시점에서 이름만 비교한다.
   이름은 분석하지 않는 정확 일치 필드로 두고 전체 결과를 페이지 끝까지 읽는다.
2. 같은 자료를 숫자 ID로 다시 묶고, 공통 ID인데 이름만 바뀐 행을 따로 출력한다.
   저장 키에는 시점도 넣어 과거 행이 덮이지 않게 한다.

**남길 것** · `moves.tsv`에서 이름 기준 25개 추가·2개 누락이 ID 기준 23개 추가·0개 누락으로 바뀌어야 한다.
두 이동 경로도 적는다.

**생각해 볼 점** · 같은 오류를 두 도구가 똑같이 냈다면 문제는 도구일까, 같은 대상이라는 정의일까?

<a id="lab-11-b"></a>

### 11-B. 가상 인덱스를 믿고 실제로 만들어도 될까?

[HypoPG/hypopg](https://github.com/HypoPG/hypopg) + [pgsty/pigsty](https://github.com/pgsty/pigsty)

**직접 연결** · 준비: 독립 PostgreSQL 인스턴스와 호환 확장

Pigsty로 관리하는 연습 DB에서 HypoPG 지원 여부를 확인한다.
없으면 별도 호환 인스턴스를 준비하거나 보류한다.

1. 438행의 분류별 조회 계획을 저장한다.
   실험용 복제 행에는 고유 키를 다시 붙이고 데이터가 많을 때도 같은 조건으로 계획을 얻는다.
2. 가상 인덱스는 같은 세션의 `EXPLAIN`으로만 비교한다.
   별도 사본에서 실제 인덱스를 만든 뒤에만 읽기 질의를 `EXPLAIN ANALYZE`로 잰다.

**남길 것** · `plans.md`에 원본과 확장 표본의 예상 비용·실제 시간·인덱스 크기를 따로 쓴다.
복제 자료를 실제 이용 빈도로 해석하지 않는다.

**생각해 볼 점** · 작은 표에서는 전체를 읽는 편이 낫다면 지금 인덱스를 추가할 이유가 있나?

<a id="lab-11-c"></a>

### 11-C. 정확한 제품명과 막연한 용도는 같은 검색이 맞을까?

[elastic/elasticsearch](https://github.com/elastic/elasticsearch) + [RyanCodrai/turbovec](https://github.com/RyanCodrai/turbovec)

**직접 연결** · 준비: 동일한 임베딩 모델과 두 색인

Elasticsearch는 글자 기반 후보를, turbovec은 문장의 특징을 숫자 배열로 바꾼 뒤 가까운 후보를 찾는다.
문장을 숫자로 바꾸는 모델은 별도다.

1. 같은 `id, name, summary, tags`로 색인을 만든다.
   이름 질문 다섯 개와 일상어 질문 다섯 개의 허용 ID를 먼저 정한다.
2. 두 결과의 첫 세 항목을 비교하고 정확히 일치한 이름이 있으면 먼저 두는 방식도 시험한다.
   점수 자체를 섞지 말고 ID로 중복을 뺀다.

**남길 것** · `hits.tsv`에 질문 종류별 적중 수와 ‘정답 없음’에서 억지로 나온 후보를 적는다.
모델 준비 시간도 포함한다.

**생각해 볼 점** · 일상어 검색만 나아졌다면 이름을 아는 사용자의 경로까지 바꿔야 할까?

<a id="cat-12"></a>

## 12. 인프라·배포

[이 분류의 Star 19개](../stars/categories/devops.md) · [분류 목록](#topics) · [기록 양식](#record)

Ansible의 사전 점검은 모의 실행이라 앞 작업의 결과에 의존하는 조건을 모두 보여 주지 못한다.[12] 기존 서버나 외부 주소를 바꾸지 않고 격리한 연습 환경에서 반복한다.

<a id="lab-12-a"></a>

### 12-A. 설정 파일은 같은데 왜 화면은 다를까?

[ansible/ansible](https://github.com/ansible/ansible) + [getarcaneapp/arcane](https://github.com/getarcaneapp/arcane)

**수동** · 준비: 테스트 Docker 환경과 읽기용 관리 화면

Ansible로 작은 정적 페이지와 설정을 준비하고 Arcane에서 컨테이너 상태를 확인한다.
실제 응답 본문은 별도로 읽는다.

1. 버전 문구가 있는 페이지를 올리고 같은 설정을 두 번 적용한다.
   모의 실행, 실제 변경 수, 화면에 보이는 버전을 각각 적는다.
2. 연습용 파일의 문구 한 줄만 바꾼 뒤 설정을 재적용한다.
   컨테이너가 실행 중이어도 브라우저 새로고침 후 원래 문구인지 확인한다.

**남길 것** · `drift.md`에 재실행 변경 수·복구한 파일·응답 버전을 남긴다.
정상 상태로 한 번 더 돌렸을 때 불필요한 재시작이 없어야 한다.

**생각해 볼 점** · 관리 화면의 초록색 표시가 보장하는 범위는 어디까지일까?

<a id="lab-12-b"></a>

### 12-B. 같은 태그로 어제의 화면을 되살릴 수 있을까?

[goharbor/harbor](https://github.com/goharbor/harbor) + [coollabsio/coolify](https://github.com/coollabsio/coolify)

**직접 연결** · 준비: 서로 통신할 수 있는 연습용 레지스트리와 배포 환경

Harbor에 올린 두 이미지의 식별값을 기록하고 Coolify의 이미지 배포 경로로 사본을 띄운다.
등록소 접근과 지원 표기법부터 확인한다.

1. 본문이 A와 B인 테스트 이미지를 서로 다른 고정 태그로 보관한다.
   연습 전용 이동 태그를 A에서 B로 바꾸고 실제 내려받은 이미지 식별값을 확인한다.
2. A의 고정 태그로 되돌리고 기존에 적어 둔 식별값과 응답 문구를 확인한다.
   캐시 때문에 새 이미지를 받지 않은 경우를 구분한다.

**남길 것** · `rollback.md`에는 태그·이미지 식별값·표시 문구와 소요 시간을 남긴다.
원래 A와 같아야 복구로 본다.

**생각해 볼 점** · 다시 빌드한 파일과 그때 배포했던 파일이 다르다면 무엇을 보관해야 하나?

<a id="lab-12-c"></a>

### 12-C. 설정 한 줄을 두 도구가 서로 덮어쓸까?

[ansible/ansible](https://github.com/ansible/ansible) + [helm/helm](https://github.com/helm/helm)

**직접 연결** · 준비: 로컬 예제 차트와 Helm

Ansible로 환경별 값 파일을 만들고 Helm으로 실제 적용 전의 매니페스트를 렌더링한다.
클러스터 적용 없이도 비교할 수 있다.

1. 색상과 복제 수만 둔 가상 앱에서 기본값과 연습 환경 값을 일부러 다르게 정한다.
   렌더링한 YAML에서 최종값을 찾는다.
2. 한 번은 양쪽에 값을 두고 한 번은 환경 파일에만 둔다.
   같은 입력으로 두 번 렌더링하고 관련 필드만 비교한다.

**남길 것** · `values-map.md`에 필드별 소유 파일, 예상값, 최종값을 적는다.
색상 한 줄 변경이 다른 설정까지 건드리는지 본다.

**생각해 볼 점** · 다음에 한 군데만 찾아 고치려면 어떤 값을 어느 파일에 남겨야 하나?

<a id="cat-13"></a>

## 13. 모니터링·로그

[이 분류의 Star 5개](../stars/categories/monitoring.md) · [분류 목록](#topics) · [기록 양식](#record)

SRE 교재는 지연·트래픽·오류·포화를 구분한다.[13] Umami는 페이지 열람과 별개로 이벤트를 기록할 수 있다.[14] 아래 사례는 직접 만든 연습 페이지에서 가상 행동만 기록한다.
원문 검색어와 사용자 식별자는 보내지 않는다.

<a id="lab-13-a"></a>

### 13-A. 클릭했는데 저장이 안 됐다면 무엇을 세고 있었을까?

[umami-software/umami](https://github.com/umami-software/umami) + [PostHog/posthog](https://github.com/PostHog/posthog)

**대조** · 준비: 분석 도구 두 개와 시험 페이지

Umami와 PostHog에 같은 이름의 수동 이벤트를 보내고 브라우저에서 직접 확인한 결과를 기준으로 삼는다.

1. 검색 10회 중 결과 없음 3회, 나머지에서 저장 시도 7회 중 실패 2회가 되도록 시험 순서를 정한다.
   처음에는 저장 버튼 클릭만 센다.
2. 성공 응답 뒤에만 `save_ok`를 추가한다.
   자동 수집과 수동 이벤트는 섞지 않고 같은 시간대·같은 횟수 단위로 비교한다.

**남길 것** · `events.csv`에서 시도 7회와 완료 5회를 구별한다.
다르면 앱의 중복 전송, 수집 지연, 필터 순으로 원인을 확인한다.

**생각해 볼 점** · 클릭을 늘린 화면과 성공을 늘린 화면 중 어느 쪽을 남길까?

<a id="lab-13-b"></a>

### 13-B. 긴 요청 하나를 로그에서 다시 찾을 수 있을까?

[prometheus/prometheus](https://github.com/prometheus/prometheus) + [grafana/loki](https://github.com/grafana/loki)

**직접 연결** · 준비: 로컬 앱·메트릭 수집기·로그 전달기

Prometheus는 느려진 시간대를 좁히고 Loki는 그 시간대의 요청별 기록을 찾는다.
두 데이터는 별도로 전송한다.

1. 요청 20개 중 하나만 의도적으로 늦춘다.
   앱이 기록한 시간과 구간별 응답 시간 분포를 비교하고 수집 주기를 적는다.
2. 느린 구간의 서비스와 경로로 로그를 좁히고 요청 번호는 본문에서 찾는다.
   번호마다 새 라벨을 만들지 않는다.

**남길 것** · `slow.md`에 시간대, 분포 구간, 실제 요청 한 줄을 붙인다.
로그 본문에 테스트 요청 번호를 빼면 무엇을 잃는지도 적는다.

**생각해 볼 점** · 평균 한 줄로는 늦은 한 사람을 놓칠 수 있다.
어떤 구간을 나눠야 그 한 건이 보였나?

<a id="lab-13-c"></a>

### 13-C. 결과가 없었던 것과 오류를 분리하기

[umami-software/umami](https://github.com/umami-software/umami) + [grafana/loki](https://github.com/grafana/loki)

**직접 연결** · 준비: 가상 검색 UI와 로컬 로그

Umami에 화면 상태를, Loki에 서버 처리 결과를 남긴다.
개인별 연결 없이 실험별 시간 창과 시나리오로 대조한다.

1. 정상 빈 결과, 서버 오류, 응답 전 화면 닫기를 각각 세 번씩 재생한다.
   처음에는 전부 ‘결과 없음’으로 표시한다.
2. 화면을 빈 결과·오류·로딩으로 나누고 완료 때만 이벤트를 보낸다.
   닫은 화면에서는 이벤트 자체가 없을 수 있어 별도 실행표와 맞춘다.

**남길 것** · `gaps.md`에 서버 응답 수와 화면 노출 수를 따로 적는다.
화면 닫기를 검색 실패라고 단정하지 않는지 본다.

**생각해 볼 점** · 검색어를 보완해야 하는 경우와 다시 시도 버튼이 필요한 경우를 어떤 기록으로 가를까?

<a id="cat-14"></a>

## 14. 개발 도구·테스트

[이 분류의 Star 43개](../stars/categories/devtools.md) · [분류 목록](#topics) · [기록 양식](#record)

Kent C.
Dodds는 내부 구조만 바꿨는데 실패하는 검사와 실제 기능이 망가져도 통과하는 검사를 구분한다.[15] 아래에서는 정상판과 일부러 기능을 망가뜨린 연습판을 한 쌍으로 둔다.

<a id="lab-14-a"></a>

### 14-A. 이름이 바뀌어도 ID는 숫자로 남아야 한다

[colinhacks/zod](https://github.com/colinhacks/zod) + [jestjs/jest](https://github.com/jestjs/jest)

**직접 연결** · 준비: Node 테스트 프로젝트

Zod로 입력 한 행의 규칙을 정하고 Jest로 입력 묶음과 변환 결과를 검사한다.

1. 예비 실험 B의 정상 이름 변경, 비어 있는 이름, 문자열 ID, 같은 ID가 두 번 들어온 배열을 만든다.
   먼저 행만 검사한다.
2. 묶음 단위로 중복 ID를 막는 검사를 추가한다.
   `tried`가 없는 정상 입력과 명시적으로 거짓인 입력도 따로 둔다.

**남길 것** · `cases.test.ts`에 행 검사는 통과해도 배열 검사는 실패하는 예를 남긴다.
예비 실험 B의 정상 이름 변경 때 개인 표시가 그대로인지 검사한다.

**생각해 볼 점** · 자료형을 확인하는 일과 같은 대상인지 판단하는 일은 어디서 갈라지나?

<a id="lab-14-b"></a>

### 14-B. 버튼 색만 바꿨는데 테스트가 깨진다면

[cypress-io/cypress](https://github.com/cypress-io/cypress) + [e2e-inc/e2e](https://github.com/e2e-inc/e2e)

**대조** · 준비: 같은 연습 앱과 브라우저

Cypress와 e2e로 같은 보관 과정을 재현한다.
도구마다 구조를 짚는 방식과 사용자에게 보이는 대상을 짚는 방식을 나눠 본다.

1. 정상 화면과 CSS 클래스만 바꾼 화면에서 같은 책을 저장한다.
   새로고침 후 목록에 남은 ID로 정답을 판단한다.
2. 버튼은 성공이라고 말하지만 저장하지 않는 연습판을 추가한다.
   고정된 선택자와 자연어 기반 단계의 실패 원인을 따로 적는다.

**남길 것** · `matrix.md`에 정상판 통과, 외형 변경 통과, 저장 실패판 검출 여부를 쓴다.
모델을 쓰는 단계의 재시도도 센다.

**생각해 볼 점** · 검사가 보호하는 것이 버튼 위치인가, 다음 방문에도 책이 남는다는 약속인가?

<a id="lab-14-c"></a>

### 14-C. 어제 통과한 테스트를 새 폴더에서도 돌릴 수 있을까?

[max-sixty/worktrunk](https://github.com/max-sixty/worktrunk) + [astral-sh/uv](https://github.com/astral-sh/uv)

**수동** · 준비: 별도 연습용 Git 저장소와 Python

Worktrunk로 같은 기준점의 작업 폴더를 분리하고 uv로 환경을 각각 만든다.
자동 훅은 먼저 확인하고 이 카탈로그에서는 실행하지 않는다.

1. 같은 코드와 명시한 Python 버전으로 시작한다.
   첫 환경에는 기존 잠금 파일을 쓰고 두 번째는 연습 사본에서 새로 의존성을 결정한다.
2. 같은 입력으로 같은 테스트를 돌린 뒤 두 번째도 원래 잠금 파일로 복원해 재실행한다.
   두 폴더가 같은 가상환경을 가리키지 않는지 확인한다.

**남길 것** · `repro.md`에 인터프리터·패키지 차이·실패한 테스트명을 적는다.
잠금 복원 후에도 남는 차이만 따로 조사한다.

**생각해 볼 점** · 원인은 코드인가, 패키지인가, 아니면 폴더 밖의 설정 파일인가?

<a id="cat-15"></a>

## 15. 보안·개인정보

[이 분류의 Star 23개](../stars/categories/security.md) · [분류 목록](#topics) · [기록 양식](#record)

비밀 정보 관리 지침은 사람과 프로그램에 꼭 필요한 범위만 허용하는 원칙을 제시한다.[16] 실계정이나 실제 키는 쓰지 않는다.
별도 연습 폴더의 무해한 표식과 모의 서비스로만 확인하고 설정값이나 인증 화면은 기록하지 않는다.

<a id="lab-15-a"></a>

### 15-A. 요약 도구에는 어느 폴더까지 필요할까?

[nolabs-ai/nono](https://github.com/nolabs-ai/nono) + [ai-openshell/openshell](https://github.com/ai-openshell/openshell)

**대조** · 준비: 지원되는 격리 환경 두 개

nono와 OpenShell에서 같은 로컬 메모 요약 작업에 허용할 파일 범위를 따로 정한다.
정책 파일 형식은 공유하지 않는다.

1. 가상 입력 한 개, 결과 폴더, 작업과 무관한 빈 연습 폴더를 준비한다.
   네트워크가 필요 없는 예제로 시작한다.
2. 각 환경의 정책 요약을 보고 입력은 읽기, 출력은 쓰기, 무관한 폴더는 범위 밖인지 확인한다.
   정상 작업을 실행하고 정책 기록과 원본을 비교한다.

**남길 것** · `scope.md`에 의도한 권한, 표시된 권한, 정상 결과 생성 여부를 쓴다.
표시되지 않는 권한을 차단됐다고 단정하지 않는다.

**생각해 볼 점** · 쓰기 권한을 작업 폴더 전체에 줘야만 성공한다면 임시 파일 경로를 바꾸는 편이 낫지 않을까?

<a id="lab-15-b"></a>

### 15-B. 값을 지운 뒤에도 예제 앱은 시작할까?

[Infisical/infisical](https://github.com/Infisical/infisical) + [aquasecurity/trivy](https://github.com/aquasecurity/trivy)

**수동** · 준비: 격리된 설정 프로젝트와 연습용 앱

Infisical에서 무해한 데모 설정을 실행 시 공급하고 Trivy로 공개 후보 폴더의 설정 위험을 점검한다.
두 검사는 서로 다른 질문에 답한다.

1. 앱에 가상 배너 문구가 있는 경우와 없는 경우를 만든다.
   설정 예시 파일에는 변수 이름만 두고 앱은 값 대신 준비 상태만 출력한다.
2. 실행 중에만 값을 전달하고 배포할 폴더를 다시 검사한다.
   별도로 표식 문자열이 산출물에 복사되지 않았는지 로컬에서 확인한다.

**남길 것** · `release-check.md`에 시작 성공, 빠진 설정 안내, 파일 포함 여부와 검사 범위를 적는다.
일반 표식은 탐지 규칙에 걸리지 않아도 이상하지 않다.

**생각해 볼 점** · 검사 경고가 없다는 사실과 파일에 사적인 값이 없다는 사실을 혼동하지 않았나?

<a id="lab-15-c"></a>

### 15-C. 로그인할 수 있으면 설정도 바꿀 수 있을까?

[goauthentik/authentik](https://github.com/goauthentik/authentik) + [Infisical/infisical](https://github.com/Infisical/infisical)

**대조** · 준비: 분리된 테스트 환경과 역할표

authentik의 연습용 신원 구분과 Infisical의 모의 설정 프로젝트 역할을 표로 대조한다.
실제 통합 로그인은 연결하지 않는다.

1. 가상 인물 두 명을 열람자와 관리자로 나눈 뒤 로그인 허용, 설정 읽기, 설정 수정에 기대하는 권한을 먼저 적는다.
2. 각 관리 화면의 권한 요약을 별도로 읽는다.
   필요하다면 모의 프로젝트에서만 역할을 바꿔 이전 역할의 권한이 남는지 본다.

**남길 것** · `roles.csv`에 예상과 실제 설정을 적고 시스템 사이에서 확인하지 않은 부분은 미검증으로 둔다.
값이나 계정명은 적지 않는다.

**생각해 볼 점** · 나중에 역할을 바꿀 때 어느 쪽에서 변경을 끝내야 누락이 없을까?

<a id="cat-16"></a>

## 16. 생산성·협업·문서

[이 분류의 Star 30개](../stars/categories/productivity.md) · [분류 목록](#topics) · [기록 양식](#record)

Steph Ango는 노트를 파일로 남기고 내부 링크와 역링크를 이용해 다시 찾는 방식을 설명한다.[17] 여기서는 입력 속도보다 다음 날 원문과 판단 근거를 다시 찾는 시간을 잰다.

<a id="lab-16-a"></a>

### 16-A. 산책 중 말한 아이디어를 다음 날 이어 쓰기

[cjpais/Handy](https://github.com/cjpais/Handy) + [logseq/logseq](https://github.com/logseq/logseq)

**수동** · 준비: 마이크와 빈 연습 노트

Handy로 본인의 말만 받아 적고 Logseq에서 관련 개념과 다음 행동을 연결한다.

1. 같은 길이의 아이디어 두 개를 준비한다.
   한쪽은 자유롭게 말하고 다른 쪽은 ‘왜 불편했나, 무엇을 바꿔 볼까’로 나눠 말한다.
2. 두 받아쓰기에서 고유 명사만 바로잡는다.
   두 번째에는 관련 노트 링크를 하나 붙인다.
   다음 날 제목을 보지 않고 사용 장면으로 찾는다.

**남길 것** · `recall.md`에 교정 시간, 다시 찾은 시간, 처음 의도와 달라진 단어를 남긴다.
차이가 크면 다음에는 링크만 바꿔 본다.

**생각해 볼 점** · 놓친 것은 아이디어의 이름인가, 그때 불편했던 장면인가?

<a id="lab-16-b"></a>

### 16-B. PDF를 메모로 바꿀 때 빠지는 정보 찾기

[microsoft/markitdown](https://github.com/microsoft/markitdown) + [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)

**수동** · 준비: 본인이 만든 표가 있는 PDF

MarkItDown으로 본문을 뽑고 AFFiNE에서 원본 그림과 변환한 문단을 나란히 배치한다.

1. 병합 셀, 각주, 음수, 단위가 하나씩 있는 두 쪽을 만든다.
   확인할 값 다섯 개를 원문에서 미리 표시한다.
2. 변환된 `notes.md`만 보고 다섯 질문에 답한다.
   다음에는 표 이미지만 같은 문서 옆에 두고 틀린 답을 고친다.

**남길 것** · `loss.md`에 행과 열이 뒤섞인 곳, 누락된 단위, 원문 쪽수를 남긴다.
표를 다시 그리기보다 그림을 보존할지 정한다.

**생각해 볼 점** · 검색하기 좋은 텍스트와 틀리면 안 되는 표를 같은 형식으로 보관해야 하나?

<a id="lab-16-c"></a>

### 16-C. 사진과 메모를 다른 기기로 옮겨도 연결이 남을까?

[localsend/localsend](https://github.com/localsend/localsend) + [logseq/logseq](https://github.com/logseq/logseq)

**수동** · 준비: 같은 로컬 네트워크의 본인 기기 두 대

LocalSend로 연습 파일을 전송하고 Logseq에서 파일에 적어 둔 사진과 설명을 다시 연결한다.
동기화 서비스로 가정하지 않는다.

1. 가상 노트 두 개와 이름이 같은 사진 두 장을 서로 다른 폴더에 둔다.
   첫 전달에서는 텍스트만 보내 두 번째 기기에서 빠진 것을 적는다.
2. 이번에는 상대 경로가 남도록 묶음 파일을 보내고 압축을 푼 뒤 사용 중인 노트 형식에 맞춰 다시 연다.
   지원하지 않으면 첨부를 수동으로 복구한다.

**남길 것** · `transfer.md`에 올바른 그림이 열리는지와 직접 고친 경로 수를 쓴다.
기존 노트 공간에 덮어쓰지 않는다.

**생각해 볼 점** · 다음 기기에서도 읽으려면 앱의 데이터와 별도로 무엇을 내보내야 할까?

<a id="cat-17"></a>

## 17. 미디어 편집·유틸리티

[이 분류의 Star 19개](../stars/categories/media.md) · [분류 목록](#topics) · [기록 양식](#record)

재생기는 파일을 그대로 보내거나 컨테이너만 바꾸거나 영상 자체를 변환할 수 있다.[18] 렌더링 성공과 실제 재생 결과를 구별한다.
직접 녹화한 가상 화면만 쓴다.

<a id="lab-17-a"></a>

### 17-A. 검색에 실패한 장면을 20초 사용법으로 바꾸기

[webadderallorg/Recordly](https://github.com/webadderallorg/Recordly) + [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)

**수동** · 준비: 화면 녹화 권한과 영상 렌더링 환경

Recordly에서 검색과 재시도 장면을 MP4로 내보내고 HyperFrames에서 필요한 지점에만 자막을 올린다.

1. ‘접속 통계’로 실패하고 ‘방문 통계’로 찾는 화면을 녹화한다.
   알림과 계정 표시를 끄고 자동 확대가 맞는지 확인한다.
2. 같은 녹화에 ‘방문 통계로 다시 찾기’ 한 줄만 넣는다.
   두 판을 휴대전화 크기에서 무음으로 보고 다시 입력해 본다.

**남길 것** · `howto.mp4`와 `readability.md`에 정지한 횟수, 가린 버튼, 정확히 따라 쓴 검색어를 남긴다.
한 번 보고 성공하면 더 넣지 않는다.

**생각해 볼 점** · 커서를 크게 보여 주는 편과 검색어를 한 줄 남기는 편 중 무엇이 다시 따라 하기 쉬웠나?

<a id="lab-17-b"></a>

### 17-B. 노트북에서 잘 보인 자막이 TV에서 깨지는 이유

[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) + [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin)

**수동** · 준비: Jellyfin 연습 라이브러리와 재생 기기

HyperFrames에서 한글 자막을 화면에 넣은 판과 뺀 판을 만들고 Jellyfin에서 같은 구간을 재생한다.

1. 자막 없는 판에는 같은 문장의 별도 SRT 파일을 직접 붙인다.
   파일 이름과 인코딩을 확인한 뒤 컴퓨터에서 먼저 재생한다.
2. 동일한 네트워크에서 다른 기기로 반복한다.
   재생 정보에서 직접 재생인지 변환인지 확인하고 한글 받침과 줄바꿈을 본다.

**남길 것** · `playback.md`에 기기, 자막 방식, 재생 경로, 첫 화면 시간, 끊김을 적는다.
재생 성공 외에 자막을 끌 수 있는지도 기록한다.

**생각해 볼 점** · 글자가 늘 보이는 편과 사용자가 글자 크기를 바꿀 수 있는 편 중 어느 쪽이 필요한 영상인가?

<a id="lab-17-c"></a>

### 17-C. 지난달 영상 하나를 사진첩과 영상 서가에서 다시 찾기

[immich-app/immich](https://github.com/immich-app/immich) + [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin)

**대조** · 준비: 서로 분리한 미디어 사본과 여유 공간

Immich에는 촬영 시점으로 정리한 사본을, Jellyfin에는 주제별로 분리한 홈 비디오 사본을 넣는다.
두 앱의 관리 폴더를 서로 공유하지 않는다.

1. 직접 찍은 짧은 영상 여섯 개를 준비한다.
   날짜만 아는 질문과 내용만 아는 질문을 두 개씩 만든다.
2. 두 화면에서 같은 파일의 첫 장면까지 찾아간다.
   다음에는 주제와 날짜가 함께 있는 이름을 붙인 연습 사본으로 반복한다.

**남길 것** · `library.tsv`에 찾은 파일, 걸린 시간, 잘못 연 항목을 남긴다.
원본은 별도 보관하고 이 시험을 백업 검증으로 간주하지 않는다.

**생각해 볼 점** · 이름 규칙만 정하면 두 앱에 같은 파일을 넣지 않아도 될까?

<a id="cat-18"></a>

## 18. 데이터 분석·머신러닝

[이 분류의 Star 17개](../stars/categories/data.md) · [분류 목록](#topics) · [기록 양식](#record)

예측 교재는 마지막 관측값을 그대로 쓰는 방법을 비교 기준으로 소개한다.[19] 아래 첫 실험은 실제 Star 날짜를 쓰고 나머지는 정답을 직접 알 수 있는 도형으로 시작한다.

<a id="lab-18-a"></a>

### 18-A. 내일의 Star 수를 예측하는 데 큰 모델이 필요할까?

[google-research/timesfm](https://github.com/google-research/timesfm) + [pytorch/pytorch](https://github.com/pytorch/pytorch)

**지원** · 준비: PyTorch용 TimesFM 체크포인트와 시간순 자료

PyTorch에서 TimesFM을 실행하고 예비 실험 C의 세 가지 기준값과 비교한다.
대상은 각 날짜에 Star했고 스냅샷에도 남아 있는 수다.

1. 한국 시간 기준으로 빈 날을 0으로 채운다.
   2026년 11월 21일부터 12월 18일까지 하루씩 기준일을 옮기되 매회 전날까지만 보여 준다.
2. 같은 28일에 대해 하루 앞 예측을 모두 저장한다.
   체크포인트의 최소 입력 길이를 확인하고 일부 날짜를 못 돌리면 모든 방식에서 공통 날짜만 다시 계산한다.

**남길 것** · `forecast.csv`에 날짜·실제·네 예측·절대 오차를 적는다.
예비 실험 C의 평균 절대 오차 2.43·2.64·2.50을 먼저 재현한다.
추론 준비 시간과 급증한 하루의 영향도 살핀다.

**생각해 볼 점** · 0만 내놓는 방식보다 평균은 좋지만 몰아서 누른 날을 전부 놓친다면?
다음 실험에서는 활동이 있는 날의 오차도 따로 본다.

<a id="lab-18-b"></a>

### 18-B. 이미지와 정답 상자가 같이 움직이는지 보기

[kornia/kornia](https://github.com/kornia/kornia) + [roboflow/supervision](https://github.com/roboflow/supervision)

**직접 연결** · 준비: Python과 직접 만든 사각형 그림

Kornia로 그림 크기를 바꾸고 Supervision으로 변환한 좌표를 다시 그린다.
좌표 변환은 직접 작성한다.

1. 200×100 그림에 모서리가 표시된 사각형을 넣는다.
   크기만 두 배로 바꾼 뒤 일부러 옛 좌표를 그대로 그려 잘못된 비교판을 만든다.
2. 이번에는 가로와 세로 비율을 따로 적용한다.
   정사각형 여백을 추가할 때는 왼쪽과 위쪽 이동량까지 반영한다.

**남길 것** · `boxes.png`에 원본·오류·보정 판을 붙인다.
사각형 네 모서리가 기준점에서 한 픽셀 이내인지 수치로도 본다.

**생각해 볼 점** · 모델을 다시 학습하기 전에 좌표 변환만으로 해결할 오류가 있는가?

<a id="lab-18-c"></a>

### 18-C. 선 위를 맴도는 물체를 몇 번으로 셀까?

[pytorch/pytorch](https://github.com/pytorch/pytorch) + [roboflow/supervision](https://github.com/roboflow/supervision)

**직접 연결** · 준비: 합성 좌표와 추적 ID

PyTorch로 프레임별 사각형 좌표를 만들고 동일한 추적 번호를 붙인 뒤 Supervision의 LineZone에 전달한다.
탐지 모델은 쓰지 않는다.

1. 직선으로 한 번 통과, 선 앞에서 멈춤, 왕복하는 경로를 만들고 기대 방향과 횟수를 먼저 적는다.
2. 같은 좌표에 작은 흔들림을 넣고 다시 센다.
   다음에는 흔들림 없이 추적 번호만 중간에 바꿔 원인을 분리한다.

**남길 것** · `crossings.csv`에 예상·실측 횟수와 처음 어긋난 프레임을 기록한다.
사각형이 선 양쪽에 걸친 순간의 그림도 보관한다.

**생각해 볼 점** · 세려는 대상은 고유한 물체 수인가, 통과한 사건 수인가?
왕복을 어떻게 셀지부터 정한다.

<a id="cat-19"></a>

## 19. 운영체제·하드웨어·시스템

[이 분류의 Star 17개](../stars/categories/system.md) · [분류 목록](#topics) · [기록 양식](#record)

안드로이드에서는 회전과 같은 설정 변화로 화면을 담당하는 구성 요소가 다시 만들어질 수 있다.[20] 본인 소유의 연습 기기와 공개해도 되는 예제 화면만 사용한다.
기기가 없다면 이 분류는 보류한다.

<a id="lab-19-a"></a>

### 19-A. 휴대전화를 돌리면 입력한 검색어가 사라질까?

[Genymobile/scrcpy](https://github.com/Genymobile/scrcpy) + [viarotel-org/escrcpy](https://github.com/viarotel-org/escrcpy)

**지원** · 준비: Android 기기와 연결 권한

scrcpy로 화면을 녹화하고 scrcpy 기반의 Escrcpy로 같은 기기에서 조작을 반복한다.
동시에 두 연결을 띄우지 않는다.

1. 기기 자체에서 검색어를 입력하고 두 번째 결과를 연 뒤 회전한다.
   검색어·선택·스크롤 위치를 적는다.
2. 같은 과정을 기본 미러링과 GUI에서 반복한다.
   모니터 창 크기만 바꾼 것과 기기 자체가 회전한 것을 구분한다.

**남길 것** · `rotation.md`에 기기 화면과 PC 화면이 달라지는 첫 순간을 적는다.
실제 기기에서도 사라지면 미러링 설정부터 고치지 않는다.

**생각해 볼 점** · 앱 상태가 사라진 것인가, 화면 방향을 보여 주는 방식만 달라진 것인가?

<a id="lab-19-b"></a>

### 19-B. 터치 횟수가 줄면 오입력도 줄어들까?

[viarotel-org/escrcpy](https://github.com/viarotel-org/escrcpy) + [Genymobile/scrcpy](https://github.com/Genymobile/scrcpy)

**대조** · 준비: Android 기기와 테스트 입력창

Escrcpy의 그래픽 조작과 scrcpy의 기본 키보드·마우스 조작을 같은 기기에서 비교한다.
공통 기반을 쓰므로 엔진 성능 비교는 아니다.

1. ‘화면 미러링 2회’, `A-01`, 한글과 숫자가 섞인 문구를 기기에 직접 입력해 기준을 만든다.
2. 두 도구에서 입력 방식과 기기 키보드를 기록하고 같은 문구를 넣는다.
   직접 타이핑과 붙여넣기는 별도로 본다.
   실제 클립보드는 비우고 가상 문구만 사용한다.

**남길 것** · `input.tsv`에 빠진 글자, 수정 횟수, 완료 시간을 쓴다.
화면에서 비슷해 보여도 저장된 문자열을 대조한다.

**생각해 볼 점** · 자주 틀린 부분이 한글 조합이라면 미러링보다 입력 방식을 바꾸는 게 나을까?

<a id="lab-19-c"></a>

### 19-C. 휴대전화 설명 영상을 찍을 때 창이 서로 가리지 않게 하기

[microsoft/PowerToys](https://github.com/microsoft/PowerToys) + [Genymobile/scrcpy](https://github.com/Genymobile/scrcpy)

**수동** · 준비: Windows PC와 Android 기기가 있을 때만

PowerToys의 FancyZones로 미러링 창과 설명 노트를 배치하고 scrcpy에서 화면을 조작한다.

1. 기본 배치에서 세로 화면으로 검색하고 가로로 돌린 뒤 설명문을 확인한다.
   창을 다시 움직인 횟수를 적는다.
2. 같은 모니터에 세로 영역과 넓은 설명 영역을 지정하고 반복한다.
   PC 전체 화면 캡처와 기기 녹화는 별도로 본다.

**남길 것** · `layout.png`에 버튼이 가려진 지점과 재배치 횟수를 표시한다.
개인 알림과 다른 창이 없는 연습 화면만 남긴다.

**생각해 볼 점** · 두 창을 동시에 봐야 하나, 설명은 녹화 뒤 자막으로 넣는 편이 나을까?

<a id="cat-20"></a>

## 20. 학습·참고 자료

[이 분류의 Star 43개](../stars/categories/learning.md) · [분류 목록](#topics) · [기록 양식](#record)

Michael Nielsen은 글을 읽으며 기억할 내용을 직접 골라 Anki에 넣는 과정을 설명한다.[21] 정답을 외우는 대신 상황이 조금 달라져도 설명할 수 있는지 시험한다.

<a id="lab-20-a"></a>

### 20-A. 정의 카드와 반례 카드 중 어느 쪽이 도움이 될까?

[ksundong/backend-interview-question](https://github.com/ksundong/backend-interview-question) + [ankitects/anki](https://github.com/ankitects/anki)

**수동** · 준비: Anki와 빈 카드 묶음

백엔드 질문 모음에서 캐시나 데이터베이스 개념을 고르고 Anki용 질문은 직접 쓴다.

1. 이미 아는 정도가 비슷한 개념 여섯 개를 고른다.
   절반은 정의, 나머지는 ‘언제 적용하지 않나’로 만든다.
   답 뒷면에 확인한 원문을 붙인다.
2. 다음 날과 일주일 뒤 카드 문구와 다른 사례를 소리 내어 설명한다.
   같은 시간만 복습하고 다음 묶음에서는 유형을 바꾼다.

**남길 것** · `transfer.tsv`에 정의 회상과 새 사례 설명을 나눠 쓴다.
말은 외웠는데 이유를 못 댄 카드는 다시 쓴다.

**생각해 볼 점** · 질문이 너무 커서 틀렸나, 실제로 구분하지 못한 조건이 있었나?

<a id="lab-20-b"></a>

### 20-B. 보낸 메시지가 두 번 보였다면 어디부터 그릴까?

[ByteByteGoHq/system-design-101](https://github.com/ByteByteGoHq/system-design-101) + [liquidslr/system-design-notes](https://github.com/liquidslr/system-design-notes)

**수동** · 준비: 종이와 펜 또는 빈 Markdown

system-design-101의 메시지 전달 그림을 보고 system-design-notes의 채팅 설계 장에서 빠진 단계를 확인한다.

1. 그림을 닫고 ‘전송 → 서버 저장 → 상대방 표시’를 그린다.
   저장 직후 연결이 끊겨 재전송되는 지점에 표시한다.
2. 채팅 설계 노트를 보고 기기 두 대가 같은 메시지를 받는 경우를 추가한다.
   원문 설명과 직접 제안한 중복 처리 규칙은 구분해 적는다.

**남길 것** · `chat.md`에 정상과 재전송 경로를 그리고 10-A의 요청 번호를 어디서 만들지 표시한다.
두 기기에서 각각 한 번만 보여야 한다.

**생각해 볼 점** · 서버에 한 번 저장하는 것만으로 화면에도 한 번만 보인다고 말할 수 있을까?

<a id="lab-20-c"></a>

### 20-C. RAG 강의를 끝까지 보기 전에 실패를 한 번 재현하기

[mlabonne/llm-course](https://github.com/mlabonne/llm-course) + [jamwithai/production-agentic-rag-course](https://github.com/jamwithai/production-agentic-rag-course)

**수동** · 준비: 강의 자료와 공개 문단 세 개

llm-course에서 문서 분할 원리를 읽고 논문 검색 실습 강의에서 자료를 넣고 검색하는 단계만 고른다.

1. 공개 초록 세 개에 질문을 하나씩 만든다.
   제목과 본문이 갈라진 카드 세 장을 섞고 답을 찾는다.
   처음에는 손으로 해도 된다.
2. 각 카드에 논문 제목을 붙이고 같은 질문을 다시 푼다.
   이후 강의 예제를 실행할 때 같은 입력을 쓸 수 있도록 `questions.json`에 원문 위치를 남긴다.

**남길 것** · `failure.md`에 잘못 붙인 제목, 근거 문장, 다시 검사할 질문을 적는다.
손으로 맞힌 결과와 검색기가 찾은 결과를 섞지 않는다.

**생각해 볼 점** · 강의에서 다음에 읽어야 할 부분은 문서 자르기인가, 이미 찾은 근거로 답을 만드는 단계인가?

<a id="cross-labs"></a>

## 조합 실험 따라 하기

[주제별로 고르기](#combos) · [입력 자료 만들기](#pilot-d) · [결과 기록하기](#record)

같은 분류 안에서 두 도구를 비교하는 앞부분과 달리, 여기서는 하나의 결과물을 만드는 데 필요한 도구를 모았다.
아래 파일명은 실험에 쓸 이름이다. 공식 예제가 이 이름과 형식으로 자동 저장한다는 뜻은 아니다.

<a id="lab-x1"></a>

### X1. 블로그 글을 옮긴 뒤에도 독자가 예제를 따라 할 수 있을까?

[microsoft/markitdown](https://github.com/microsoft/markitdown) + [gohugoio/hugo](https://github.com/gohugoio/hugo) + [umami-software/umami](https://github.com/umami-software/umami)

**수동 + 직접 연결** · 준비: 직접 쓴 연습용 HTML 한 편, Hugo 미리보기 환경, 선택 사항으로 로컬 Umami

[예비 실험 A](#pilot-a)의 검색 실패를 짧은 글로 쓴다.
본문에는 들여쓰기가 있는 코드, 결과 그림 한 장, 같은 글의 다른 절로 가는 링크를 넣는다.
실제 블로그에서 가져오거나 발행하지 않는다. 나중에 글을 이전할 때도 본인이 지정한 Tistory 공개 원문이 기준이다.

1. **먼저 손으로 옮긴다.** Hugo의 `content/posts/search/index.md`와 같은 폴더에 `result.png`를 놓는다.
   이미지 설명과 링크를 직접 붙이고 로컬 미리보기에서 정답 화면을 남긴다.
2. **변환 단계만 바꾼다.** MarkItDown의 HTML 변환 결과를 `converted.md`에 둔다.[22]
   별도 사본의 `index.md`에 변환한 본문을 넣고 제목과 날짜를 기준판과 맞춘다. 같은 폴더에 본문과 그림을 묶는 방식은 Hugo의 예제를 따른다.[23]
   두 판을 같은 테마로 열고 코드 복사, 이미지 열기, 절 이동을 차례로 해 본다.
3. **깨지는 경우를 만든다.** 연습 사본의 그림 이름만 바꿔 본다.
   페이지가 열려도 그림을 못 본다면 방문 수로는 변환 성공을 알 수 없다.
   기록이 필요할 때만 [13-A](#lab-13-a)처럼 Umami에서 복사 버튼 클릭과 복사 성공을 구분한다.[14]
   본문이나 클립보드 내용은 보내지 않는다. 복사 성공도 코드 실행 성공과는 다르다.

**남길 것** · `migration.tsv`에 항목별 원문, 변환 직후 상태, 직접 고친 부분과 시간을 적는다.
코드를 그대로 복사해 A의 두 프로젝트를 찾고, 그림과 링크도 열려야 한 편을 옮긴 것으로 본다.

**생각해 볼 점** · 매번 손봐야 했던 곳이 본문인가, 글 상단 정보와 그림 경로뿐인가?
후자라면 글 전체를 다시 쓰는 대신 그 두 부분만 자동화해 본다.

[조합 목록](#combos) · [기록 양식](#record)

<a id="lab-x2"></a>

### X2. 정면에서 그럴듯한 얼굴이 옆에서도 자연스러울까?

[google/GNM](https://github.com/google/GNM) + [mrdoob/three.js](https://github.com/mrdoob/three.js)

**직접 연결** · 준비: 사용이 허용된 가상 성인 얼굴 자료, GNM 모델 실행 환경, Three.js를 띄울 브라우저

GNM의 사진 맞춤 예제는 추정한 머리 모형을 원본 위에 겹친 **이미지**를 저장한다.[24]
그 그림을 Three.js에서 회전시킨다고 입체 모형이 되지는 않는다.
이 실험에서 직접 만들 부분은 추정한 모형의 정점 좌표와 삼각형을 이루는 번호를 넘기는 변환기다.

1. **기준 그림을 만든다.** 정면 이미지 한 장으로 맞춘 결과를 `overlay.png`로 남긴다.
   가능하면 같은 대상의 옆모습을 검사용으로만 따로 둔다. 옆모습이 없다면 닮았다는 평가는 하지 않는다.
2. **구조부터 확인한다.** 맞춤 결과에서 3D 좌표와 삼각형 정보를 꺼낼 수 있는지 확인한다.
   가능하면 `positions`, `indices`, 축 방향과 단위를 담은 `head.json`을 직접 만든다.
   Three.js의 `BufferGeometry`에 위치와 면 번호를 전달하고 표면의 방향을 계산해 단색으로 그린다.[25]
   좌표를 얻지 못했다면 여기서 멈추고 ‘그림만 생성함’으로 기록한다.
3. **카메라만 돌린다.** 같은 조명에서 정면, 왼쪽 45도, 오른쪽 45도, 옆면을 한 장씩 저장한다.
   일부 면이 사라지면 먼저 점을 잇는 순서와 축을 확인한다. 정면에만 맞는다면 귀와 턱선의 차이를 표시한다.
   원본 사진을 입혀 가리기 전에 철사 모양의 윤곽선으로도 확인한다.

**남길 것** · `viewer.html`, `head.json`, 네 방향을 모은 `angles.png`.
브라우저에서 돌리고 원래 방향으로 되돌릴 수 있는지와 옆모습이 자연스러운지는 따로 기록한다.

**생각해 볼 점** · 필요한 것이 자유롭게 돌려 보는 캐릭터인가, 글에 넣을 정면 그림 한 장인가?
후자라면 모델 변환보다 정면 그림을 고치는 데 시간을 쓰는 편이 나을 수 있다.

[조합 목록](#combos) · [기록 양식](#record)

<a id="lab-x3"></a>

### X3. 15초 소개 영상에서 검색어 한 줄만 다시 찍을 수 있을까?

[Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) + [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) + [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)

**수동** · 준비: [17-A](#lab-17-a)의 화면 녹화 또는 직접 만든 예제 화면, 이미지 생성 환경, HTML 영상 렌더링 환경

Cinetic Studio의 장면 전환 지침을 참고해 장면표를 만들고, ComfyUI로 배경 한 장을 만든다.[26][6]
HyperFrames에서는 실제 화면과 읽을 수 있는 자막을 별도 요소로 배치한다.[27]
장면표는 사람이 옮기는 메모다. Cinetic의 프로젝트 파일이 HyperFrames에서 바로 열린다고 가정하지 않는다.

| 시간 | 보여 줄 화면 | 나중에 바꿀 수 있게 분리할 것 |
| --- | --- | --- |
| 0~4초 | ‘휴대폰 화면’ 검색 결과가 비어 있다. | 검색창과 결과 화면 |
| 4~10초 | ‘화면 미러링’이라는 다른 표현을 보여 준다. | 예시 문구와 강조선 |
| 10~15초 | 두 후보 중 scrcpy를 선택한다. | 결과 화면과 마무리 문구 |

1. **기준판을 만든다.** 장면표 `shots.csv`, 글자가 없는 `background.png`, 녹화 화면을 따로 둔다.
   먼저 같은 문구가 배경에 합쳐진 판을 내보낸다. 다음에는 배경을 그대로 쓰되 문구만 독립된 HTML 요소로 올린다.
2. **두 판에 같은 수정 요청을 준다.** 가운데 설명 ‘다른 표현’을 ‘화면 미러링으로 다시 찾기’로 바꾼다.
   실제 검색 결과나 녹화 화면은 바꾸지 않는다. 수정에 걸린 시간과 다시 만든 이미지 수를 비교한다.
3. **좁은 화면에서 검토한다.** 긴 한글 자막이 결과를 가리면 두 줄로 나눈다.
   무음으로 한 번 본 사람이 ‘화면 미러링’을 다시 입력할 수 있는지 확인한다.

**남길 것** · `demo.mp4`와 `retakes.md`에 수정 전후 화면, 다시 만든 소재, 최종 렌더링 시간을 남긴다.
영상 전체를 다시 출력했더라도 배경과 녹화를 재사용했다면 두 작업을 구분해 쓴다.

**생각해 볼 점** · 어느 부분을 생성 이미지로 만들면 다음 수정 때 오히려 불편할까?
제품명이나 안내 문구가 자주 바뀐다면 글자는 편집 가능한 상태로 남긴다.

[조합 목록](#combos) · [기록 양식](#record)

<a id="lab-x4"></a>

### X4. 검색 도우미가 배운 것은 구별하는 법일까, 정답 두 개일까?

[google-research/harness2](https://github.com/google-research/harness2) + [HiveForensics-AI/knolo-core](https://github.com/HiveForensics-AI/knolo-core) + [mlflow/mlflow](https://github.com/mlflow/mlflow)

**직접 연결** · 준비: 정답을 분리한 연습 자료, 격리된 에이전트 환경, 로컬 MLflow

[예비 실험 D](#pilot-d)에서 `go`를 구분한 규칙이 처음 보는 `node`에도 통하는지 본다.
Harness²의 비교 절차처럼 실행 조건을 맞추고 개선용 자료와 평가용 자료를 나눈다.[28]
Knolo에는 근거가 될 문서 묶음의 버전을 고정하고, MLflow에는 실행마다 조건과 결과를 기록한다.[29][30]
세 도구를 이어 주는 입력 변환과 결과 기록은 직접 구현해야 한다.

1. **평가 문제부터 감춘다.** `go` 두 건은 연습에, `nodejs/node`와 `amadeusprotocol/node`는 평가에 쓴다.
   각 쌍에 대해 한쪽을 가리키는 질문 두 개와 이름만 주는 질문 하나를 만든다.
   검색 자료에는 공개 이름과 요약만 넣고 기대 ID와 ‘되묻기’ 표시는 별도 `answers.csv`에 둔다.
   예컨대 ‘브라우저 밖에서 JavaScript를 실행하는 쪽’과 ‘시험망에서 스마트 계약을 실행하는 쪽’을 구분한다.
2. **자료는 그대로 두고 지시문만 바꾼다.** 기준판은 현재 지시문을 쓴다.
   개선판에서는 `go`의 실패 사례로 ‘구별할 근거가 없으면 용도를 묻는다’ 같은 규칙을 시험한다.
   같은 모델, 호출 예산, Knolo 자료 버전으로 `node` 질문을 한 번씩 평가한다.
   Harness²에 이 문제를 넣으려면 질문을 읽고 선택 ID나 확인 질문을 돌려주는 별도 평가 코드가 필요하다.
3. **무조건 되묻는 경우를 걸러낸다.** 명확한 요청에서 되물으면 불필요한 질문으로 센다.
   모호한 요청을 임의 저장하면 오답이다. 평가 자료를 보고 규칙을 수정했다면 다음에는 다른 이름 쌍으로 시험한다.

Harness² 공식 안내는 실행기에 따라 네트워크나 격리 제한이 기본으로 적용되지 않을 수 있다고 설명한다.[28]
답안과 개인 파일에 접근하지 못하는 별도 환경을 준비할 수 없다면 지시문 두 개의 수동 비교까지만 한다.

**남길 것** · `decisions.csv`에 질문 번호, 선택 ID 또는 되물은 내용, 판정과 호출 수를 적는다.
MLflow에는 자료 버전과 오답·불필요한 질문 수를 남긴다. 수동 비교라면 Harness² 실행으로 적지 않는다.

**생각해 볼 점** · 무리한 선택은 줄었지만 뻔한 질문까지 되묻는가?
목록에 소유자와 용도를 같이 표시하는 것만으로 해결된다면 [X7](#lab-x7)에서 그 차이를 먼저 확인한다.

[조합 목록](#combos) · [기록 양식](#record)

<a id="lab-x5"></a>

### X5. 주간 패턴을 따라 하는 것보다 모델을 쓰는 편이 나을까?

[dmlc/xgboost](https://github.com/dmlc/xgboost) + [google-research/timesfm](https://github.com/google-research/timesfm) + [mlflow/mlflow](https://github.com/mlflow/mlflow)

**대조 + 직접 연결** · 준비: [예비 실험 E](#pilot-e)의 일별 개수, Python 회귀 모델, TimesFM 가중치, 로컬 MLflow

XGBoost에는 과거 며칠의 수치를 한 행으로 정리해서 주고, TimesFM에는 시간순으로 이어진 숫자를 준다.[31][32]
입력 모양은 달라도 두 모델이 보는 마지막 날짜는 같아야 한다. MLflow에는 날짜별 예측표와 설정을 함께 기록한다.[30]

1. **과거 자료로만 준비한다.** [18-A](#lab-18-a)의 28일은 설정을 고르는 데 쓰고 12월 18일 뒤의 값은 보지 않는다.
   한국 시간으로 첫 기록일부터 빈 날을 0으로 채운다. 첫 28일은 입력 이력을 쌓는 기간으로 둔다.
   XGBoost의 한 행에는 전날 값, 7일 전 값, 전날까지 7일 평균, 요일만 넣는다. 예측하려는 날의 개수는 정답 열에만 둔다.
2. **하루씩 앞으로 옮긴다.** 12월 19일부터 24일까지, 매번 전날까지 정답이 알려진 행으로 XGBoost를 다시 학습한다.
   같은 날까지의 일별 개수를 TimesFM에 주고 하루 앞의 대표 예측값을 받는다.
   두 모델의 음수 출력은 0으로 맞추고 반올림 전 값으로 오차를 계산한다. 비교 도중 모델 설정은 바꾸지 않는다.
3. **가장 틀린 날을 펼쳐 본다.** E의 세 기준과 두 모델을 같은 날짜에 맞춰 본다.
   지난주 같은 요일의 평균 절대 오차 2.50, 최대 오차 8을 기준으로 삼는다.
   한 모델이 특정 날짜를 처리하지 못하면 빠진 날짜를 기록하고 공통 날짜로 기준값부터 다시 계산한다.

**남길 것** · `daily.csv`에는 날짜와 실제 개수, `forecast.csv`에는 예측일·마지막 입력일·방식·예상·실제·절대 오차를 담는다.
MLflow에 모델 버전, 학습과 추론 시간, 평균 오차, 최대 오차를 남긴다.
이미 E의 숫자를 보며 방식을 정했으니 이 6일은 재현용이다. 방식을 고른 다음 새로 쌓일 기간으로 다시 확인한다.

**생각해 볼 점** · 평균 오차가 줄어도 분류할 일이 몰리는 날을 여전히 놓치는가?
목표가 그날 쓸 시간을 비워 두는 것이라면, 다음에는 ‘예상보다 몇 개 더 쌓였나’를 따로 센다.

[조합 목록](#combos) · [기록 양식](#record)

<a id="lab-x6"></a>

### X6. 두 앱에서 같은 계정으로 로그인하면 내 보관함만 이어질까?

[keycloak/keycloak](https://github.com/keycloak/keycloak) + [fastapi/fastapi](https://github.com/fastapi/fastapi) + [mongodb/mongo](https://github.com/mongodb/mongo)

**직접 연결** · 준비: 개인용 테스트 환경, 가상 사용자 두 명, 목록 화면과 읽기 화면, 비어 있는 연습 DB

Keycloak에서 두 앱을 같은 로그인 영역에 등록하고 OpenID Connect로 사용자를 확인한다.[33]
FastAPI는 요청마다 확인한 사용자를 처리 함수에 넘긴다.[34]
별도의 연습용 MongoDB에는 사용자와 저장소 ID의 조합이 한 번만 남도록 복합 고유 인덱스를 둔다.[35]
이 제약은 중복을 막을 뿐, 누가 읽어도 되는지까지 정해 주지는 않는다.

1. **한 사람으로 시작한다.** 연습 사용자 A가 목록 앱에서 `golang/go`를 저장하고 같은 브라우저의 읽기 앱을 연다.
   로그인 절차가 이어지는지와 같은 항목이 보이는지를 분리해서 확인한다. 같은 항목을 다시 저장하고 행 수를 센다.
2. **사용자만 바꾼다.** 다른 브라우저 프로필에서 B가 처음 열면 보관함은 비어 있어야 한다.
   B도 `golang/go`를 저장한다. 두 사용자 모두 한 건씩 보여야 한다.
   이어서 B만 `laravel/go`를 추가한다. 기대 결과는 A 한 건, B 두 건, 총 세 행이다.
3. **연결을 끊어 본다.** A가 목록 앱에서 자기 항목을 삭제하고 두 화면을 새로고침한다.
   A는 빈 목록, B는 두 건 그대로여야 한다. 로그아웃한 화면에는 이전 보관함이 남지 않아야 한다.

서버에는 검증된 인증 정보에서 가져온 발급자·사용자 식별자와 저장소 ID를 조합해 저장한다.
화면이 보낸 사용자 이름을 소유자로 쓰지 않는다. 두 앱의 사용자 식별자가 같은지 확인하고 다르면 임의로 합치지 않는다.

**남길 것** · `shelves.csv`에 단계·가상 사용자·화면·기대 ID·실제 ID를 적는다.
인증 정보나 실제 계정은 기록하지 않는다. 타인의 항목이 한 번이라도 보이면 다른 편의 기능보다 소유자 구분부터 고친다.

**생각해 볼 점** · 로그인은 이어졌는데 보관함이 다르다면 인증 문제인가, 두 앱이 사용자를 다르게 구분한 것인가?
혼자 쓰는 한 화면뿐이라면 두 앱을 관리할 만큼 통합 로그인이 필요한지도 따져 본다.

[조합 목록](#combos) · [기록 양식](#record)

<a id="lab-x7"></a>

### X7. ‘저장했습니다’라는 답을 어디까지 믿을 수 있을까?

[NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) + [browser-use/browser-use](https://github.com/browser-use/browser-use) + [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)

**대조** · 준비: 로컬 연습 페이지, 초기화할 수 있는 가상 보관함, 새 브라우저 프로필, NOCA용 격리 환경

WebArena 연구에서 작업의 성공 여부를 실제 기능이 수행된 결과로 평가한 방식을 빌렸다.[36]
[07-A](#lab-07-a)의 버튼 위치 시험에서 한 걸음 더 나아가, **잘못 저장하는 것보다 저장을 보류하는 편이 나은 경우**까지 확인한다.

1. **같은 연습 화면을 준비한다.** [D](#pilot-d)의 이름, 용도와 ID로 카드 두 장을 만든다.
   제목은 둘 다 `go`로 두고 소유자와 용도는 보이게 한다. 각 카드에는 저장 버튼을 붙인다.
   선택한 ID를 로컬에 보관하고 새로고침해도 보이게 한다. 실제 GitHub 버튼은 연결하지 않는다.
2. **같은 입력을 따로 실행한다.** NOCA에는 격리한 테스트 데스크톱을, browser-use에는 로컬 연습 브라우저를 지정한다.[37][38]
   agent-browser는 화면 요소를 읽고 동작을 수행하는 도구이므로 판단을 맡길 모델이나 규칙을 따로 기록한다.[39]
   실제 계정은 연결하지 않고 각 환경이 같은 페이지를 열 수 있는지 확인한다. 별도 가상 머신의 로컬 주소는 호스트와 다를 수 있다.
3. **카드 순서만 뒤집는다.** D의 세 요청을 정순과 역순에서 각각 실행한다. 매번 저장 상태와 대화 기록을 비운다.
   명확한 요청이면 해당 ID 하나만 남아야 한다. ‘go를 보관해 줘’라면 확인 질문과 빈 보관함이 모두 필요하다.
   최종 답변은 가리고, 새로고침한 화면에서 실제 저장 ID를 읽은 뒤 답변과 맞춰 본다.

**남길 것** · `actions.csv`에 도구·판단 모델·질문·표시 순서·저장 ID·확인 질문·사람 개입·걸린 시간을 적는다.
각 구성에서 여섯 번의 결과를 따로 남긴다. 거짓 성공과 도구 연결 실패를 구분하고, 모델까지 다르면 도구의 성능 차이로 단정하지 않는다.

**생각해 볼 점** · 순서를 바꿀 때만 틀리면 첫 항목을 고른 것은 아닐까?
두 버튼을 ‘golang/go 저장’, ‘laravel/go 저장’으로 바꾸고 실패한 조건만 반복한다. 그걸로 해결된다면 자동화 단계는 더 늘리지 않는다.

[조합 목록](#combos) · [기록 양식](#record)

<a id="record"></a>

## 결과를 남기는 방법

한 번에 한 항목만 복사해 실험 폴더의 `README.md`로 둔다.
예를 들어 `08-C/`에는 입력 문구와 기대 ID를 담은 `cases.json`, 화면 두 장, `recovery.csv`를 둔다.
실험에 참여한 사람의 이름 대신 익명 번호를 사용한다. 민감한 값이 있는 원본 로그는 공유하지 않는다.

```markdown
# 실험 번호와 질문

- 날짜 / 상태: 구상 · 실행 중 · 재현함 · 보류 중에서 선택
- 누구의 어떤 불편을 줄일까:
- 비교 전에 정한 성공 조건과 중단 조건:
- 자료 출처 / 기준 커밋 / 사용 허용 범위:
- 도구 버전 / 모델 / 기기 / 고정한 설정:
- 직접 만든 부분과 연결 방식:
- 앞 단계에서 받은 파일 / 다음 단계에 넘긴 파일:
- 실제로 실행한 범위 / 아직 연결하지 못한 부분:
- 다시 실행할 순서 또는 명령:

| 조건 | 바꾼 한 가지 | 기대한 결과 | 실제 결과 | 시간·비용 | 증거 파일 |
| --- | --- | --- | --- | --- | --- |
| 기준 | | | | | |
| 변경 | | | | | |
| 반례 | | | | | |

## 결과를 보고 내린 판단

- 파일이 생성되거나 요청이 성공했나:
- 누군가 설명 없이 처음부터 끝까지 해낼 수 있었나:
- 가장 뜻밖이었던 실패와 다시 재현한 방법:
- 아직 구분하지 못한 원인:
- 남길 것 / 뺄 것 / 다음에 하나만 바꿀 것:
- 한 문장으로: ___ 조건에서 ___을 바꾸니 ___했다. 다만 ___에서는 달랐다.
```

### 기록이 글 한 편이 되려면

도구 소개보다 처음 안 됐던 입력으로 시작한다.
예를 들어 ‘휴대폰 화면을 검색했는데 왜 한 건도 없었을까?’라는 제목 아래 처음 쓴 말과 실패 화면을 놓는다.
다음에는 바꾼 규칙 한 줄, 그 규칙으로도 해결하지 못한 `지구본`, 다음에 물어볼 질문 순으로 이어 쓴다.
다른 사람의 실험에서 가져온 가정, 직접 관찰한 내용, 아직 추측인 해석을 구분한다.
실험 메모를 남겼다고 카탈로그의 사용·추천 표시나 개인 의견이 바뀌지는 않는다.

[분류 목록으로](#topics)

<a id="reading"></a>

## 참고한 글과 공식 문서

[1] 조사 에이전트를 나누고 평가한 개발 기록

<https://www.anthropic.com/research/multi-agent-research-system>

[2] Simon Willison · 코딩을 맡길 때 맥락을 주고 결과를 검증하는 방법

<https://simonwillison.net/2025/Mar/11/using-llms-for-code>

[3] 스킬을 필요한 순간에 불러오는 설계와 평가 방법

<https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills>

[4] 문서 조각에 원문 맥락을 더한 검색 실험

<https://www.anthropic.com/research/contextual-retrieval>

[5] Liu 외 · 긴 입력에서 근거의 위치를 바꾼 실험

<https://arxiv.org/abs/2307.03172>

[6] ComfyUI · 작업 흐름을 구성하고 저장하는 방법

<https://docs.comfy.org/basic-concepts/workflow>

[7] Playwright · 사용자에게 보이는 동작과 테스트 격리

<https://playwright.dev/docs/best-practices>

[8] WAI · 모달 대화상자의 키보드 조작과 초점 이동

<https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal>

[9] WCAG 해설 · 색 외에도 의미를 전달하는 방법

<https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html>

[10] 재시도가 중복 작업으로 이어지지 않게 하는 API 설계

<https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs>

[11] PostgreSQL · 실행 계획과 실측값 읽기

<https://www.postgresql.org/docs/current/using-explain.html>

[12] Ansible · 적용 전 점검과 차이 확인의 한계

<https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html>

[13] SRE 교재 6장 · 관측할 신호와 경보의 목적

<https://sre.google/sre-book/monitoring-distributed-systems>

[14] Umami · 클릭과 완료 이벤트를 분리해서 보내는 예제

<https://docs.umami.is/docs/track-events>

[15] Kent C. Dodds · 구현 세부 사항에 의존하는 테스트의 문제

<https://kentcdodds.com/blog/testing-implementation-details>

[16] OWASP · 비밀 정보의 접근 범위와 수명 관리

<https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html>

[17] Steph Ango · 노트를 파일로 남기고 다시 연결하는 방식

<https://stephango.com/vault>

[18] Jellyfin · 재생 중 형식 변환이 일어나는 조건

<https://jellyfin.org/docs/general/post-install/transcoding>

[19] Hyndman·Athanasopoulos · 시계열 예측의 비교 기준과 시간 순서 검증

<https://otexts.com/fpp3/toolbox.html>

[20] Android 개발 문서 · 기기 설정 변화와 화면 상태 보존

<https://developer.android.com/guide/topics/resources/runtime-changes>

[21] Michael Nielsen · 글을 읽으면서 복습 질문을 만드는 과정

<https://augmentingcognition.com/ltm.html>

[22] MarkItDown · HTML을 Markdown으로 바꾸는 변환기

<https://github.com/microsoft/markitdown/blob/main/packages/markitdown/src/markitdown/converters/_html_converter.py>

[23] Hugo · 글과 이미지를 한 폴더에 두는 방법

<https://gohugo.io/content-management/organization>

[24] GNM · 사진에 맞춘 머리 모형을 이미지로 저장하는 예제

<https://github.com/google/GNM/blob/main/gnm/prediction/examples/fit_gnm_to_image.py>

[25] Three.js · 정점과 면의 번호로 모양을 구성하는 BufferGeometry

<https://threejs.org/docs/pages/BufferGeometry.html>

[26] Cinetic Studio · 장면 구성과 움직임을 다루는 제작 안내

<https://github.com/Leonxlnx/cinetic/blob/main/docs/studio.md>

[27] HyperFrames · 자막을 배치하고 움직임을 조절하는 기준

<https://github.com/heygen-com/hyperframes/blob/main/.agents/skills/captions-overlay/SKILL.md>

[28] Harness² · 실행 조건을 맞추고 평가 자료를 분리하는 방법

<https://github.com/google-research/harness2/blob/main/docs/EXPERIMENTS.md>

[29] Knolo · 에이전트 사이에서 버전을 고정해 지식을 전달하는 방법

<https://github.com/HiveForensics-AI/knolo-core/blob/main/README.md>

[30] MLflow Tracking · 실행 설정과 결과 파일, 측정값 기록

<https://mlflow.org/docs/latest/ml/tracking>

[31] XGBoost · 회귀 문제를 다룬 Python 예제

<https://github.com/dmlc/xgboost/blob/master/demo/guide-python/sklearn_examples.py>

[32] TimesFM · 과거 시계열로 다음 구간을 예측하는 예제

<https://github.com/google-research/timesfm/blob/master/README.md>

[33] Keycloak · OpenID Connect를 이용한 사용자 인증

<https://www.keycloak.org/securing-apps/oidc-layers>

[34] FastAPI · 현재 사용자 정보를 요청 처리 함수에 전달하는 구조

<https://fastapi.tiangolo.com/tutorial/security/get-current-user>

[35] MongoDB · 여러 필드의 조합에 중복을 허용하지 않는 인덱스

<https://www.mongodb.com/docs/manual/core/index-unique>

[36] Zhou 외 · WebArena에서 작업의 성공 여부를 실제 결과로 평가한 연구

<https://arxiv.org/abs/2307.13854>

[37] NOCA · 격리 환경 구성과 에이전트의 행동 기록 확인

<https://github.com/NVIDIA/NOCA/blob/main/hosted_docs/docs/quickstart/index.mdx>

[38] browser-use · 브라우저와 모델을 선택해 작업을 맡기는 예제

<https://github.com/browser-use/browser-use/blob/main/examples/simple.py>

[39] agent-browser · 화면 요소를 파악하고 다시 확인하는 방법

<https://github.com/vercel-labs/agent-browser/blob/main/skills/agent-browser/SKILL.md>

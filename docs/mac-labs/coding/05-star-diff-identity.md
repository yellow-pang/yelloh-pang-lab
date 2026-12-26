# 05. 이름만 바뀐 Star를 신규와 누락으로 두 번 세지 않으려면?

실험 코드 `02-A` · 저장소 `star-diff-identity` · 준비 부담 낮음 · 수동

[Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) + [openai/codex](https://github.com/openai/codex)

## 무엇을 배우나

목록에서 사라진 이름과 실제로 빠진 항목을 구분한다.
비교 함수에 어떤 규칙을 먼저 적어야 이름 변경을 새 발견으로 잘못 알리지 않는지 확인한다.

**이 순서에 둔 이유** · 실제 이름 변경 두 건이 있어 AI가 만든 코드도 정답표로 채점할 수 있다.

**도구를 잇는 방법** · OpenSpec으로 변경 규칙을 적고 Codex가 별도 폴더에 비교 함수를 만든다.

## Mac에서 시작하기

이 파일이 있는 폴더에서 실행한다. 같은 이름의 대상 폴더가 이미 있으면 복사하지 않는다.
이미 새 저장소에 `LAB.md`로 넣었다면 첫 블록을 건너뛴다. 원격 저장소는 만들지 않는다.

```sh
dest="$HOME/dev/star-diff-identity"
test -f "05-star-diff-identity.md" && mkdir -p "$HOME/dev" &&
  mkdir "$dest" && cp "05-star-diff-identity.md" "$dest/LAB.md" &&
  cd "$dest" && git init -q && git status --short
```

M4 16GB에서 Python 표준 라이브러리와 텍스트 편집기로 충분하다.
OpenSpec으로 정리한 문장을 사람이 Codex에 옮긴다.
이미 준비된 로컬 환경에서 계정이나 결제 없이 동작하지 않으면 명세 두 장과 직접 쓴 두 함수로 규칙만 검증한다.
GitHub 접속과 실제 Star 변경은 필요 없다.

다음 명령은 경로를 확인할 뿐 설치하지 않는다. 보조 도구가 없다면 위의 대체 경로와 원래 실험을 구별한다.

```sh
sw_vers -productVersion
uname -m
for tool in git node npm python3 uv codex; do
  command -v "$tool" || printf '확인 필요: %s\n' "$tool"
done
df -h .
```

- Node 패키지는 이 폴더에만 두고 잠금 파일을 남긴다. 웹 실험에는 개인 브라우저 프로필을 쓰지 않는다.
- 시스템 Python을 바꾸지 말고 지원 버전을 확인해 전용 환경에 고정한다.

## 입력과 예상 결과부터 고정하기

본문에 실린 두 시점의 미니 표본을 before.json과 after.json으로 옮긴다.
각 행은 정수 id와 소유자를 포함한 name만 둔다.
이름 변경 전후 표의 두 ID와 정확한 이름 쌍을 expected.json에 따로 적고, 표본의 나머지 행도 손으로 대조해 신규와 누락 ID를 적는다.
별도 가상 입력 swap.json은 이전에 701과 lab/ink, 이후에 702와 lab/ink를 둔다.
정답은 701 누락과 702 신규이며 이름 변경은 없다.
양쪽에 703과 lab/pen만 있는 경우는 모두 빈 목록이어야 한다.

### 두 시점의 실제 표본 · 입력용 CSV

공개 Star 415개에서 438개로 바뀐 두 시점이다. 변동한 모든 행과 변하지 않은 두 행을 담았다.
이전 이름이 빈 행은 이전 배열에 넣지 않는다. `id`는 정수, `name`에는 해당 시점의 전체 이름을 넣는다.
4행과 27행이 만들어져야 한다. 공통 411행을 뺀 표본으로 처리 속도까지 평가하지 않는다.

```csv
id,before,after
1151113612,,google-gemini/gemini-skills
74627617,,commaai/openpilot
280363952,,umami-software/umami
1409045630,,danieldaeschle/rusty-teams
1414867785,,Zaneris/passenger
1033427112,,jamwithai/production-agentic-rag-course
1172963839,,openai/plugins
924058625,,vllm-project/vllm-ascend
180687624,,aquasecurity/trivy
1087192965,,shanraisshan/claude-code-best-practice
234231371,,gofiber/fiber
3351871,,qbittorrent/qBittorrent
468576060,,openai/openai-cookbook
111583593,,Genymobile/scrcpy
1403446451,,horizon-rust/horizon
489384246,,antoniaci/blackbird
774497032,,MervinPraison/PraisonAI
1158588224,,AlexsJones/llmfit
1065059442,,KeygraphHQ/shannon
799527113,,abhinavxd/libredesk
582971409,,jnidzwetzki/pg-lock-tracer
1485631459,,QwinkleTee/fastsh
1476711756,,monancho/pixel-biosphere
1332461149,nightly-labs/openbot,openbot-hub/openbot
1084853233,VoltAgent/awesome-agent-skills,VoltAgent/claude-code-skills
1130564872,koala73/worldmonitor,koala73/worldmonitor
1091890109,forcedotcom/sf-skills,forcedotcom/sf-skills
```

진행자 검산용: `1332461149`, `1084853233`이 이름 변경이다. 입력 배열만 구현자에게 전달한다. 채점표와 이 계획서를 미리 읽은 세션은 독립 평가자로 쓰지 않는다.

## 무엇을 어떻게 바꿀까

1. 두 입력을 받아 added, missing, renamed 세 배열이나 중단 상태를 반환하는 인터페이스만 고정한다.
   첫 복사본에는 새로 들어오고 빠진 프로젝트를 찾아 달라고 요청한다.
   채점표와 이 계획은 구현 대화에 넣지 않는다.

2. OpenSpec에 같은 ID라면 이름이 달라도 한 항목, 같은 이름이라도 ID가 다르면 별개라고 쓴다.
   한쪽이 빈 배열이거나 한 시점에 ID가 겹치면 불완전한 조회로 보고 변경표를 내지 않는다는 조건도 넣는다.
   새 대화와 빈 복사본에서 명세만 추가해 구현한다.

3. 사람이 두 구현을 같은 채점기에 넣고 표본과 가상 입력을 분리해 돌린다.
   신규와 누락은 ID 집합, 이름 변경은 ID와 옛 이름과 새 이름의 묶음으로 대조한다.
   배열 안의 중복도 센다.
   마지막으로 정상 입력을 거꾸로 정렬하고 빈 배열과 중복 행을 각각 끼워 넣는다.

## 결과를 판정하는 법

정순과 역순으로 두 번 모두 표본의 모든 행과 가상 정답이 맞고 비정상 입력마다 변경표 없이 멈춰야 통과다.
전체 시점 자료에 대한 참고값은 신규 23건, 누락 0건, 이름 변경 2건이다.
미니 표본의 전체 건수로 대신 검증하지 않는다.
두 구현이 똑같이 맞으면 명세가 오류를 줄였다고 쓰지 않는다.

### 블로그에 실을 증거

changes.json에 자료 범위, 구현판, 순서, 상태와 세 배열을 남긴다.
identity.csv에 각 ID별 이전 이름, 이후 이름, 정답 유형, 실제 유형을 적고 swap.json 한 쌍과 빈 입력의 중단 화면을 보관한다.

`evidence/`에 원본을 남긴다. `RESULTS.md`에는 아래 표를 조건과 반복별로 채우고 실제 파일을 연결한다.
환경 오류와 기능 실패를 구별한다. 못 잰 값은 0 대신 ‘미측정’으로 쓴다.

| 입력·회차 | 바꾼 조건 | 예상 | 실측·단위 | 판정 | 원본 경로 |
| --- | --- | --- | --- | --- | --- |
| 기준 | | | | | |
| 변경 | | | | | |
| 반례 | | | | | |

## 글 한 편으로 엮기

어제 보던 프로젝트가 오늘 신규 항목으로 다시 나온 장면을 제시한다.
표의 두 시점을 이름으로 연결한 그림과 ID로 연결한 그림을 겹쳐 본다.
이름이 같아도 주인이 바뀐 가상 행에서만 차이가 났다면 실제 누락을 발견한 것처럼 쓰지 않고 예방 규칙으로 소개한다.

`ARTICLE.md`는 발행 전 메모다. 독자가 따라 할 최소 재현 명령과 그때 본 장면부터 적는다.
원인을 좁힌 비교표, 가설로 설명하지 못한 행, 이 환경에서만 말할 수 있는 결론을 차례로 붙인다.
실행 전에는 제목의 질문을 결론으로 바꾸지 않는다. 다른 사람의 사용 후기나 추천을 대신 쓰지 않는다.

## 구현과 비교에 참고할 원문

제목 아래 프로젝트 링크에서 설치 버전의 공식 예제와 지원 범위를 확인한다. 아래 자료는 설계에 참고할 근거다.
반복 수와 판정선은 이 연습을 위한 제안이며 도구가 보장하는 성능이 아니다.

[1] Simon Willison · 코딩을 맡길 때 맥락을 주고 결과를 검증하는 방법

<https://simonwillison.net/2025/Mar/11/using-llms-for-code>

[2] 2026 개발자 설문 · AI 답변 검증 방식

<https://survey.stackoverflow.co/2026/ai/data>

## 실험 담당 에이전트에게

새 저장소에서 이 문서를 `LAB.md`로 저장한 뒤 아래 블록을 전달한다.

```text
LAB.md를 끝까지 읽고 ‘이름만 바뀐 Star를 신규와 누락으로 두 번 세지 않으려면?’를 검증할 실행 담당자가 되어 줘.
현재 폴더가 이 실험 전용인지 확인하고 기존 변경을 보존해. 다른 저장소나 과거 대화를 전제하지 마.
표본에서 id와 name 이외의 단서를 제거하고 비교 함수와 채점기를 분리해라. 이름을 재사용한 두 ID가 서로 상쇄되지 않는지, 불완전한 입력에서 정상 삭제 목록을 내지 않는지 확인해라. 참고용 전체 건수를 함수에 넣거나 표본에 없는 행을 만들지 마라.
입력과 예상표를 먼저 만들고 실제 도구로 기준·변경·반례를 실행해. 한 번에 한 조건만 바꿔.
막히면 가능한 구간까지 검증하고 실도구·모의 실행·사람 확인·미실행을 구분해. 관찰은 지어내지 마.
명시한 증거 파일과 함께 README.md에 준비·재실행·정리 명령과 버전을, RESULTS.md에 실측표를,
ARTICLE.md에 관찰로 뒷받침되는 한국어 글의 구성과 그림 설명을 남겨. README의 실행법을 직접 다시 확인해.
작업은 로컬과 테스트 데이터로 제한해. 유료 호출·외부 전송·시스템 설정 변경·권한 승인은 먼저 물어봐.
실제 계정·비밀·업무 자료는 쓰지 말고 커밋·푸시·발행하지 마. 결과 경로와 직접 확인할 한 가지로 마쳐.
```

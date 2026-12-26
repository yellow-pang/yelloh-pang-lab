# 22. 사라진 Star 두 건, 이름 대신 ID로 대조하면 어디로 갔을까?

실험 코드 `11-A` · 저장소 `star-identity-diff` · 준비 부담 보통 · 대조

[AlaSQL/alasql](https://github.com/AlaSQL/alasql) + [elastic/elasticsearch](https://github.com/elastic/elasticsearch)

## 무엇을 배우나

두 목록에서 지워진 이름과 지워진 대상을 구별한다.
누락 알림이 오면 먼저 무엇을 한 건으로 셌는지, 목록 끝까지 읽었는지부터 점검할 수 있다.

**이 순서에 둔 이유** · 실제 두 시점의 데이터로 저장 키 문제를 설명한다. 전체 비교에는 별도 검색 엔진이 든다.

**도구를 잇는 방법** · AlaSQL로 두 JSON의 차집합을 계산하고 Elasticsearch에는 스냅샷별로 한 행씩 넣어 같은 차이를 다시 구한다.

## Mac에서 시작하기

이 파일이 있는 폴더에서 실행한다. 같은 이름의 대상 폴더가 이미 있으면 복사하지 않는다.
이미 새 저장소에 `LAB.md`로 넣었다면 첫 블록을 건너뛴다. 원격 저장소는 만들지 않는다.

```sh
dest="$HOME/dev/star-identity-diff"
test -f "22-star-identity-diff.md" && mkdir -p "$HOME/dev" &&
  mkdir "$dest" && cp "22-star-identity-diff.md" "$dest/LAB.md" &&
  cd "$dest" && git init -q && git status --short
```

M4 16GB에서는 준비된 Node.js와 AlaSQL로 먼저 계산한다.
Elasticsearch는 로컬 전용 단일 노드에서 새 시험 색인만 만들고 읽을 수 있을 때 쓴다.
추가 결제나 접속 정보 입력이 필요하면 검색 쪽은 보류하고 배열 대조만 했다고 밝힌다.

다음 명령은 경로를 확인할 뿐 설치하지 않는다. 보조 도구가 없다면 위의 대체 경로와 원래 실험을 구별한다.

```sh
sw_vers -productVersion
uname -m
for tool in git node npm docker; do
  command -v "$tool" || printf '확인 필요: %s\n' "$tool"
done
df -h .
```

- Node 패키지는 이 폴더에만 두고 잠금 파일을 남긴다. 웹 실험에는 개인 브라우저 프로필을 쓰지 않는다.
- 컨테이너를 쓴다면 전용 프로젝트명과 볼륨을 쓰고 루프백만 연다. 기존 서비스의 포트와 데이터는 건드리지 않는다.

## 입력과 예상 결과부터 고정하기

본문의 두 시점 미니 표본을 before.json과 after.json에 id와 full_name으로 옮긴다.
이름 변경 표의 두 쌍과 미니 표본에서 직접 센 신규·누락 ID를 expected.tsv에 먼저 쓴다.
전체 자료의 기대 건수는 이름 기준 추가 25·누락 2, ID 기준 추가 23·누락 0이다.
표본에 없는 행은 만들지 않는다.
같은 배열을 양쪽에 넣은 경우에는 모든 차이가 0이어야 한다.

### 두 시점의 실제 표본 · 입력용 CSV

공개 Star 415개에서 438개로 바뀐 두 시점이다. 변동한 모든 행과 변하지 않은 두 행을 담았다.
이전 이름이 빈 행은 이전 배열에 넣지 않는다. `id`는 정수, `full_name`에는 해당 시점의 전체 이름을 넣는다.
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

1. 각 시점에서 빈 이름과 정수가 아닌 ID, 중복 ID나 중복 이름을 거른다.
   하나라도 나오면 행을 버리지 말고 입력 오류로 멈춘다.
   AlaSQL에서 두 배열을 전체 이름으로 왼쪽 조인하고 상대편 ID가 없는 행을 뽑는다.
   좌우를 바꿔 반대 방향도 구한다.

2. 조인 기준만 ID로 바꾸고, 양쪽에 있는 ID 중 전체 이름이 다른 행은 별도 표로 만든다.
   공백이나 대소문자를 임의로 고치지 말고 이름 차집합에서 어떤 두 줄이 이동 한 건에 해당하는지 표시한다.

3. Elasticsearch에는 시점과 이름을 keyword, ID를 long으로 두고 문서 키에 시점과 ID를 함께 넣는다.
   반영을 확인한 뒤 시점별로 ID 오름차순 한 페이지 1건씩 읽는다.
   조회 중에는 색인을 바꾸지 않는다.
   매번 마지막 문서의 정렬값 배열을 search_after로 넘겨 빈 페이지까지 읽는다.
   회수한 문서만으로 Node.js에서 두 종류의 집합 차이와 이름 변경 쌍을 다시 구한다.

4. 양쪽 입력 순서를 뒤집고 페이지 크기를 3으로 바꿔 재검사한다.
   첫 페이지만 읽고 중단한 사본에서도 회수 행 수 검사가 누락 판정을 막는지 확인한다.

## 결과를 판정하는 법

두 번 모두 시점별 회수 행 수가 입력과 같고 두 방식의 추가·누락 목록과 이동 쌍이 정답표와 행 단위로 일치해야 통과다.
전체 자료가 없다면 전체 건수는 검산 대상에서 뺀다.
두 방식이 같이 틀리면 공통으로 사용한 비교 기준부터 다시 본다.

### 블로그에 실을 증거

moves.tsv에 표본 범위·회차·도구·비교 기준·구분·ID·이전 이름·새 이름을 쓴다.
pages.csv에는 시점·페이지 번호·마지막 ID·누적 행 수·빈 페이지 여부를 적고 중단 대조의 오류도 남긴다.

`evidence/`에 원본을 남긴다. `RESULTS.md`에는 아래 표를 조건과 반복별로 채우고 실제 파일을 연결한다.
환경 오류와 기능 실패를 구별한다. 못 잰 값은 0 대신 ‘미측정’으로 쓴다.

| 입력·회차 | 바꾼 조건 | 예상 | 실측·단위 | 판정 | 원본 경로 |
| --- | --- | --- | --- | --- | --- |
| 기준 | | | | | |
| 변경 | | | | | |
| 반례 | | | | | |

## 글 한 편으로 엮기

누락 알림의 옛 이름 한 줄 옆에 새 이름을 붙여 글을 시작한다.
이름으로 갈라진 두 줄을 같은 ID로 잇는 그림을 그린다.
끝까지 읽어도 맞은편에 없는 ID라면 이동 설명을 거두고, 두 시점만으로는 Star를 해제한 이유까지 알 수 없다고 끝맺는다.

`ARTICLE.md`는 발행 전 메모다. 독자가 따라 할 최소 재현 명령과 그때 본 장면부터 적는다.
원인을 좁힌 비교표, 가설로 설명하지 못한 행, 이 환경에서만 말할 수 있는 결론을 차례로 붙인다.
실행 전에는 제목의 질문을 결론으로 바꾸지 않는다. 다른 사람의 사용 후기나 추천을 대신 쓰지 않는다.

## 구현과 비교에 참고할 원문

제목 아래 프로젝트 링크에서 설치 버전의 공식 예제와 지원 범위를 확인한다. 아래 자료는 설계에 참고할 근거다.
반복 수와 판정선은 이 연습을 위한 제안이며 도구가 보장하는 성능이 아니다.

[1] Elasticsearch · search_after로 마지막 페이지까지 검색 결과 읽기

<https://www.elastic.co/docs/reference/elasticsearch/rest-apis/paginate-search-results>

## 실험 담당 에이전트에게

새 저장소에서 이 문서를 `LAB.md`로 저장한 뒤 아래 블록을 전달한다.

```text
LAB.md를 끝까지 읽고 ‘사라진 Star 두 건, 이름 대신 ID로 대조하면 어디로 갔을까?’를 검증할 실행 담당자가 되어 줘.
현재 폴더가 이 실험 전용인지 확인하고 기존 변경을 보존해. 다른 저장소나 과거 대화를 전제하지 마.
두 조인 방향과 이동 쌍 출력을 구현하고 검색 결과 대조에는 SQL 결과를 재사용하지 마라. 빈 페이지, 중복 행, 중간에 끊긴 조회를 각각 검사하라. 전체 자료가 없으면 기대 건수를 실측 칸에 채우지 마라.
입력과 예상표를 먼저 만들고 실제 도구로 기준·변경·반례를 실행해. 한 번에 한 조건만 바꿔.
막히면 가능한 구간까지 검증하고 실도구·모의 실행·사람 확인·미실행을 구분해. 관찰은 지어내지 마.
명시한 증거 파일과 함께 README.md에 준비·재실행·정리 명령과 버전을, RESULTS.md에 실측표를,
ARTICLE.md에 관찰로 뒷받침되는 한국어 글의 구성과 그림 설명을 남겨. README의 실행법을 직접 다시 확인해.
작업은 로컬과 테스트 데이터로 제한해. 유료 호출·외부 전송·시스템 설정 변경·권한 승인은 먼저 물어봐.
실제 계정·비밀·업무 자료는 쓰지 말고 커밋·푸시·발행하지 마. 결과 경로와 직접 확인할 한 가지로 마쳐.
```

# 별 두 개가 하나처럼 보일 때, 무엇부터 바꿀까?

[Star 카탈로그](../README.md) · [디자인·그래픽·3D](../stars/categories/design.md) · [화면 디자인 도구](design-tools.md)

가까이 있는 별 두 개가 멀리서 보면 하나처럼 보인다. 확대하기 전에 먼저 빛 번짐을 꺼 보자.
두 점으로 갈라지면 효과의 세기를 살펴볼 차례다. 그래도 겹친다면 같은 거리에서 시점을 옆으로 돌려 본다.
이때 두 별이 떨어져 보인다면 앞뒤로 놓인 두 점을 한 방향에서 보고 있었을 수 있다.

## 장면의 어느 부분을 바꾸고 싶은가?

| 하고 싶은 일 | 살펴볼 프로젝트 | 먼저 볼 예시와 적용 범위 |
| --- | --- | --- |
| 마우스로 별자리를 돌리고 확대하고 싶다 | [pmndrs/drei](https://github.com/pmndrs/drei) | React Three Fiber에서 [OrbitControls](https://drei.docs.pmnd.rs/controls/introduction)로 카메라를 조작한다. React 없이 Three.js만 쓰는 장면에 그대로 붙이는 부품은 아니다. |
| 검색한 별까지 카메라가 날아가는 장면을 만들고 싶다 | [theatre-js/theatre](https://github.com/theatre-js/theatre) | [Three.js 연동 예제](https://www.theatrejs.com/docs/latest/getting-started/with-three-js)에서 시간에 따라 장면 속성을 바꾸는 방식을 본다. 어느 별로 이동할지는 직접 정한다. |
| 별을 빛나게 하되 이웃한 두 별은 구분하고 싶다 | [pmndrs/postprocessing](https://github.com/pmndrs/postprocessing) | `Usage`에서 장면을 먼저 그리는 `RenderPass`와 그 위에 빛 번짐을 더하는 `BloomEffect`를 구분한다. |
| 조명과 재질, 카메라 구도를 어떻게 점검할지 알고 싶다 | [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills) | `threejs-bloom`과 `threejs-camera-direction`은 에이전트가 효과와 구도를 검토할 때 읽을 지침이다. 장면을 그리는 라이브러리는 아니다. |
| 별 옆에 놓을 작은 탐사선을 직접 만들고 싶다 | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | `Example Commands`에서 말로 장면을 수정하는 예를 본다. Blender에서 코드를 실행할 수 있는 비공식 연결 도구이므로 신뢰할 수 있는 별도 연습 파일에서 권한부터 확인한다. |
| 탐사선 모델을 웹에 올리기 전에 가볍게 만들고 싶다 | [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | `Scripting API`의 중복 제거와 이미지 압축을 나눠 본다. GLB 사본을 원본과 같은 크기로 띄워 표면의 작은 글자가 유지되는지 확인한다. |

## 한 장면을 세 번 찍어 보기

아래는 직접 비교해 볼 순서다. 도구를 모두 설치하거나 서로 자동으로 연결할 필요는 없다. 아직 측정한 결과는 없다.

| 남길 화면 | 바꾸는 것 | 확인할 것 |
| --- | --- | --- |
| `a.png` | 기준 화면을 고정한다. | 같은 별 두 개의 이름과 위치를 기록한다. |
| `b.png` | A에서 빛 번짐만 끈다. | 두 별 사이에 어두운 틈이 생기는가? |
| `c.png` | B에서 거리와 확대율은 유지하고 보는 방향만 바꾼다. | 앞뒤로 겹치던 점이 갈라지는가? |

A와 C만 놓고 보면 두 조건이 함께 바뀐다. 빛 번짐은 A와 B, 시점은 B와 C로 비교한다.
세 장 모두에서 별이 하나처럼 보이면 두 저장소가 실제로 서로 다른 좌표에 배치됐는지 먼저 확인한다.
두 점이 분리돼 보여도 각각 눌렀을 때 같은 이름이 나온다면 화면 효과보다 선택 처리부터 살펴본다.

**별을 점으로만 그린다면 여기서 멈춰도 된다.** 탐사선 같은 입체 모형이 필요할 때만 Blender에서 모델을 GLB로 내보내고, 사본을 glTF Transform에 직접 넘긴다.
모형이 정면에서만 그럴듯해 보인다면 [70번 · 같은 모형을 옆에서 확인하는 방법](mac-labs/vision-3d/70-head-mesh-turntable.md)도 참고할 수 있다.

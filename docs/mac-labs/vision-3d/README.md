# 좌표·지도·3D · Mac 실험

[전체 실험](../README.md) · [프로젝트별 색인](../projects.md)

좌표가 맞는지와 사람이 방향이나 형태를 알아보는지를 구분한다.
[08](08-box-resize-offset.md)에서 좌표를 확인한 뒤 [46](46-line-crossing-jitter.md)에서 선 통과를 센다. 지도는 [53](53-gray-river-legend.md)~[55](55-river-zoom-return.md), 입체 모형은 [70](70-head-mesh-turntable.md)에서 직접 만든 기준 그림과 대조한다.

번호는 전체 실행 순서다. 표의 제목을 열어 **해당 파일 하나만** 새 저장소에 `LAB.md`로 복사한다.
다른 실험을 먼저 실행할 필요는 없다.

| 번호 | 실험 | 도구 | 준비 부담 | 원래 코드 |
| ---: | --- | --- | --- | --- |
| 08 | [사진에 여백을 넣자 정답 상자가 밀렸다, 배율 말고 무엇이 빠졌을까?](08-box-resize-offset.md) | kornia + supervision | 낮음 | `18-B` |
| 46 | [선을 한 번 넘은 상자가 여러 번으로 보인다면, 좌표와 추적 번호 중 무엇을 볼까?](46-line-crossing-jitter.md) | pytorch + supervision | 보통 | `18-C` |
| 53 | [지도를 흑백으로 줄여도 물길 끝과 산책로 끝을 구별할 수 있을까?](53-gray-river-legend.md) | awesome-design-md + prettymaps | 보통 | `09-C` |
| 54 | [갈림길 두 곳을 한꺼번에 보여 주면 첫 회전을 더 자주 틀릴까?](54-two-turn-plaza.md) | prettymaps + manim | 높음 | `09-A` |
| 55 | [강을 확대했다가 돌아올 때 작은 전체 지도가 다리를 다시 찾는 데 도움이 될까?](55-river-zoom-return.md) | pixel-biosphere + prettymaps | 보통 | `09-B` |
| 70 | [정면이 꼭 맞는 가상 얼굴도 옆으로 돌리면 왜 턱선이 달라질까?](70-head-mesh-turntable.md) | GNM + three.js | 높음 | `X2` |

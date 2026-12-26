# 모바일·기기 연동 · Mac 실험

[전체 실험](../README.md) · [프로젝트별 색인](../projects.md)

휴대전화와 컴퓨터에서 보이는 상태와 입력 결과가 일치하는지 확인한다.
[68](68-rotation-state-trace.md)에서 화면 회전을 먼저 확인하고 [69](69-korean-input-roundtrip.md)에서 한글 입력을 비교한다. [72](72-phone-demo-window-zones.md)의 원래 창 배치 실험은 Windows가 필요하므로 Mac 대체 실험과 구분한다.

번호는 전체 실행 순서다. 표의 제목을 열어 **해당 파일 하나만** 새 저장소에 `LAB.md`로 복사한다.
다른 실험을 먼저 실행할 필요는 없다.

| 번호 | 실험 | 도구 | 준비 부담 | 원래 코드 |
| ---: | --- | --- | --- | --- |
| 68 | [폰을 돌린 뒤 사라진 검색어는 휴대전화에서도 지워졌을까?](68-rotation-state-trace.md) | scrcpy + escrcpy | 높음 | `19-A` |
| 69 | [폰에 ‘화면 미러링 2회’를 넣을 때 손이 덜 가면 오타도 줄까?](69-korean-input-roundtrip.md) | escrcpy + scrcpy | 높음 | `19-B` |
| 72 | [폰을 가로로 돌려도 녹화 화면에 버튼과 설명을 함께 남길 수 있을까?](72-phone-demo-window-zones.md) | PowerToys + scrcpy | 높음 | `19-C` |

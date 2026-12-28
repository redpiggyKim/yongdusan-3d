# 스크립트 안내

영상, 카드뉴스, 썸네일을 만들 때 쓴 코드입니다. 3D 페이지와 원본 자료가 없으면 실행되지 않으므로 방법을 참고하는 용도로 봐 주세요.

## film: 제작 과정 영상 (1920×1080, 24fps)

| 순서 | 파일 | 하는 일 |
|---|---|---|
| 1 | `mkfilm.py` | 3D 페이지 사본에 촬영용 설정을 넣음 |
| 2 | `t.mjs`, `lib.mjs` | 크롬에서 페이지를 열고, 카메라 이동과 화면 저장 기능을 붙임 |
| 3 | `shots.js` | 장면마다 카메라 위치, 시각, 드론·차·배의 움직임을 정함 |
| 4 | `data.html` | 선에서 상자 건물까지 자라는 장면을 그림 |
| 5 | `ren.mjs` | 장면을 한 장씩 렌더링해 JPEG로 저장 |
| 6 | `audio.py` | 내레이션을 장면에 맞추고 음악과 효과음을 만듦 |
| 7 | `comp.py` | 화면 전환, 자막, 수치를 얹어 영상으로 저장 |

실시간으로 화면을 녹화하지 않고 시계를 1/24초씩 넘기며 한 장씩 저장합니다. 그래서 컴퓨터가 느려도 영상이 끊기지 않습니다.

## cards: 카드뉴스 (1080×1350)

- `gen.py`: 카드 2~9번의 HTML을 만듦
- `shot.mjs`: 카드를 PNG로 저장
- `project/Main.dc.html`: 표지이자 공통 틀

## thumbnail

- `thumb.py`: 유튜브 썸네일과 세로 표지에 큰 글자를 얹음

## 필요한 도구

Python(numpy, scipy, opencv-python, Pillow), Node.js(playwright-core, three), Google Chrome, ffmpeg, Pretendard 글꼴

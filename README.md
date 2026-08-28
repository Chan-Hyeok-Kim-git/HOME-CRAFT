# HOME-CRAFT

> 브라우저에서 설계한 LEGO 모델을 ROS 2와 Doosan M0609 협동로봇으로 실제 조립하는 시스템

![ROS 2 Humble](https://img.shields.io/badge/ROS%202-Humble-22314E?logo=ros)
![Python 3.10](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![Robot](https://img.shields.io/badge/Robot-Doosan%20M0609-00A86B)
![License](https://img.shields.io/badge/License-MIT-green)

HOME-CRAFT는 사용자가 웹 기반 3D CAD에서 블록 구조를 설계하면, ROS 2가 설계 데이터를 전달하고 협동로봇이 블록을 순차적으로 조립하는 프로젝트입니다. 단순 좌표 이동만으로 결합하기 어려운 LEGO의 특성을 해결하기 위해 9점 좌표 보정, 인접 블록 분석, 힘 제어, 슬라이딩 삽입, 코너 조립 알고리즘을 적용했습니다.

## System Architecture

<p align="center">
  <img src="docs/assets/system_architecture.png" alt="HOME-CRAFT system architecture" width="760">
</p>

```text
Browser 3D CAD
    │  출력하기
    ▼
lego_cad_web ── /centers (std_msgs/String, JSON) ──▶ lego_build controller
                                                        │
                                                        ├─ 9-point calibration
                                                        ├─ placement history
                                                        ├─ vertical / slide / corner strategy
                                                        └─ compliance + force control
                                                                  │
                                                                  ▼
                                                        Doosan M0609 + gripper
```

## How It Works

1. 사용자가 Three.js 기반 웹 CAD에서 블록의 종류, 방향, 위치를 지정합니다.
2. 웹 UI는 겹침과 지지 여부를 확인하고 설계도를 저장하거나 다시 불러올 수 있습니다.
3. **출력하기**를 누르면 각 블록의 종류와 중심 좌표가 JSON으로 변환되어 `/centers` 토픽으로 발행됩니다.
4. 로봇 제어 노드는 이미 배치된 블록을 제외하고, 낮은 층부터 조립 큐를 만듭니다.
5. 9점 실측값을 이용한 2차 라그랑주 보간으로 격자 좌표를 로봇 좌표로 보정합니다.
6. 주변 블록 상태에 따라 다음 조립 전략 중 하나를 선택합니다.

| 배치 상태 | 조립 전략 | 핵심 동작 |
|---|---|---|
| 인접 블록 없음 | 수직 조립 | 수직 접근 후 힘 제어와 주기 운동으로 체결 |
| 한 축에 인접 블록 존재 | 슬라이딩 조립 | 이웃 블록을 기준면으로 사용해 수평 밀착 후 체결 |
| X·Y 양축에 인접 블록 존재 | 코너 조립 | 대각선 가착 후 X축과 Y축을 순차적으로 밀어 정렬 |

7. 체결 후 좌우 주기 운동과 수직 가압으로 스터드 결합을 마무리합니다.
8. 완료 좌표를 배치 이력에 추가하고 다음 설계를 기다립니다.

<p align="center">
  <img src="docs/assets/flow_chart.png" alt="HOME-CRAFT control flow" width="680">
</p>

## Key Engineering Decisions

### 1. 9-point calibration

이론 격자 간격만 사용했을 때 누적되는 위치 오차를 줄이기 위해 조립판의 9개 지점을 실측하고, 2차 라그랑주 보간으로 목표 좌표를 계산합니다. 회전 자세는 별도의 실측 테이블로 보정합니다.

### 2. Placement-aware assembly

`placed_blocks`에 완료 좌표를 저장하고 네 방향의 이웃을 검사합니다. 동일한 놓기 동작을 반복하는 대신 주변 공간에 맞는 수직·슬라이드·코너 조립을 선택합니다.

### 3. Force-controlled insertion

위치 제어만으로는 스터드가 완전히 결합되지 않았습니다. 최종 제어본은 컴플라이언스 제어 상태에서 수직 가압과 X/Y 주기 운동을 함께 사용합니다.

### 4. Corner recovery

닫힌 코너에서는 대각선 방향으로 가착한 뒤 X축과 Y축을 분리해 정렬합니다. 최종 튜닝에서는 시작 거리 `32 → 36 mm`, 축별 힘 `8 → 10 N`, 유지 시간 `1.2 → 2.0 s`로 변경하고 마지막 수직 체결 힘은 `25 → 20 N`으로 낮췄습니다.

## Repository Structure

```text
HOME-CRAFT/
├── README.md
├── LICENSE
├── src/
│   ├── lego_cad_web/          # Three.js 웹 CAD + /centers 발행 ROS 2 패키지
│   └── lego_build/            # M0609 조립 제어 ROS 2 패키지
│       ├── launch/
│       └── lego_build/homecraft_controller.py
└── docs/
    ├── development-history.md
    ├── source-selection.md
    └── assets/
```

## Requirements

- Ubuntu 22.04 LTS
- ROS 2 Humble
- Python 3.10
- Doosan Robotics M0609
- Doosan ROS 2 packages: `dsr_bringup2`, `DSR_ROBOT2`, `DR_common2`
- 프로젝트에서 사용한 `m0609_rg2_bringup` 패키지와 DO 제어 그리퍼
- 웹 화면에서 Three.js CDN을 불러오기 위한 네트워크 연결

> 실제 로봇 좌표, 사용자 좌표계 `102`, 픽업 위치, 로봇 IP는 사용한 워크셀에서 측정한 값입니다. 다른 환경에서는 반드시 재티칭해야 합니다.

## Build

```bash
source /opt/ros/humble/setup.bash

mkdir -p ~/homecraft_ws/src
cd ~/homecraft_ws/src
git clone <repository-url> HOME-CRAFT

cp -r HOME-CRAFT/src/lego_cad_web .
cp -r HOME-CRAFT/src/lego_build .

cd ~/homecraft_ws
colcon build --symlink-install --packages-select lego_cad_web lego_build
source install/setup.bash
```

## Run

전체 시스템은 다음 명령으로 실행합니다.

```bash
ros2 launch lego_build homecraft.launch.py robot_host:=<ROBOT_IP>
```

웹 서버와 로봇 제어 노드만 별도로 실행하려면 다음 명령을 사용합니다.

```bash
ros2 run lego_cad_web lego_cad_web
ros2 run lego_build homecraft_controller
```

브라우저에서 `http://localhost:8080`에 접속해 설계한 뒤 **출력하기**를 누릅니다. 같은 네트워크에서는 `http://<PC_IP>:8080`으로 접속할 수 있습니다.

### ROS 2 interfaces

| 이름 | 타입 | 방향 | 설명 |
|---|---|---|---|
| `/centers` | `std_msgs/String` | Web → Robot | 블록 종류와 중심 좌표 JSON |
| `/current_block_status` | `std_msgs/String` | Robot → External UI | 현재 조립 중인 블록 정보 |

예시 `/centers` 페이로드:

```json
[[2, [0.5, 0.5, 0]], [2, [2.5, 0.5, 0]]]
```

## Team

| 이름 | 주요 담당 |
|---|---|
| 유상우 | 브라우저 기반 3D LEGO CAD, 설계 저장·불러오기, `/centers` 발행 |
| 방현식 | Pick & Place 초기 설계, 블록 조립 및 힘 제어 실험 |
| 황재문 | 시스템 아키텍처·플로우차트, 좌표 및 배치 방향 로직 정리 |
| 김찬혁 | ROS 2 통합, 9점 좌표 보정, 힘 제어 및 슬라이드·코너 조립 알고리즘 |

## Current Scope

- 웹 CAD는 `1x1`, `1x2`, `2x2`, `2x3` 블록을 설계할 수 있습니다.
- 현재 공개한 로봇 제어 시퀀스와 픽업 지그는 `2x2` 블록을 중심으로 구현·조정되었습니다.
- 실제 로봇과 그리퍼 없이 전체 조립 동작을 재현할 수 있는 시뮬레이터는 포함하지 않았습니다.
- 원본 시연 영상은 약 85 MB이므로 저장소에는 넣지 않았습니다. GitHub 공개 시 Release 또는 외부 영상 링크를 README에 추가하는 방식을 권장합니다.

## Project History and Sources

개발 단계별 변경 내용은 [development-history.md](docs/development-history.md), 새 저장소의 기준본 선정 근거는 [source-selection.md](docs/source-selection.md)에 정리했습니다.

기존 팀 저장소: [science-odysseia/C_3](https://github.com/science-odysseia/C_3)

## License

This project is licensed under the [MIT License](LICENSE).

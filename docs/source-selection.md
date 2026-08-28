# Source Selection

이 저장소는 흩어진 팀 자료와 기존 GitHub 브랜치를 새 구조로 정리한 프로젝트 저장소입니다. 과거 커밋 기록을 새 저장소의 작성 이력처럼 재현하지 않고, 확인한 최종 자료를 기준으로 새 이력을 시작합니다.

## Reference repository

- Repository: <https://github.com/science-odysseia/C_3>
- `Kim-test-branch`: 로봇 제어 및 통합 코드
- `bang`: 초기 Pick & Place, 슬라이드 및 코너 실험 코드
- `JM`: 시스템 아키텍처, 플로우차트, 좌표·배치 방향 자료

## Selected final sources

| 새 저장소 경로 | 기준 자료 | 선정 이유 |
|---|---|---|
| `src/lego_build/lego_build/homecraft_controller.py` | 로컬 `homecraft_5th_day_final.py` / `9points_blocks_corner.py` | 두 로컬 파일의 SHA-256이 동일하며, 기존 GitHub의 최종 0.9 제어 로직보다 이후 조정된 완성본 |
| `src/lego_cad_web/` | `lego_cad_web_named_save_v2.zip` | 웹 CAD, 저장·불러오기, `/centers` 발행이 한 ROS 2 패키지에 포함된 최종 자료 |
| `docs/assets/` | 기존 GitHub `JM` 브랜치 | README에 사용된 시스템 아키텍처와 플로우차트 원본 |

## Excluded files

- `__pycache__`, `.pyc`, VS Code 데이터베이스
- `test copy.py`와 날짜별 중간 실험본
- 다른 프로젝트 자료가 섞인 브랜치 파일
- 85 MB 제출 영상과 원본 MOV 파일

제외한 실험 과정은 `development-history.md`에 핵심 변경만 남겼습니다.

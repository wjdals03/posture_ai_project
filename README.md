# AI 기반 스마트 자세 인식 및 교정 시스템

### AI-Based Smart Posture Recognition & Correction System

FSR 압력센서와 머신러닝을 활용하여 착석 자세를 실시간으로 분류하고, 리니어 액추에이터를 통해 물리적 피드백을 제공하는 의자 부착형 시스템입니다.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Arduino](https://img.shields.io/badge/Arduino-00979D?logo=arduino&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)

## 00. 프로젝트 시연 영상 (Project Demo Video)

[![프로젝트 시연 영상](https://img.youtube.com/vi/_sQZiorrrFU/0.jpg)](https://www.youtube.com/watch?v=_sQZiorrrFU)

▶️ [프로젝트 시연 영상 보기](https://www.youtube.com/watch?v=_sQZiorrrFU)

### 프로젝트 논문 (Research Paper)

📄 [AI 기반 자세 교정 인터렉티브 디바이스 (PDF)](docs/thesis.pdf)

---

## 01. 프로젝트 소개 (Project Overview)

<p align="center"><img src="images/readme/prototype.webp" width="360" alt="최종 시제품"></p>

| 항목          | 내용                                          |
| ------------- | --------------------------------------------- |
| 프로젝트명    | AI 기반 스마트 자세 인식 및 교정 시스템       |
| 프로젝트 유형 | 졸업 프로젝트                                 |
| 개발 기간     | 2026.03 ~ 2026.11 (약 9개월)                  |
| 개발 인원     | 2명                                           |
| 주요 사용자   | 학생, 사무직 종사자 등 장시간 착석하는 사용자 |

### 개발 배경 및 목적

장시간 착석하는 사용자는 잘못된 자세를 유지하더라도 이를 즉시 인지하기 어렵습니다. 본 프로젝트는 AI 기술과 센서, 그리고 물리적 인터렉션을 결
합하여 사용자의 자세를 능동적으로 교정하는 스마트 디바이스를 제안합니다. 단순한 알림을 넘어 사용자의 무의식적인 자세 변화를 감지하고 디바이스의 구조적 반응을 통해 자연스러운 자세 인지와 교정을 실시간으로 유도하는 시스템을 개발하고
자 합니다.

### 주요 특징

- 카메라 없이 FSR 센서 4개의 압력 데이터 활용
- Random Forest 기반 4종 자세 분류
- AI 예측 결과와 하드웨어 제어 연동
- 웹 대시보드를 통한 자세 상태 모니터링
- 기존 의자에 부착할 수 있는 시제품 구현

## 02. 주요 기능 (Key Features)

| 구분      | 주요 기능                                               |
| --------- | ------------------------------------------------------- |
| Hardware  | 압력 데이터 수집, Arduino 기반 모터 제어, 물리적 피드백 |
| Software  | 시리얼 데이터 수신, 전처리, 특징 추출, 자세 분류        |
| AI        | 정상, 구부정, 좌측 기울어짐, 우측 기울어짐 분류         |
| Dashboard | 자세 상태 및 압력 데이터 시각화, 자세 유지 시간 확인    |

## 03. 시스템 구성 (System Architecture)

<p align="center"><img src="images/readme/architecture.webp" width="420" alt="시스템 구성도"></p>

1. FSR 센서 4개에서 압력 데이터를 측정합니다.
2. Arduino UNO의 A0~A3 입력을 통해 센서값을 수집합니다.
3. USB 시리얼 통신으로 Python 프로그램에 데이터를 전달합니다.
4. 전처리 및 특징 추출 후 Random Forest 모델로 자세를 분류합니다.
5. 피드백 조건을 확인하고 Arduino에 제어 명령을 전달합니다.
6. Arduino가 D4~D7 제어 신호를 통해 IBT-2 모터 드라이버와 리니어 액추에이터를 제어합니다.
7. 자세 상태와 압력 데이터를 웹 대시보드에서 확인합니다.

## 04. 하드웨어 구성 (Hardware Configuration)

<p align="center"><img src="images/readme/hardware.webp" width="680" alt="하드웨어 연결 구성도"></p>

| 부품                  | 역할                                       |
| --------------------- | ------------------------------------------ |
| FSR 압력센서 × 4      | 등받이의 압력 분포 측정                    |
| Arduino UNO           | 센서값 수집, 시리얼 통신 및 제어 신호 출력 |
| IBT-2 (BTS7960)       | 리니어 액추에이터 구동 방향 제어           |
| 12V 리니어 액추에이터 | 물리적 자세 교정 피드백 제공               |
| 만능기판 및 저항      | 센서 측정 회로 구성                        |
| 외부 전원             | 액추에이터 구동 전원 공급                  |

|                           실제 제어 회로                           |                         FSR 센서 배치                          |
| :----------------------------------------------------------------: | :------------------------------------------------------------: |
| <img src="images/readme/circuit.webp" width="300" alt="제어 회로"> | <img src="images/readme/fsr.webp" width="300" alt="센서 배치"> |

## 05. 개발 환경 및 기술 스택 (Tech Stack)

| 분류                     | 기술                                          |
| ------------------------ | --------------------------------------------- |
| Programming Language     | Python, Arduino C/C++                         |
| AI / Machine Learning    | scikit-learn, Random Forest                   |
| Data Processing          | NumPy, Pandas, CSV                            |
| Hardware / Communication | Arduino UNO, FSR, IBT-2, USB Serial, PySerial |
| Web Dashboard            | Streamlit                                     |
| Development Tools        | VS Code, Arduino IDE, Git, GitHub             |

## 06. AI 모델 및 데이터 처리 (AI Model & Pipeline)

### 데이터 수집 및 라벨링

FSR 센서 4개에서 수집한 압력 데이터를 자세 유형별로 라벨링하여 학습 데이터셋을 구성합니다.

| Label     | 자세          |
| --------- | ------------- |
| `correct` | 정상 자세     |
| `forward` | 구부정한 자세 |
| `left`    | 좌측 기울어짐 |
| `right`   | 우측 기울어짐 |

전체 40개 수집 세션에서 확보한 4,813개 데이터 행을 모델 학습 및 평가에 활용했습니다.

### 데이터 처리 파이프라인

```mermaid
flowchart LR
    A[FSR 데이터 수집] --> B[라벨링 및 전처리]
    B --> C[33개 특징값 추출]
    C --> D[학습 및 평가 데이터 분리]
    D --> E[Random Forest 학습]
    E --> F[모델 평가 및 저장]
    F --> G[실시간 자세 분류]
```

압력센서 데이터를 전처리하고 압력 분포 및 센서 간 관계를 반영하는 특징값 33개를 추출하여 분류 모델의 입력으로 사용합니다.

### Random Forest 선정 이유

- 여러 센서 특징 사이의 비선형 관계를 학습할 수 있습니다.
- 여러 결정 트리의 예측을 결합하여 단일 트리의 과적합 위험을 줄일 수 있습니다.
- 정형 센서 데이터 기반 다중 클래스 분류에 적용하기 적합합니다.

### 모델 학습 및 평가

학습 데이터와 평가 데이터를 분리하여 모델을 학습하고 분류 성능을 확인합니다. 저장된 모델은 실시간 센서 데이터의 자세 분류에 활용됩니다.

`model/metrics.json`에 기록된 평가 결과입니다.

| 구분                 |             결과 |
| -------------------- | ---------------: |
| 전체 데이터          |          4,813개 |
| 전체 수집 세션       |             40개 |
| 학습 데이터          | 3,851개 (80.01%) |
| 테스트 데이터        |   962개 (19.99%) |
| 테스트 세션          |              8개 |
| Accuracy             |           70.48% |
| Balanced Accuracy    |           81.55% |
| CV Balanced Accuracy |           60.27% |

테스트 세션 ID를 별도로 기록하여 세션 단위 평가 결과를 관리했습니다. 클래스별 재현율의 평균인 Balanced Accuracy를 전체 정확도와 함께 평가했습니다.

#### 최적 하이퍼파라미터

| Parameter          | Value      |
| ------------------ | ---------- |
| `n_estimators`     | 200        |
| `class_weight`     | `balanced` |
| `max_depth`        | `None`     |
| `min_samples_leaf` | 2          |

### 혼동 행렬 (Confusion Matrix)

<p align="center"><img src="images/readme/confusion_matrix.webp" width="600" alt="자세 분류 혼동 행렬"></p>

| 자세          | 정분류 / 실제 데이터 | 재현율 (Recall) |
| ------------- | -------------------: | --------------: |
| 정상 자세     |            100 / 121 |          82.64% |
| 구부정한 자세 |            120 / 120 |         100.00% |
| 좌측 기울어짐 |            233 / 241 |          96.68% |
| 우측 기울어짐 |            225 / 480 |          46.88% |

구부정한 자세와 좌측 기울어짐에서 높은 재현율을 확인했습니다. 우측 기울어짐은 정상 자세 및 좌측 기울어짐으로 오분류되는 사례가 많았습니다. 교차검증 균형 정확도(60.27%)와 테스트 균형 정확도(81.55%)의 차이를 고려하여 일반화 성능을 개선할 필요가 있습니다.

## 07. 피드백 시스템 및 웹 대시보드 (Feedback & Dashboard)

### 자세 교정 피드백 시스템

AI 모델의 실시간 자세 분류 결과를 기반으로 비정상 자세가 지속되면 리니어 액추에이터를 작동시켜 물리적 피드백을 제공합니다.

| 조건                           | 제어 동작                        |
| ------------------------------ | -------------------------------- |
| 센서 측정                      | 1초 간격                         |
| 비정상 자세 감지               | 카운트 1 증가                    |
| 비정상 자세 연속 5회 이상 감지 | 액추에이터 작동 및 카운트 초기화 |
| 정상 자세 또는 압력 입력 없음  | 카운트 초기화                    |
| 피드백 작동 중                 | 자세 데이터 수집 일시 중단       |
| 피드백 종료                    | 자세 데이터 수집 재개            |

비정상 자세는 구부정, 좌측 및 우측 기울어짐을 포함하며, 유형에 관계없이 연속 감지 횟수를 누적합니다.

#### 액추에이터 제어 프로세스

| 단계 | 동작             | 설정 시간 |
| ---- | ---------------- | --------: |
| 1    | 돌출             |       5초 |
| 2    | 돌출 상태 유지   |       2초 |
| 3    | 복귀             |       5초 |
| 4    | 복귀 후 안정화   |       3초 |
| 합계 | 전체 피드백 제어 |      15초 |

연속 감지 기반 제어로 일시적인 자세 변화에 대한 불필요한 피드백을 방지하고, 작동 중 데이터 수집을 중단하여 액추에이터 움직임에 따른 데이터 간섭을 최소화하도록 설계했습니다. 시간은 Arduino 코드의 설정값입니다.

### 웹 대시보드 (Web Dashboard)

Streamlit 기반으로 실시간 자세 상태 및 센서 데이터를 모니터링하고 자세 습관을 분석할 수 있도록 구현했습니다.

![웹 대시보드 실행 화면](images/readme/dashboard.webp)

| 기능                 | 설명                                    |
| -------------------- | --------------------------------------- |
| 실시간 자세 모니터링 | AI 분류 결과 및 예측 확률 표시          |
| 자세 유지 시간       | 마지막으로 기록된 자세의 유지 시간 확인 |
| 자세별 통계          | 자세 분포 및 정상 자세 비율 확인        |
| 자세 불균형 분석     | 자세 불균형 상태 분석                   |
| 압력 데이터 시각화   | FSR 센서 4개의 압력값 및 변화 추이 표시 |
| 피드백 기록          | 피드백 요청 횟수 확인                   |
| 측정 기록            | 시간별 자세 분류 이력 확인              |
| 데이터 모드          | 실제 측정 데이터 및 데모 데이터 지원    |
| 자동 새로고침        | 1초 단위 데이터 갱신                    |

## 08. 프로젝트 파일 구성 (Directory Structure)

```text
posture_ai_project/
├── arduino/posture_control/
│   └── posture_control.ino      # FSR 센서 및 액추에이터 제어
├── dashboard/
│   └── web_dashboard.py         # Streamlit 실시간 모니터링
├── data/
│   ├── graphs/                  # 압력 데이터 시각화
│   ├── posture_labeled.csv      # 자세별 라벨링 학습 데이터
│   ├── posture_log_v2.csv       # 실시간 자세 인식 로그
│   └── system_status.json       # 실시간 시스템 상태
├── images/
│   ├── 11week/                  # 개발 및 테스트 이미지
│   └── readme/                  # README 설명 이미지
├── model/
│   ├── confusion_matrix.png     # 혼동 행렬
│   ├── metrics.json             # 모델 평가 지표
│   ├── posture_model.pkl        # 학습된 Random Forest 모델
│   ├── session_accuracy.csv     # 세션별 정확도
│   └── session_predictions.csv  # 세션별 예측 결과
├── src/
│   ├── collect_data.py          # 원시 센서 데이터 수집
│   ├── collect_labeled_data.py  # 라벨링 데이터 수집
│   ├── feedback_logic.py        # 자세 교정 피드백 제어
│   ├── main.py                  # 시스템 통합 및 실행
│   ├── predict.py               # 실시간 자세 분류
│   ├── preprocess.py            # 전처리 및 특징값 추출
│   ├── serial_utils.py          # Arduino 시리얼 통신
│   ├── train_model_session_balanced.py # 세션 균형 기반 학습
│   └── train_model.py           # Random Forest 학습
├── tests/
│   ├── test_raw_serial.py       # 원시 시리얼 데이터 검증
│   └── test_serial.py           # 시리얼 통신 테스트
├── utils/
│   ├── fix_csv_header.py        # CSV 헤더 수정
│   └── visualize_fsr.py         # FSR 압력 데이터 시각화
├── .gitignore                   # Git 추적 제외 설정
├── README.md                    # 프로젝트 기술 문서
└── requirements.txt             # Python 의존성
```

> 주요 파일 중심으로 정리했으며 자동 생성 캐시, 중간 학습 모델 및 일부 데이터 파일은 생략했습니다.

## 09. 설치 및 실행 방법 (Getting Started)

### 9.1. 라이브러리 설치

프로젝트 최상위 디렉터리에서 필요한 라이브러리를 설치합니다.

```bash
pip install -r requirements.txt
```

### 9.2. 하드웨어 연결 및 Arduino 설정

1. 하드웨어 시스템과 PC를 USB 케이블로 연결합니다.
2. Arduino IDE에서 `arduino/posture_control/posture_control.ino` 파일을 엽니다.
3. Arduino UNO 보드 및 연결된 COM 포트를 확인합니다.
4. Verify를 통해 코드를 검증합니다.
5. Upload를 통해 Arduino에 코드를 업로드합니다.
6. Serial Monitor에서 FSR 센서값이 정상적으로 출력되는지 확인합니다.
7. 확인 후 Serial Monitor를 종료합니다.

### 9.3. Python 메인 시스템 실행

VS Code에서 프로젝트 폴더를 열고 터미널을 2개로 분할합니다. 첫 번째 터미널에서 메인 시스템을 실행합니다.

```bash
python -m src.main --port COM6
```

`COM6`는 개발 환경에서 사용한 포트이며, 실제 연결된 포트 번호로 변경해야 합니다.

### 9.4. 웹 대시보드 실행

메인 시스템이 실행된 상태에서 두 번째 터미널에 다음 명령어를 입력합니다.

```bash
python -m streamlit run dashboard/web_dashboard.py
```

웹 브라우저에서 대시보드가 자동으로 열립니다. 직접 접속할 경우 [http://localhost:8501](http://localhost:8501)을 이용합니다.

### 9.5. 실행 시 주의사항

- Arduino Serial Monitor를 종료한 후 Python 메인 시스템을 실행합니다.
- 실제 연결된 COM 포트 번호를 확인합니다.
- 실시간 모니터링을 위해 메인 시스템과 웹 대시보드를 동시에 실행합니다.

## 10. 팀 구성 및 담당 역할 (Team & Contribution)

### 팀원 1 | 김정민

- Arduino 센서 및 하드웨어 제어
- 시리얼 통신 및 액추에이터 제어
- 자세 교정 피드백 로직 개발
- 웹 대시보드 개발 및 데이터 시각화

### 팀원 2 | 이지윤

- 자세 데이터 수집 및 관리
- 데이터 전처리 및 특징값 추출
- AI 모델 학습 및 정확도 향상
- 실시간 자세 분류 기능 구현 및 성능 분석

### 공동 개발 및 협업 (Collaboration)

- 프로젝트 기획 및 전체 시스템 아키텍처 설계
- 하드웨어 제작 및 제어
- 시리얼 통신 및 피드백 로직 구현
- 하드웨어와 AI 소프트웨어 통합
- 시스템 테스트 및 오류 개선

## 11. 프로젝트 결과 및 향후 개선 방향 (Conclusion & Future Work)

### 최종 구현 결과 (Project Results)

- FSR 압력센서 4개를 활용한 실시간 압력 데이터 수집
- Random Forest 기반 4가지 자세 분류 시스템 구현
- AI 모델 분류 정확도 70.48%, 균형 정확도 81.55% 달성
- 리니어 액추에이터 기반 물리적 자세 교정 피드백 구현
- Streamlit 기반 실시간 자세 모니터링 및 데이터 시각화
- 하드웨어와 AI 소프트웨어를 통합한 시제품 완성

### 기대 효과 (Expected Impact)

- 사용자의 무의식적인 자세 개선 유도
- 장시간 착석으로 인한 신체적 부담 감소
- 실시간 피드백을 통한 올바른 자세 형성 유도
- 데이터 기반 자세 습관 분석 및 자기 관리

### 차별성 및 활용 가능성 (Differentiation & Application)

- 단순 알림이 아닌 물리적 반응 기반 자세 교정 시스템
- 개인별 압력 패턴을 활용한 맞춤형 AI 분석
- 학생 및 사무직 종사자를 위한 자세 관리 제품
- 스마트 가구 및 헬스케어 보조 기기로의 확장 가능성

### 한계점 (Limitations)

- 사용자의 체형, 체중, 착석 위치에 따른 압력 데이터 편차
- 개인별 압력 패턴 차이로 인한 AI 모델의 다중 사용자 적용 한계
- 우측 기울어짐 자세의 상대적으로 낮은 분류 성능
- 장기간 사용에 따른 실제 자세 교정 효과 검증 부족

### 향후 개선 방향 (Future Improvements)

- 사용자별 프로필 및 AI 모델 저장·전환 기능을 통한 다중 사용자 지원
- 다양한 사용자 및 착석 환경의 학습 데이터 확보
- 센서 데이터 보정 및 AI 모델 분류 정확도 향상
- 액추에이터 제어 방식과 물리적 피드백의 안정성 및 편의성 개선
- 장기간 사용 실험을 통한 자세 교정 효과 검증

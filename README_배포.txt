분당·테헤란로 / Render 무료 서버용

현재 데스크톱의 50개 지역 대시보드와 독립된 사본입니다.
기본 대형·적용 비행, 비교표, 현재 모델, 드론 시점, 단절 사건 재생을 포함합니다.
팀 코드 갱신과 시뮬레이션 계산은 서버에서 실행하지 않습니다.

배포
1. 이 폴더의 내용 전체를 별도 GitHub 저장소에 업로드합니다. ZIP 자체를 올리는 방식이 아닙니다.
   render.yaml, requirements.txt, render_start.py가 저장소 최상위에 있어야 합니다.
2. Render에서 New → Blueprint → 해당 저장소 선택 → 무료(Free) 설정 확인 → Deploy.
   직접 Web Service를 만들 경우 Runtime=Python 3, Build=python prepare_data.py && pip install -r requirements.txt,
   Start=python -B render_start.py, Instance=Free, 환경변수 PYTHON_VERSION=3.13.9.
3. 배포된 https://서비스이름.onrender.com/regions 주소로 접속합니다.

로컬 시험: python prepare_data.py 실행 → 의존성 설치 → python -B render_start.py / http://127.0.0.1:10000/regions
Windows 가상환경은 포함하지 않았습니다. Linux 서버가 requirements.txt로 새로 설치합니다.
원본 결과는 배포 파일에 포함되어 서버가 재시작되어도 다시 읽을 수 있습니다.
오랫동안 접속하지 않으면 무료 서버가 잠들며 첫 접속에 대기 시간이 있습니다.
Render 실제 배포 성공 및 여러 사용자 동시접속은 배포 후 추가 확인해야 합니다.

결과 DB는 GitHub 업로드를 위해 gzip으로 무손실 압축했습니다. Render 빌드가 자동으로 복원하고 원본 SHA256을 검사합니다. 추가 시뮬레이션은 없습니다.

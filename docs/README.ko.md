# Open Transit Japan — 초기 알파

서버 없이 사용하는 Python 교통 데이터 처리 도구입니다. GTFS 운행일과 24시 이후 시각 계산, 사용자가 준비한 ODPT JSON 읽기 및 역 이름 추출, CSV→JSON 변환을 제공합니다. 예제는 모두 가상 데이터입니다. 실제 데이터와 API 키는 배포하지 않습니다.

Python 3.10 이상에서 `python -m pip install .`로 설치하고 `python examples/time.py` 또는 `python examples/odpt_station.py`를 실행하세요. 입력과 출력 데이터는 비공개로 보관하세요.

GTFS 검증은 정상 데이터에 대한 오탐 때문에 비활성화했습니다. ODPT API 연결, 전체 GTFS-JP 처리, 시간표 검색은 미구현입니다. 상세 사용법과 제한은 [영문 README](../README.md)를 확인하세요.

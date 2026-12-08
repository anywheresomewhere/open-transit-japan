# Open Transit Japan

대중교통 데이터를 위한 초기 단계의 Python 도구입니다. 서버나 실행 시 외부 의존성 없이 GTFS ZIP의 일부 검사, 24시 이후 시각의 초 변환, CSV에서 JSON으로 변환을 제공합니다. 완전한 GTFS/GTFS-JP 검증기가 아니며 일부 데이터에 대해 오탐이 발생할 수 있습니다. 전체 검증에는 [Canonical GTFS Validator](https://github.com/MobilityData/gtfs-validator)를 사용하세요.

Python 3.10 이상에서 체크아웃 후 `python -m pip install .`로 설치합니다. PyPI에는 아직 배포하지 않았습니다.

- `open-transit-japan time 25:30:00`
- `open-transit-japan validate feed.zip`
- `open-transit-japan csv-to-json input.csv output.json` (출력 파일 덮어쓰기)

검사 종료 코드는 문제 없음 0, 문제 발견 1, 입력 오류 2입니다. 문제가 없어도 전체 사양 준수는 보장되지 않습니다. 큰 입력은 많은 자원을 사용할 수 있으므로 신뢰할 수 있는 데이터만 처리하세요. 데이터 이용 조건은 각 제공자에게 확인하세요. 자세한 내용은 [영문 README](../README.md)를 참고하세요.

ODPT JSON (offline): `open_transit_japan.odpt.read_odpt`, `normalize_odpt_station`; GTFS calendar: `open_transit_japan.calendar.service_runs`.

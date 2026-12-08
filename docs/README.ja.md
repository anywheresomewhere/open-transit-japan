# Open Transit Japan

公共交通データ向けの開発初期の Python ツールです。サーバーや実行時の外部依存はありません。GTFS ZIP の限定的な検査、24時を超える時刻の秒数変換、CSV から JSON への変換に対応します。完全な GTFS/GTFS-JP 検証器ではなく、一部のデータでは誤検出もあります。包括的な検証には [Canonical GTFS Validator](https://github.com/MobilityData/gtfs-validator) をご利用ください。

Python 3.10 以上でチェックアウトから `python -m pip install .` を実行してください。PyPI への公開はまだです。

- `open-transit-japan time 25:30:00`
- `open-transit-japan validate feed.zip`
- `open-transit-japan csv-to-json input.csv output.json`（出力先を上書き）

検査の終了コードは問題なし 0、問題あり 1、入力エラー 2 です。検査に問題がなくても仕様への完全準拠は保証されません。大きな入力は多くの資源を消費するため、信頼できるデータのみ使用してください。データの利用条件は各提供元に確認してください。詳細は [英語 README](../README.md) を参照してください。

ODPT JSON (offline): `open_transit_japan.odpt.read_odpt`, `normalize_odpt_station`; GTFS calendar: `open_transit_japan.calendar.service_runs`.

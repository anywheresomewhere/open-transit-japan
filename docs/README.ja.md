# Open Transit Japan — 初期アルファ

サーバー不要の Python 公共交通データ処理ツールです。GTFS の運行日と24時以降の時刻の計算、利用者が用意した ODPT JSON の読み込みと駅名の抽出、CSV→JSON 変換を提供します。例はすべて架空のデータです。実データや API キーは配布しません。

Python 3.10 以上で `python -m pip install .` を実行し、`python examples/time.py` または `python examples/odpt_station.py` を実行してください。入力と出力データは非公開にしてください。

GTFS 検証は正常なデータの誤検出を避けるため無効です。ODPT API 接続、完全な GTFS-JP 対応、時刻表検索は未実装です。詳細と制限は [英語 README](../README.md) を参照してください。

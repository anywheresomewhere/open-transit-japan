from open_transit_japan.odpt import normalize_odpt_station

station = {"owl:sameAs": "example:station", "odpt:stationTitle": {"ja": "架空駅"}}
print(normalize_odpt_station(station))

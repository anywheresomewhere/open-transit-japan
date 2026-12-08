# AI handoff

2026-12-08: Prepared v0.1.0-alpha locally. Disabled the incomplete GTFS validator because valid GTFS can trigger false errors; removed its CLI and API. Added restrictive data ignores and updated the English, Japanese and Korean documentation. Examples and tests contain invented records only. No source feeds, API responses or secrets are intentionally distributed.

The previous six tests passed before this change. After the change, six tests passed on Python 3.12; both synthetic examples ran and the alpha wheel built successfully. Pattern-based checks and the external preparation report do not replace independent security or license review. Public GitHub repository was empty when checked. The user approved publication subject to final checks; push and release had not yet occurred when this note was committed.

Before push: recheck remote state and review all reachable history and data rights. The owner approved MIT licensing and the anywheresomewhere copyright notice for code they have rights to publish. Alpha intentionally excludes ODPT API access, full GTFS-JP support, timetable search and comprehensive validation. CI across operating systems remains unverified.

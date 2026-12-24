## jellyfin/jellyfin

Tags have two parts since 12.0, e.g. `12.4` (`^\d+\.\d+$`). Before that they were `10.x.y`, and there is no version 11.
`latest` points to the newest release.

A major release comes about once a year, followed by a few minor releases. Minor releases can also migrate the database.
A major can only be rolled back by restoring a config backup.

Policy: major-minor. Last checked 2026-12-22.

## ghcr.io/immich-app/immich-server and immich-machine-learning

Tags are semver with a `v` prefix, e.g. `v4.0.1` (`^v\d+\.\d+\.\d+$`).
Both images must run the same version, so the tag is set once in `immich.env` as `IMMICH_VERSION`.
Renovate updates it with a custom manager in `renovate.json`.
The tag is not pinned by digest, because the two images have different digests.
`release` points to the newest stable release of any major, `v4` to the newest within 4.x. There is no `latest`.

Minor releases come every one to two months, with patches in between. Only the newest version gets fixes.
Majors came about every six months in 2026, each with a migration guide.
Downgrades are not supported, so rolling back means restoring a database backup.

Policy: never automerged. Last checked 2026-12-22.

## ghcr.io/immich-app/postgres

Tags combine the Postgres major and the extension versions, e.g. `14-vectorchord0.4.3-pgvectors0.2.0`
(`^\d+-vectorchord\d+\.\d+\.\d+(-pgvectors\d+\.\d+\.\d+)?$`).
Renovate reads only the leading number as the version, so it never offers new extension versions.
The Immich release notes say when a new extension version is needed.
A new Postgres major needs a data migration, so major updates are disabled and only digest updates arrive.

Policy: semver-high-risk, majors disabled. Last checked 2026-12-22.

## docker.io/valkey/valkey

Tags are semver without a prefix, e.g. `9.2.2` (`^\d+\.\d+\.\d+$`). `9`, `9.2` and `latest` point to the newest matching release.
A new minor comes every few months.

Policy: semver-high-risk. Last checked 2026-12-22.

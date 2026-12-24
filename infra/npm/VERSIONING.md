## jc21/nginx-proxy-manager

Tags are semver without a `v` prefix, e.g. `2.17.1` (`^\d+\.\d+\.\d+$`).
`latest` and `2` point to the newest release. `v3` is an abandoned alpha, not a newer version.

A minor release comes every two to four months, with patches in between.
Release tags are sometimes rebuilt, which shows up as a digest update.
Minors can contain security fixes, but can also break Certbot DNS plugins or migrate the database.
Rolling back means restoring a backup of `/data`, which holds the database and settings.

Policy: semver-high-risk. Last checked 2026-12-22.

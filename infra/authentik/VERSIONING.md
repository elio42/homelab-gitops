## ghcr.io/goauthentik/server

Tags are date versions, e.g. `2026.8.7` (`^\d{4}\.\d{1,2}\.\d+$`).

A new line comes out about every quarter, with patches every few weeks.
authentik only supports upgrading to the next line, starting from the newest patch of the current one. Downgrades are not supported.
If a PR stays open while a new line comes out, Renovate changes it to the newest line, which can skip one.
2026.11 doesn't start without `AUTHENTIK_WEB__BASE_URL` set.

Policy: date-high-risk. Last checked 2026-12-22.

## docker.io/library/postgres

We pin `16-alpine` by digest (`^16-alpine$`).
The tag is rebuilt for Postgres minor releases and base image updates, which arrive as digest updates.
Tag updates are disabled. Authentik supports Postgres 14 to 18, and a major upgrade needs a dump and restore.

Policy: digest updates only, never automerged. Last checked 2026-12-22.

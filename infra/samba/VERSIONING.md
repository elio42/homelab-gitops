## ghcr.io/servercontainers/samba

Version tags combine the Alpine and Samba versions, e.g. `smbd-only-a3.25.1-s4.23.15-r0` (`^smbd-only-a\d+\.\d+\.\d+-s\d+\.\d+\.\d+-r\d+$`).
Renovate can't sort these without a custom rule, so we pin `smbd-only-latest` by digest.
It is rebuilt when Alpine or the Samba package changes, roughly every one to two months.

`smbd-only-latest` stopped updating for three months until an upstream fix on 2026-12-22.
If it gets stuck again, its digest will differ from the newest version tag.

Policy: semver-medium-risk. Last checked 2026-12-22.

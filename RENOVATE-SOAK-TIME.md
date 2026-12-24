## Renovate soak time

Renovate only gets release timestamps from Docker Hub. Images on ghcr.io and lscr.io have none, so `minimumReleaseAge` never passes and they never automerge. Until this is solved, those PRs are merged by hand.

Renovate has no setting that keeps a PR open for N days and then merges it. A `schedule` plus `automergeSchedule` window doesn't give a soak either: inside the window Renovate first updates the branch to the newest version, then merges it in the same run.

### Rejected

- Harbor as a timestamp source. OCI has no push time, Renovate only reads timestamps from Docker Hub, and a proxy cache only fills on pull.
- A custom datasource on the GitHub Packages API. It needs setup per registry and a token.
- A CI job that fails until the soak time has passed. Same idea as below, but worse.

### Idea, not built

A scheduled Action sets a `soak` commit status that stays pending until the PR has been open N days. Age counts from PR creation or Renovate's last rename, not the last commit, because Renovate rebases automerge branches. The templates would set a `soak-Nd` label in place of `minimumReleaseAge`, plus `platformAutomerge: false`, and Renovate still does the merge.

### Docker Hub copies

Switching an image to its Docker Hub copy makes `minimumReleaseAge` work with no extra code. Checked 2026-12-23:

- Same tags and digests: linuxserver/prowlarr, radarr, sonarr, transmission; homeassistant/home-assistant; gethomepage/homepage; seerr/seerr; flaresolverr/flaresolverr; seriousm4x/upsnap.
- esphome/esphome: same tags and the same image, but a different digest. Pin the Docker Hub digest if switching.
- servercontainers/samba: out of date on Docker Hub (`smbd-only-latest` built 2026-07-15, ghcr 2026-12-22). Don't switch.
- No Docker Hub copy: open-webui, kimdre/doco-cd, goauthentik/server, immich (server, machine-learning, postgres), elio42/homelab-backup.

LinuxServer rebuilds every version tag weekly. Docker Hub showed transmission `4.1.5` as pushed on 2026-12-22, so the timestamp restarts each week and any soak longer than 7 days never finishes. Pinning build tags such as `4.1.5-r0-ls377` avoids this, at the cost of one PR per weekly build.

Nothing has been switched yet.

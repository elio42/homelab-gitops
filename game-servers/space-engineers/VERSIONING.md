## devidian/spaceengineers

There are no version tags, only `latest` and `winestaging`.
We pin `winestaging` by digest. `latest` has not been rebuilt since October 2024 and can't run current game builds.
The image is rebuilt only when its Dockerfile changes, sometimes more than a year apart.

The game is not part of the image. SteamCMD updates it on every container start,
so a game update can break the server while the image stays the same.

Policy: semver-low-risk (only digest updates apply). Last checked 2026-12-22.

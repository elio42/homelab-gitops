## itzg/minecraft-server

Tags are date versions, e.g. `2026.12.1` (`^\d{4}\.\d+\.\d+$`). Tags without a Java suffix use the newest Java, which the latest Minecraft needs.
`latest` is built from the main branch, `stable` points to the newest release.
Releases come roughly every two weeks.

`VERSION` is not set, so the server runs the latest Minecraft release on every start, regardless of the image tag.
This compose file is a template and is not deployed.

Policy: date-low-risk. Last checked 2026-12-22.

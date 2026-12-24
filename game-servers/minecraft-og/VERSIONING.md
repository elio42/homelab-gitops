## itzg/minecraft-server

Tags are dates plus a Java version, e.g. `2026.12.1-java17` (`^\d{4}\.\d+\.\d+-java17$`).
`latest` and `java17` are built from the main branch. `stable-java17` points to the newest release.
Releases come roughly every two weeks.

The Java version in the tag has to match the Minecraft `VERSION` (1.20.1 needs Java 17).
Renovate never changes the Java suffix, so moving to a newer Minecraft means changing both by hand.
If itzg stops building Java 17 images, updates stop without any error.

Policy: date-low-risk. Last checked 2026-12-22.

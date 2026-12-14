# Homelab GitOps

The declarative configuration behind [homelab.shadedtoucan.ch](https://homelab.shadedtoucan.ch). It's a single-server homelab built around an immutable OS, GitOps-managed Docker Compose, and zero secrets in Git.

I run this to host my own photos, media, home automations, private communication, spin up the occasional multiplayer game server with friends, and leaving room to experiment without breaking the things I rely on.

## Why It's Built This Way

The goal is a reproducible, low-maintenance server without the operational overhead of Kubernetes. Pushing a change to `main` deploys it; reinstalling from scratch comes down to transpiling one Butane file, mounting the disks, and handing [Doco-CD](https://github.com/kimdre/doco-cd) an [OpenBao](https://openbao.org/) token.

- **Immutable host OS:** [uCore](https://github.com/ublue-os/ucore) (Fedora CoreOS) is configured via [`ucore-autorebase.butane`](ucore-autorebase.butane), keeping the base system (mostly) reproducible and OS updates separate from container state.
- **GitOps for Compose:** Doco-CD polls `main` every 60 seconds, auto-discovers stacks across `infra/`, `apps/`, `game-servers/`, and `dev/`, and updates itself alongside everything else.
- **Zero secrets in Git:** Secrets live in OpenBao and are injected into containers at deploy time.
- **Automated updates:** Renovate pins every container image to a SHA256 digest and automerges low-risk updates once CI checks pass, while keeping major upgrades and core infrastructure behind manual PR review.

## Under the Hood

- **No Kubernetes:** For a single machine, Docker Compose plus Doco-CD gives me GitOps without the overhead of maintaining a cluster.
- **No direct HTTP access to apps:** Proxied applications publish no HTTP ports at all, not even on the home network. Each app sits on its own Docker bridge network owned by Nginx Proxy Manager. So all web traffic goes through centralized TLS termination and stacks stay isolated from each other.
- **Close to upstream Compose files:** Stacks stick closely to each project's official sample file instead of wrapping everything in a custom abstraction, so upstream updates stay straightforward diffs.
- **TPM 2.0 auto-unseal:** OpenBao's static unseal key is sealed to the host's TPM 2.0 chip via `systemd-creds` and decrypted only into RAM on boot, so the server can reboot unattended without plaintext keys sitting on disk.
- **Fail-closed disk mounts:** If the container SSD fails to mount, Docker refuses to start at all (via systemd unit bindings and immutable empty mountpoints). Without that, Docker would quietly create empty folders on the boot drive and boot every database from scratch.

## Documentation

This repository holds the actual config that gets deployed. Architecture decisions, storage and network isolation, bare-metal bootstrapping, OpenBao secret paths, and per-service notes live in the separate documentation repository:

**[github.com/elio42/homelab-docu](https://github.com/elio42/homelab-docu)** hosted at [homelab.shadedtoucan.ch](https://homelab.shadedtoucan.ch)

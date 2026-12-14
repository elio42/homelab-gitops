#!/usr/bin/env python3
"""Validate homelab storage mounts, CONTAINER_DIR propagation, and SELinux labels."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
CATEGORIES = ("infra", "apps", "game-servers", "dev")
# Path variables are written fail-closed: compose refuses to deploy when one is missing.
CONTAINER_DIR_EXPR = "${CONTAINER_DIR:?}"
STORAGE_DIR_EXPR = "${STORAGE_DIR:?}"
CACHE_DIR_EXPR = "${CACHE_DIR:?}"
PATH_VARS = ("CONTAINER_DIR", "STORAGE_DIR", "CACHE_DIR")
# All variables single-sourced in homelab.env (path variables must be absolute paths).
HOMELAB_VARS = PATH_VARS + ("TZ", "APP_UID", "APP_GID")
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

# Explicit exceptions to the standard `${CONTAINER_DIR:?}/<category>/<service>/<vol>` rule.
GLOBAL_ALLOWED_SOURCES = {
    "/etc/localtime",
}
STACK_ALLOWED_SOURCES: dict[str, set[str]] = {
    "infra/doco-cd": {
        "/var/run/docker.sock",
        "/etc/doco-cd/secrets",
        "doco-cd-data",
    },
    "infra/openbao": {
        "/run/openbao/unseal.key",
    },
    "infra/authentik": {
        "/var/run/docker.sock",
    },
    "infra/backup": {
        # Backup is intentionally still on the pre-migration layout; it is being overhauled.
        CONTAINER_DIR_EXPR,
        STORAGE_DIR_EXPR,
        "/var/mnt/backup-array",
        "restic-cache",
    },
    "apps/jellyfin": {
        f"{STORAGE_DIR_EXPR}/Jellyfin_Media",
    },
    "apps/bittorrent": {
        f"{STORAGE_DIR_EXPR}/Jellyfin_Media",
    },
    "apps/media-management": {
        f"{STORAGE_DIR_EXPR}/Jellyfin_Media",
    },
    "apps/homepage": {
        f"{STORAGE_DIR_EXPR}/homepage",
    },
    "dev/jellyfin-dev": {
        f"{STORAGE_DIR_EXPR}/Jellyfin_Media",
    },
    "apps/home-assistant": {
        "/run/dbus",
    },
    "apps/immich": {
        f"{STORAGE_DIR_EXPR}/Immich",
    },
    "infra/samba": {
        f"{STORAGE_DIR_EXPR}/Data",
        CONTAINER_DIR_EXPR,
    },
}

SYSTEM_PREFIXES = (
    "/etc/",
    "/var/run/",
    "/run/",
    "/proc/",
    "/sys/",
    "/dev/",
    "/usr/",
    "/boot/",
    "/lib/",
    "/bin/",
    "/sbin/",
)
PROTECTED_ROOTS = {
    "/",
    "/etc",
    "/var",
    "/var/mnt",
    "/var/mnt/ssd-container",
    "/var/mnt/hdd-storage",
    "/var/cache/containers",
    CONTAINER_DIR_EXPR,
    "${CONTAINER_DIR}",
    STORAGE_DIR_EXPR,
    "${STORAGE_DIR}",
    CACHE_DIR_EXPR,
    "${CACHE_DIR}",
}

# Image tags that move on their own and cannot be tracked by Renovate.
MOVING_TAGS = {"latest", "stable", "main", "master", "edge", "nightly", "rolling"}


def split_volume_spec(spec: str) -> list[str]:
    """Split a short-syntax Compose volume string on ':' outside '${...}'."""
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    i = 0
    while i < len(spec):
        if spec[i : i + 2] == "${":
            depth += 1
            buf.append("${")
            i += 2
            continue
        if spec[i] == "}" and depth > 0:
            depth -= 1
            buf.append("}")
            i += 1
            continue
        if spec[i] == ":" and depth == 0:
            parts.append("".join(buf))
            buf = []
            i += 1
            continue
        buf.append(spec[i])
        i += 1
    parts.append("".join(buf))
    return parts


def iter_compose_files() -> list[tuple[str, str, Path]]:
    """Return (category, service, compose_path) for every stack in the repo."""
    results: list[tuple[str, str, Path]] = []
    for category in CATEGORIES:
        cat_dir = REPO_ROOT / category
        if not cat_dir.is_dir():
            continue
        for stack_dir in sorted(cat_dir.iterdir()):
            if not stack_dir.is_dir():
                continue
            compose_path = stack_dir / "compose.yaml"
            if compose_path.is_file():
                results.append((category, stack_dir.name, compose_path))
    return results


def iter_mounts(compose_path: Path) -> list[tuple[str, str, set[str]]]:
    """Return (service_name, source, opts) for every volume mount in compose.yaml."""
    data = yaml.safe_load(compose_path.read_text()) or {}
    mounts: list[tuple[str, str, set[str]]] = []
    for svc_name, svc in (data.get("services") or {}).items():
        for entry in (svc or {}).get("volumes") or []:
            if isinstance(entry, str):
                parts = split_volume_spec(entry)
                source = parts[0]
                opts = set(parts[2].split(",")) if len(parts) >= 3 and parts[2] else set()
                mounts.append((svc_name, source, opts))
            elif isinstance(entry, dict):
                if entry.get("type") == "tmpfs":
                    continue
                source = str(entry.get("source") or "")
                opts = set()
                if entry.get("read_only"):
                    opts.add("ro")
                selinux = (entry.get("bind") or {}).get("selinux")
                if selinux:
                    opts.add(str(selinux))
                mounts.append((svc_name, source, opts))
    return mounts


def parse_env_keys(env_path: Path) -> list[tuple[str, str]]:
    """Return list of (key, value) pairs defined in a dotenv file."""
    pairs: list[tuple[str, str]] = []
    for raw_line in env_path.read_text().splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        pairs.append((key.strip(), val.strip().strip("\"'")))
    return pairs


def check_mounts() -> list[str]:
    """Verify every mount targets CONTAINER_DIR/<category>/<service>/<vol>, CACHE_DIR/<same>, or an allowlisted source."""
    errors: list[str] = []
    for category, service, compose_path in iter_compose_files():
        stack_key = f"{category}/{service}"
        expected_prefix = f"{CONTAINER_DIR_EXPR}/{category}/{service}/"
        cache_prefix = f"{CACHE_DIR_EXPR}/{category}/{service}/"
        allowed = GLOBAL_ALLOWED_SOURCES | STACK_ALLOWED_SOURCES.get(stack_key, set())

        for svc_name, source, _opts in iter_mounts(compose_path):
            if source in allowed:
                continue

            # Committed read-only config files next to compose.yaml (e.g. ./config.hcl)
            if source.startswith("./"):
                if (compose_path.parent / source).is_file():
                    continue
                errors.append(
                    f"{stack_key} ({svc_name}): relative mount '{source}' must be a committed file in {stack_key}/"
                )
                continue

            if source.startswith(expected_prefix):
                vol_name = source[len(expected_prefix) :]
                if KEBAB_RE.match(vol_name):
                    continue
                errors.append(
                    f"{stack_key} ({svc_name}): volume name '{vol_name}' in '{source}' must be a single kebab-case directory"
                )
                continue

            if source.startswith(cache_prefix):
                vol_name = source[len(cache_prefix) :]
                if KEBAB_RE.match(vol_name):
                    continue
                errors.append(
                    f"{stack_key} ({svc_name}): cache volume name '{vol_name}' in '{source}' must be a single kebab-case directory"
                )
                continue

            errors.append(
                f"{stack_key} ({svc_name}): mount source '{source}' does not match "
                f"'{expected_prefix}<volume-name>' or '{cache_prefix}<cache-name>', and is not allowlisted"
            )
    return errors


def check_data_dir() -> list[str]:
    """Verify homelab.env variables are single-sourced and reachable by every stack using them."""
    errors: list[str] = []
    homelab_env = REPO_ROOT / "homelab.env"
    if not homelab_env.is_file():
        return ["homelab.env is missing at repository root"]

    homelab_pairs = parse_env_keys(homelab_env)
    for var in HOMELAB_VARS:
        values = [v for k, v in homelab_pairs if k == var]
        if len(values) != 1:
            errors.append(f"homelab.env must define {var} exactly once")
        elif var in PATH_VARS and not values[0].startswith("/"):
            errors.append(f"homelab.env must define {var} as an absolute path")

    # Ensure no other .env file defines a shared path variable
    for env_path in sorted(REPO_ROOT.rglob("*.env")) + sorted(REPO_ROOT.rglob(".env")):
        if ".git" in env_path.parts or env_path.resolve() == homelab_env.resolve():
            continue
        defined = {k for k, _ in parse_env_keys(env_path)}
        for var in sorted(defined & set(HOMELAB_VARS)):
            errors.append(f"{env_path.relative_to(REPO_ROOT)}: must not override {var}")

    root_doco = REPO_ROOT / ".doco-cd.yaml"
    docs: list[dict[str, Any]] = [d for d in yaml.safe_load_all(root_doco.read_text()) if d]

    # Map each stack dir to the effective env_files inherited from root .doco-cd.yaml
    stack_env_files: dict[Path, list[str]] = {}
    for doc in docs:
        working_dir = doc.get("working_dir", ".")
        env_map = doc.get("environment") or {}
        for var in sorted(set(env_map) & set(HOMELAB_VARS)):
            errors.append(f".doco-cd.yaml ({working_dir}): must not set {var} in environment")

        base_env_files = list(doc.get("env_files") or [])
        auto = doc.get("auto_discovery")
        auto_enabled = auto is True or (isinstance(auto, dict) and auto.get("enabled"))

        if auto_enabled:
            cat_dir = REPO_ROOT / working_dir
            if cat_dir.is_dir():
                for child in sorted(cat_dir.iterdir()):
                    if child.is_dir() and (child / "compose.yaml").is_file():
                        stack_env_files[child] = base_env_files
        else:
            stack_dir = REPO_ROOT / working_dir
            if (stack_dir / "compose.yaml").is_file():
                stack_env_files[stack_dir] = base_env_files

    for category, service, compose_path in iter_compose_files():
        stack_dir = compose_path.parent
        stack_key = f"{category}/{service}"
        compose_text = compose_path.read_text()
        used_vars = [var for var in HOMELAB_VARS if re.search(r"\$\{" + var + r"[:}]", compose_text)]

        effective_env_files = stack_env_files.get(stack_dir, [])
        nested_doco = stack_dir / ".doco-cd.yaml"
        if nested_doco.is_file():
            nested = yaml.safe_load(nested_doco.read_text()) or {}
            for var in sorted(set(nested.get("environment") or {}) & set(HOMELAB_VARS)):
                errors.append(f"{stack_key}/.doco-cd.yaml: must not override {var} in environment")
            if nested.get("env_files"):
                # In doco-cd, a non-empty nested env_files slice replaces the inherited slice.
                effective_env_files = list(nested["env_files"])

        if not used_vars:
            continue

        resolved = [
            (stack_dir / rel).resolve()
            for rel in effective_env_files
            if (stack_dir / rel).is_file()
        ]
        if homelab_env.resolve() not in resolved:
            errors.append(
                f"{stack_key}: compose.yaml references {', '.join(used_vars)}, but effective env_files "
                f"{effective_env_files} does not resolve to root homelab.env"
            )
    return errors


def check_selinux() -> list[str]:
    """Verify no system directory or top-level data root is mounted with :z or :Z."""
    errors: list[str] = []
    for category, service, compose_path in iter_compose_files():
        stack_key = f"{category}/{service}"
        for svc_name, source, opts in iter_mounts(compose_path):
            if not (opts & {"z", "Z"}):
                continue
            is_system = source in PROTECTED_ROOTS or source.startswith(SYSTEM_PREFIXES)
            if is_system:
                errors.append(
                    f"{stack_key} ({svc_name}): system/root path '{source}' must not use SELinux relabeling (:z/:Z)"
                )
    return errors


def image_tag(image_ref: str) -> str | None:
    """Return the tag of an image reference, or None when it has no tag."""
    ref = image_ref.split("@", 1)[0]
    last = ref.rsplit("/", 1)[-1]
    return last.split(":", 1)[1] if ":" in last else None


def check_naming() -> list[str]:
    """Verify folder/stack/container naming and that image tags are pinnable."""
    errors: list[str] = []

    for category, service, compose_path in iter_compose_files():
        stack_key = f"{category}/{service}"
        if not KEBAB_RE.match(service):
            errors.append(f"{stack_key}: directory name must be kebab-case")

        data = yaml.safe_load(compose_path.read_text()) or {}
        for svc_name, svc in (data.get("services") or {}).items():
            svc = svc or {}
            if not KEBAB_RE.match(svc_name):
                errors.append(f"{stack_key}: service '{svc_name}' must be kebab-case")

            container_name = svc.get("container_name")
            if container_name:
                if not KEBAB_RE.match(container_name):
                    errors.append(f"{stack_key} ({svc_name}): container_name '{container_name}' must be kebab-case")
                else:
                    # Service key == stack name -> `<stack>`, otherwise `<stack>-<service key>`.
                    expected = service if svc_name == service else f"{service}-{svc_name}"
                    if container_name != expected:
                        errors.append(
                            f"{stack_key} ({svc_name}): container_name '{container_name}' must be '{expected}'"
                        )

            image = svc.get("image")
            if not image:
                continue
            if "@sha256:" in image:
                continue  # digest-pinned images are immutable
            tag = image_tag(image)
            if tag is None:
                errors.append(f"{stack_key} ({svc_name}): image '{image}' has no version tag")
            elif tag in MOVING_TAGS:
                errors.append(
                    f"{stack_key} ({svc_name}): image '{image}' uses moving tag '{tag}'; pin it (0.0.0 placeholder)"
                )

        nested = compose_path.parent / ".doco-cd.yaml"
        if nested.is_file():
            deploy = yaml.safe_load(nested.read_text()) or {}
            if deploy.get("name") and deploy["name"] != service:
                errors.append(
                    f"{stack_key}/.doco-cd.yaml: name '{deploy['name']}' must match the directory name '{service}'"
                )

    root_doco = REPO_ROOT / ".doco-cd.yaml"
    category_depends: dict[str, list[str]] = {}
    for doc in yaml.safe_load_all(root_doco.read_text()):
        if not doc:
            continue
        working_dir = doc.get("working_dir")
        name = doc.get("name")
        if name and working_dir and working_dir != "." and name != Path(working_dir).name:
            errors.append(
                f".doco-cd.yaml: name '{name}' must match its working_dir basename '{Path(working_dir).name}'"
            )
        if working_dir:
            category_depends[working_dir] = list(doc.get("depends_on") or [])

    errors.extend(check_depends_on(category_depends))
    return errors


def check_depends_on(category_depends: dict[str, list[str]]) -> list[str]:
    """Every depends_on must name an existing stack, without self references or cycles.

    doco-cd rejects the whole run otherwise, so this is caught in CI instead.
    A stack's nested .doco-cd.yaml depends_on replaces the one inherited from its category.
    """
    errors: list[str] = []
    depends: dict[str, list[str]] = {}
    for category, service, compose_path in iter_compose_files():
        deps = category_depends.get(category, [])
        nested = compose_path.parent / ".doco-cd.yaml"
        if nested.is_file():
            deploy = yaml.safe_load(nested.read_text()) or {}
            if "depends_on" in deploy:
                deps = list(deploy.get("depends_on") or [])
        depends[service] = deps

    for stack, deps in depends.items():
        if len(set(deps)) != len(deps):
            errors.append(f"{stack}: depends_on lists a stack more than once")
        for dep in deps:
            if dep == stack:
                errors.append(f"{stack}: depends_on must not name the stack itself")
            elif dep not in depends:
                errors.append(f"{stack}: depends_on names unknown stack '{dep}'")

    visiting: set[str] = set()
    done: set[str] = set()

    def visit(stack: str, path: list[str]) -> None:
        if stack in done or stack not in depends:
            return
        if stack in visiting:
            cycle = path[path.index(stack):] + [stack]
            errors.append(f"depends_on cycle: {' -> '.join(cycle)}")
            return
        visiting.add(stack)
        for dep in depends[stack]:
            if dep != stack:
                visit(dep, path + [stack])
        visiting.discard(stack)
        done.add(stack)

    for stack in sorted(depends):
        visit(stack, [])
    return errors


CHECKS = {
    "mounts": check_mounts,
    "data-dir": check_data_dir,
    "selinux": check_selinux,
    "naming": check_naming,
}


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] not in CHECKS:
        print(f"Usage: {sys.argv[0]} {{{'|'.join(CHECKS)}}}", file=sys.stderr)
        return 2

    check_name = sys.argv[1]
    errors = CHECKS[check_name]()
    if errors:
        print(f"[FAIL] {check_name} validation found {len(errors)} issue(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"[OK] {check_name} validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

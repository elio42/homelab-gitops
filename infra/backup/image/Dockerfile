FROM alpine:3.25.0@sha256:69447917796609cfd4bc55d0e4989e311549510ca3c5ee4eb768e25dce5f78bc

RUN apk add --no-cache \
    bash \
    curl \
    openssh-client \
    restic \
    tzdata

COPY common.sh backup-containers.sh backup-data.sh /usr/local/bin/
RUN chmod 0755 /usr/local/bin/common.sh /usr/local/bin/backup-containers.sh /usr/local/bin/backup-data.sh

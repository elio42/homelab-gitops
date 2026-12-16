FROM alpine:3.25.1@sha256:deacde40308b959536d03736c06b3d40e090189155a25fe244ec5c606cf9dc2e

RUN apk add --no-cache \
    bash \
    curl \
    openssh-client \
    restic \
    tzdata

COPY common.sh backup-containers.sh backup-data.sh /usr/local/bin/
RUN chmod 0755 /usr/local/bin/common.sh /usr/local/bin/backup-containers.sh /usr/local/bin/backup-data.sh

FROM alpine:3.21.0

LABEL name="selemon-exporter" \
      description="Customized Node Exporter for monitoring Selectel dedicated server metrics" \
      version="0.0.7" \
      author="support@selectel.ru" \
      org.opencontainers.image.source=https://github.com/selectel/selemon-exporter

# Install requires packages
RUN apk add --no-cache \
    bash \
    curl \
    smartmontools \
    supervisor=4.2.5-r5 \
    python3=3.12.12-r0 \
    py3-pip=24.3.1-r0 \
    util-linux \
    && rm -rf /var/cache/apk/*

# Download and install node-exporter
ENV NODE_EXPORTER_VERSION=1.10.2
RUN wget https://github.com/prometheus/node_exporter/releases/download/v${NODE_EXPORTER_VERSION}/node_exporter-${NODE_EXPORTER_VERSION}.linux-amd64.tar.gz && \
    tar xzf node_exporter-${NODE_EXPORTER_VERSION}.linux-amd64.tar.gz && \
    cp node_exporter-${NODE_EXPORTER_VERSION}.linux-amd64/node_exporter /usr/local/bin/ && \
    rm -rf node_exporter-${NODE_EXPORTER_VERSION}.linux-amd64*

# Create directory structure
RUN mkdir -p \
    /var/lib/node_exporter/textfile_collector \
    /etc/supervisor.d \
    /var/log

# Copy config files
COPY etc/node_exporter/web-config.yml /etc/node_exporter/
COPY etc/node_exporter/ssl/* /etc/node_exporter/ssl/
COPY etc/supervisor.d/* /etc/supervisor.d/
COPY etc/supervisord.conf /etc/

# Setting textfile-collector permissions
RUN chown -R nobody:nobody /var/lib/node_exporter


ARG VERSION="0.0.7"
ARG GUSER
ARG GTOKEN
ARG GINDEX

ENV PYTHONUNBUFFERED=1 \
    PYTHONFAULTHANDLER=1 \
    PIP_NO_CACHE_DIR=1


# Create venv and install mon-collector
RUN python3 -m venv /opt/venv && \
    /opt/venv/bin/pip install --no-cache-dir \
    --index-url https://${GUSER}:${GTOKEN}@${GINDEX}/pypi/simple \
    --trusted-host ${GINDEX} \
    mon-collector==${VERSION}

RUN printf '#!/bin/sh\nexec /opt/venv/bin/python -m mon_collector "$@"\n' > /usr/local/bin/mon_collector
RUN chmod +x /usr/local/bin/mon_collector

# Defive default node-exporter port
EXPOSE 9100

# Run via supervisord
CMD ["/usr/bin/supervisord", "-c", "/etc/supervisord.conf"]
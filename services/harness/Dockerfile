FROM python:3.11-slim@sha256:7032841967d07aa3353905945dc186901c89b6b319c61425f4439f677a4a8a34

RUN apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

ARG SAFEPLANE_UID=10001
ARG SAFEPLANE_GID=10001

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends git ca-certificates \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml /app/pyproject.toml
COPY src /app/src

RUN pip install --no-cache-dir . \
    && addgroup --system --gid "${SAFEPLANE_GID}" safeplane \
    && adduser --system --uid "${SAFEPLANE_UID}" --ingroup safeplane --home /nonexistent --no-create-home safeplane \
    && mkdir -p /data/safeplane/publication-remotes \
    && chown -R "${SAFEPLANE_UID}:${SAFEPLANE_GID}" /data/safeplane

ENV PYTHONPATH=/app/src \
    HOME=/tmp/safeplane-home

# Installers and their vendored libraries are not needed by these services.
RUN python -m pip uninstall -y pip setuptools wheel \
    && rm -rf /usr/local/lib/python*/ensurepip /root/.cache

USER ${SAFEPLANE_UID}:${SAFEPLANE_GID}

EXPOSE 8080

CMD ["uvicorn", "harness.main:app", "--host", "0.0.0.0", "--port", "8080"]

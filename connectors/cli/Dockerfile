FROM python:3.11-slim@sha256:7032841967d07aa3353905945dc186901c89b6b319c61425f4439f677a4a8a34 AS builder

RUN apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /build
COPY connectors/common /build/common
COPY connectors/cli /build/cli
RUN python -m pip wheel --no-cache-dir --no-deps --wheel-dir /wheels /build/common /build/cli

FROM python:3.11-slim@sha256:7032841967d07aa3353905945dc186901c89b6b319c61425f4439f677a4a8a34

RUN apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

ARG SAFEPLANE_UID=10001
ARG SAFEPLANE_GID=10001

RUN addgroup --system --gid "${SAFEPLANE_GID}" safeplane \
    && adduser --system --uid "${SAFEPLANE_UID}" --ingroup safeplane --home /nonexistent --no-create-home safeplane
COPY --from=builder /wheels /wheels
RUN python -m pip install --no-cache-dir /wheels/*.whl \
    && rm -rf /wheels

ENV HOME=/tmp/safeplane-home \
    PYTHONDONTWRITEBYTECODE=1

# Installers and their vendored libraries are not needed by these services.
RUN python -m pip uninstall -y pip setuptools wheel \
    && rm -rf /usr/local/lib/python*/ensurepip /root/.cache

USER ${SAFEPLANE_UID}:${SAFEPLANE_GID}

ENTRYPOINT ["safeplane-cli"]

FROM python:3.11-slim

RUN useradd -m -s /bin/bash ctfuser || true
WORKDIR /app

COPY run/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt \
    && rm -f /tmp/requirements.txt

COPY --chown=ctfuser:ctfuser private/ /app/secret/
COPY --chown=ctfuser:ctfuser run/ /app/

RUN mkdir -p /app/secret \
    && chmod +x /app/entrypoint.sh \
    && chown -R ctfuser:ctfuser /app

ENV SECRET_DIR=/app/secret \
    PYTHONUNBUFFERED=1

USER ctfuser

EXPOSE 8080
ENTRYPOINT ["/app/entrypoint.sh"]

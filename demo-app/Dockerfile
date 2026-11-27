# Alpine minimal base image eliminates Debian OS-level container CVEs
FROM python:3.12-alpine

# Upgrade any base Alpine packages to latest security patches
RUN apk update && apk upgrade --no-cache

# Create a non-root user for runtime security
RUN adduser -D -h /home/appuser appuser

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY --chown=appuser:appuser app ./app

USER appuser

EXPOSE 5000

CMD ["python", "-m", "app.main"]
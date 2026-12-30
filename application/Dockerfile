
FROM python:3.14-slim

WORKDIR /app

# Update Debian operating-system packages
RUN apt-get update && \
    apt-get upgrade -y && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Install dependencies and secure package versions in one layer
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir --upgrade \
    "msgpack>=1.2.3" \
    "setuptools>=78.1.1" \
    "urllib3>=2.8.0" && \
    python -m pip uninstall -y pip

COPY app/ ./app/

# we will created non-root user and grp
RUN groupadd --gid 10001 appgroup && \
    useradd --uid 10001 \
    --gid 10001 --no-create-home \
    --shell  /usr/sbin/nologin \
    appuser &&  chown -R appuser:appgroup /app

# we will run this container as non root user
USER 10001:10001

EXPOSE 5000

CMD ["python", "app/app.py"]

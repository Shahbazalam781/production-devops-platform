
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

EXPOSE 5000

CMD ["python", "app/app.py"]

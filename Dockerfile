FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN apt-get update && apt-get install -y gcc build-essential && \
    pip install --no-cache-dir -r /app/requirements.txt && \
    apt-get remove -y gcc build-essential && apt-get autoremove -y && rm -rf /var/lib/apt/lists/*
COPY . /app
ENV PYTHONUNBUFFERED=1
CMD ["python", "orchestrator/main.py"]

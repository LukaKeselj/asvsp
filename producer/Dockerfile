FROM python:3.12-slim
RUN pip install --no-cache-dir requests==2.32.3 confluent-kafka==2.6.1
COPY producer.py /app/producer.py
USER nobody
CMD ["python", "-u", "/app/producer.py"]

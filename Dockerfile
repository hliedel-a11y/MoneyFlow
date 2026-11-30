
FROM python:3.12-slim

WORKDIR /app

COPY src/ /app/src/

RUN touch /app/src/__init__.py
RUN mkdir -p /app/data

ENV PYTHONPATH=/app

CMD ["python", "-m", "src.main"]

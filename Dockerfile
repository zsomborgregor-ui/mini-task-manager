FROM python:3.12-slim

LABEL org.opencontainers.image.source="https://github.com/zsomborgregor-ui/mini-task-manager"

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 TASK_DB=/data/tasks.db

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --uid 10001 --create-home appuser && mkdir /data && chown appuser:appuser /data

COPY app.py .
COPY templates templates
COPY static static

USER appuser
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:create_app()"]
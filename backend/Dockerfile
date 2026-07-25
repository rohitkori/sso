FROM python:3.8-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY Pipfile* ./
RUN pip install --upgrade pip \
    && pip install pipenv \
    && if [ -f Pipfile.lock ]; then \
        pipenv install --system --deploy; \
    else \
        pipenv install --system --skip-lock; \
    fi

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

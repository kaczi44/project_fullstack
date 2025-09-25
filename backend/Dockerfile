FROM python:3.11-slim

WORKDIR /app

# kopiuj plik dependencies
COPY requirements.txt .

# instaluj pakiety
RUN pip install --no-cache-dir -r requirements.txt


# kopiuj resztę kodu
COPY . .

EXPOSE 8000

CMD ["sh", "-c", "alembic upgrade head && uvicorn main:app --host 0.0.0.0 --port 8000 --reload"]

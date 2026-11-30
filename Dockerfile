FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .
COPY src/ ./src/

ENV PORT=8080
EXPOSE 8080

CMD ["sh", "-c", "exec functions-framework --target=processar_csv --host=0.0.0.0 --port=$PORT"]

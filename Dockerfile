FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt
RUN pin install --no-cache-die -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]

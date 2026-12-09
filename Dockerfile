FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY predict.py .
CMD ["sh", "-c", "while true; do python predict.py; sleep 3600; done"]
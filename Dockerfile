FROM python:3.14-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY pipeline.py menu.py ./
COPY models/ ./models/
COPY utils/ ./utils/

CMD ["python", "pipeline.py"]

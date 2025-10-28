FROM python:3.10-slim
RUN apt-get update && apt-get install -y python3-tk
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD ["python", "app/main.py"]

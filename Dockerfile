FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir Flask==3.0.3
COPY src ./src
EXPOSE 5000
CMD ["python", "-m", "src.app"]

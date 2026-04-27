FROM python:3.9-alpine
RUN pip install flask
WORKDIR /app
COPY app.py .
CMD ["python", "-c", "from app import app; app.run(host='0.0.0.0', port=5000)"]

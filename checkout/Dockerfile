FROM python:3.10-slim
WORKDIR /app
COPY checkout.py .
RUN pip install flask requests psycopg2-binary
CMD ["python", "checkout.py"]


FROM python:3.10-slim
WORKDIR /app
COPY cart.py .
RUN pip install flask redis
CMD ["python", "cart.py"]


FROM python:3.11-slim

WORKDIR /app

# Install runtime deps
RUN pip install --no-cache-dir flask requests jsonschema

COPY app.py /app/app.py

EXPOSE 5003

CMD ["python", "app.py", "--listen", "0.0.0.0:5003"]

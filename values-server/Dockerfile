FROM python:3.11-slim

WORKDIR /app

# Install runtime deps
RUN pip install --no-cache-dir flask

COPY app.py /app/app.py

EXPOSE 5002

CMD ["python", "app.py", "--listen"]()

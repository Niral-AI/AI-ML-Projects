# 1. Use a modern, slim Python runtime to match advanced library requirements
FROM python:3.12-slim

# 2. Establish a secure working directory inside the isolated container layer
WORKDIR /app

# 3. Install core system utilities required by heavy scientific packages
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 4. Copy the tracking requirements sheet first to optimize layer caching
COPY requirements.txt /app/requirements.txt

# 5. Execute explicit versioned installations with no lingering cache footprint
RUN pip install --no-cache-dir -r requirements.txt

# 6. Explicitly copy critical production assets into the workspace root
COPY app.py /app/app.py
COPY superkart_model.joblib /app/superkart_model.joblib

# 7. Expose Port 7860 - The explicit gateway mandated by Hugging Face load-balancers
EXPOSE 7860

# 8. Trigger Gunicorn production WSGI worker wrapper with correct closing syntax
CMD ["gunicorn", "-b", "0.0.0.0:7860", "app:app"]

# 1. Use a modern, slim Python runtime to maintain parity with the backend
FROM python:3.12-slim

# 2. Establish a secure working directory
WORKDIR /app

# 3. Copy the dependencies sheet first to optimize Docker layer caching
COPY requirements.txt /app/requirements.txt

# 4. Install the locked frontend packages (Streamlit and Requests)
RUN pip install --no-cache-dir -r requirements.txt

# 5. Explicitly copy Streamlit application script
COPY app.py /app/app.py

# 6. Expose Port 7860 - The explicit gateway mandated by Hugging Face
EXPOSE 7860

# 7. Trigger the Streamlit server with production flags for cloud reverse-proxies
CMD ["streamlit", "run", "app.py", "--server.port=7860", "--server.address=0.0.0.0", "--server.enableXsrfProtection=false", "--server.enableCORS=false"]

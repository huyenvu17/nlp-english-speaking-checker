# Sử dụng Python 3.9 slim image
FROM python:3.9-slim

# Cài đặt system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    gcc \
    g++ \
    libsndfile1 \
    libasound2-dev \
    portaudio19-dev \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Tạo working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Cài đặt Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ src/
COPY run_app.py .

# Tạo thư mục cần thiết
RUN mkdir -p models logs data dataset

# Expose port
EXPOSE 7861

# Chạy ứng dụng
CMD ["python", "run_app.py"]

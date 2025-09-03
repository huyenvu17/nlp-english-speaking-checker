# 🐳 Docker - English Speech-to-Text & Grammar Correction

Ứng dụng AI chuyển đổi giọng nói thành văn bản và tự động sửa lỗi ngữ pháp tiếng Anh - **Phiên bản Docker**.

## 📋 Tổng quan

Dự án này tích hợp hai công nghệ AI tiên tiến:
- **Speech-to-Text (STT)**: Chuyển đổi audio thành text với độ chính xác cao
- **Grammar Error Correction (GEC)**: Tự động phát hiện và sửa lỗi ngữ pháp

**Ưu điểm của Docker:**
- 🚀 **Cài đặt đơn giản**: Không cần cài FFmpeg thủ công
- 🔧 **Môi trường đồng nhất**: Chạy được trên mọi hệ điều hành
- 📦 **Tất cả trong một**: Dependencies, FFmpeg, models đều có sẵn
- 🎯 **Zero-config**: Chỉ cần Docker, không cần setup phức tạp

## ✨ Tính năng

### 🎯 Tính năng chính
- **🎙️ Speech Recognition**: Chuyển đổi giọng nói thành văn bản với độ chính xác ~95%
- **📝 Grammar Correction**: Tự động sửa lỗi ngữ pháp tiếng Anh phổ biến
- **🌐 Web Interface**: Giao diện web thân thiện, dễ sử dụng
- **⚡ Real-time Processing**: Xử lý audio theo thời gian thực

### 🔧 Tính năng bổ sung
- **🐳 Docker Ready**: Chạy trong container với tất cả dependencies
- **📊 Model Fallback**: Tự động chuyển đổi giữa trained và base models
- **🎵 Multi-format Audio**: Hỗ trợ nhiều định dạng audio (.mp3, .wav, .m4a, .flac)
- **🔍 Error Handling**: Xử lý lỗi thông minh với thông báo rõ ràng

## 🤖 Công nghệ sử dụng

### 🧠 AI Models

#### **Speech-to-Text Model**
- **Model**: `openai/whisper-small.en`
- **Framework**: Hugging Face Transformers
- **Parameters**: 244M
- **Optimization**: Tối ưu cho tiếng Anh
- **Download**: Tự động từ Hugging Face Hub

#### **Grammar Correction Model**
- **Model**: `robust-rule-based`
- **Framework**: Rule-based system
- **Parameters**: N/A (36 grammar rules)
- **Architecture**: Pattern matching with regex
- **Capability**: Contractions, capitalization, subject-verb agreement, irregular verbs

### 📦 Dependencies

#### **All Dependencies**
```txt
# Core AI & ML
torch                    # Deep learning framework
transformers             # Hugging Face models (Whisper STT)
# accelerate               # Model optimization (not needed)
# sentencepiece            # Tokenization (not needed)

# Web Interface
gradio                   # Web interface

# Audio Processing
soundfile                # Audio processing
librosa                  # Audio analysis
ffmpeg-python            # Audio conversion
pydub                    # Audio manipulation

# Data Processing
numpy                    # Numerical computing
pandas                   # Data manipulation
scipy                    # Scientific computing
requests                 # HTTP requests

# NLP
nltk                     # Natural language processing

# Development & Notebooks
jupyter                  # Jupyter environment
matplotlib               # Visualization
seaborn                  # Statistical plots
scikit-learn             # Machine learning utilities
tqdm                     # Progress bars
```

#### **System Dependencies**
```txt
ffmpeg                   # Audio processing (system package)
python:3.9-slim          # Base Python image
```

## 🔄 Pipeline

### **End-to-End Workflow**
```
Audio Input → Preprocessing → STT → Post-processing → GEC → Output
     ↓              ↓           ↓           ↓          ↓       ↓
   .wav/.mp3    FFmpeg      Whisper     Text Clean   T5-base  Corrected
   .m4a/.flac   Convert     Model       & Format    Model    Text
```

### **Chi tiết từng bước**

1. **🎵 Audio Input**: Upload file audio (định dạng hỗ trợ)
2. **🔧 Preprocessing**: FFmpeg chuyển đổi sang định dạng phù hợp
3. **🎙️ Speech Recognition**: Whisper model chuyển audio thành text
4. **📝 Text Processing**: Làm sạch và format text
5. **✏️ Grammar Correction**: T5 model sửa lỗi ngữ pháp
6. **📊 Output**: Hiển thị kết quả cuối cùng

## 📈 Model Performance

### **Speech-to-Text (Whisper)**
- **Accuracy**: ~95% cho tiếng Anh rõ ràng
- **Processing Speed**: 30-60 giây cho 1 phút audio
- **Memory Usage**: ~1GB RAM
- **Supported Languages**: Tiếng Anh (tối ưu)

### **Grammar Correction (Rule-based)**
- **Correction Quality**: Tốt cho lỗi ngữ pháp cơ bản và trung bình
- **Processing Speed**: <1 giây cho text dài
- **Memory Usage**: ~50MB RAM
- **Supported Errors**: Contractions, capitalization, subject-verb agreement, irregular verbs

### **Overall System**
- **Total Memory**: ~1GB RAM cho cả hai models
- **Response Time**: 30-60 giây cho 1 phút audio
- **Scalability**: Có thể xử lý file audio dài

## 🔄 Luồng hoạt động (Workflow)

### **1. Khởi động Docker container**
```bash
docker run -p 7861:7861 nlp-english-speaking-checker
```
- ✅ Tự động build image (lần đầu)
- ✅ Cài đặt tất cả dependencies
- ✅ Cài đặt FFmpeg trong container
- ✅ Khởi động web server tại `http://localhost:7861`

### **2. Sử dụng web interface**
1. **Upload Audio**: Chọn file audio từ máy tính
2. **Processing**: Hệ thống tự động xử lý
3. **Results**: Xem kết quả STT và GEC
4. **Download**: Tải kết quả (nếu cần)

### **3. Model Loading Logic**
```
Rule-based Grammar Correction
     ↓
36 grammar rules applied
```

## 🏗️ Cấu trúc dự án

```
nlp-english-speaking-checker/
├── 📁 src/                          # Source code chính
│   ├── 📁 models/                   # AI models
│   │   ├── speech_to_text.py       # Whisper STT wrapper
│   │   ├── grammar_correction.py   # Rule-based GEC wrapper
│   │   └── pipeline.py             # End-to-end pipeline
│   └── 📁 web/                     # Web interface
│       └── app.py                  # Gradio web app
├── 📁 notebooks/                   # Jupyter notebooks
│   └── nlp_english_speaking_checker_experiment.ipynb  # Demo notebook
├── 📁 scripts/                     # Setup scripts
│   └── setup_environment.py       # Environment setup
├── 📄 requirements.txt            # Python dependencies
├── 📁 data/                       # Data storage
├── 📁 dataset/                    # Training dataset
├── 📁 models/                     # Trained models (auto-created)
├── 📁 logs/                       # Application logs (auto-created)
├── 📄 run_app.py                  # Main application runner
├── 📄 Dockerfile                  # Docker configuration
├── 📄 docker-compose.yml          # Docker Compose (optional)
├── 📄 README.md                   # Documentation
└── 📄 .gitignore                  # Git ignore rules
```

### **Mô tả chi tiết**

- **`src/models/`**: Wrapper classes cho AI models (STT + GEC)
- **`src/web/`**: Gradio web interface
- **`notebooks/`**: Demo và experimentation
- **`scripts/`**: Setup và utility scripts
- **`requirements.txt`**: Python package dependencies
- **`data/`**: Thư mục lưu trữ dữ liệu
- **`dataset/`**: Thư mục chứa training dataset
- **`models/`**: Thư mục lưu models (Whisper cache)
- **`logs/`**: Thư mục lưu application logs
- **`Dockerfile`**: Cấu hình Docker image
- **`docker-compose.yml`**: Cấu hình Docker Compose (tùy chọn)

## 🚀 Quy trình cài đặt Docker

### **Bước 1: Cài đặt Docker**

**Windows:**
```bash
# Download Docker Desktop từ https://www.docker.com/products/docker-desktop
# Cài đặt và khởi động Docker Desktop
```

**Linux:**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install docker.io docker-compose
sudo systemctl start docker
sudo systemctl enable docker

# Thêm user vào docker group
sudo usermod -aG docker $USER
# Logout và login lại
```

**macOS:**
```bash
# Download Docker Desktop từ https://www.docker.com/products/docker-desktop
# Cài đặt và khởi động Docker Desktop
```

### **Bước 2: Clone repository**

```bash
# Clone repository
git clone <repository-url>
cd nlp-english-speaking-checker
```

### **Bước 3: Build Docker image**

```bash
# Build Docker image
docker build -t nlp-english-speaking-checker .
```

**Lưu ý:**
- Lần đầu build có thể mất 5-10 phút
- Image size khoảng 2-3GB (bao gồm Whisper model)
- Đảm bảo có kết nối internet ổn định

### **Bước 4: Chạy ứng dụng**

```bash
# Chạy container
docker run -p 7861:7861 nlp-english-speaking-checker
```

**Kết quả:**
- 🌐 Web app khởi động tại: `http://localhost:7861`
- 📱 Mở browser và truy cập URL trên
- 🎙️ Upload audio file để test

### **Bước 5: Sử dụng Docker Compose (tùy chọn)**

```bash
# Chạy với Docker Compose
docker-compose up -d

# Xem logs
docker-compose logs -f

# Dừng container
docker-compose down
```

## 🐳 Docker Configuration

### **Dockerfile**

```dockerfile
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
```

### **docker-compose.yml**

```yaml
version: '3.8'

services:
  nlp-app:
    build: .
    ports:
      - "7861:7861"
    volumes:
      - ./data:/app/data
      - ./models:/app/models
      - ./logs:/app/logs
    environment:
      - PYTHONUNBUFFERED=1
    restart: unless-stopped
```

## 🐛 Troubleshooting

### **Lỗi thường gặp**

**1. Docker not found:**
```bash
# Kiểm tra Docker
docker --version

# Nếu không có, cài đặt theo hướng dẫn trên
```

**2. Port already in use:**
```bash
# Kiểm tra port 7861
netstat -tulpn | grep 7861

# Sử dụng port khác
docker run -p 7862:7861 nlp-english-speaking-checker
```

**3. Build failed:**
```bash
# Xóa image cũ và build lại
docker rmi nlp-english-speaking-checker
docker build --no-cache -t nlp-english-speaking-checker .
```

**4. Memory issues:**
```bash
# Tăng memory cho Docker
# Windows/macOS: Docker Desktop Settings > Resources
# Linux: Tăng swap space
```

**5. Model download chậm:**
- Models được tải tự động lần đầu chạy
- Lần đầu có thể mất 2-5 phút
- Các lần sau sẽ nhanh hơn

### **Error Messages**

- **"Docker not found"**: Cài đặt Docker
- **"Port already in use"**: Sử dụng port khác hoặc dừng service
- **"Build failed"**: Kiểm tra kết nối internet và build lại
- **"Model not found"**: Kiểm tra kết nối internet

## 🔧 Advanced Usage

### **GPU Support (NVIDIA)**

```bash
# Cài đặt nvidia-docker
# Build với GPU support
docker run --gpus all -p 7861:7861 nlp-english-speaking-checker
```

### **Persistent Data**

```bash
# Mount volumes để lưu data
docker run -p 7861:7861 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/models:/app/models \
  -v $(pwd)/logs:/app/logs \
  nlp-english-speaking-checker
```

### **Custom Models**

```bash
# Mount custom models
docker run -p 7861:7861 \
  -v $(pwd)/custom_models:/app/models/gec_trained \
  nlp-english-speaking-checker
```

---

**Made with ❤️ for English learning and NLP research**

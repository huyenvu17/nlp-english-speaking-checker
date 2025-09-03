# 🎙️📝 English Speech-to-Text & Grammar Correction

Ứng dụng AI chuyển đổi giọng nói thành văn bản và tự động sửa lỗi ngữ pháp tiếng Anh.

## 📋 Tổng quan

Dự án này tích hợp hai công nghệ AI tiên tiến:
- **Speech-to-Text (STT)**: Chuyển đổi audio thành text với độ chính xác cao
- **Grammar Error Correction (GEC)**: Tự động phát hiện và sửa lỗi ngữ pháp

Ứng dụng được thiết kế để hỗ trợ học tập và cải thiện kỹ năng tiếng Anh thông qua việc phân tích và sửa lỗi tự động.

## ✨ Tính năng

### 🎯 Tính năng chính
- **🎙️ Speech Recognition**: Chuyển đổi giọng nói thành văn bản với độ chính xác ~95%
- **📝 Grammar Correction**: Tự động sửa lỗi ngữ pháp tiếng Anh phổ biến
- **🌐 Web Interface**: Giao diện web thân thiện, dễ sử dụng
- **⚡ Real-time Processing**: Xử lý audio theo thời gian thực

### 🔧 Tính năng bổ sung
- **📊 Model Fallback**: Tự động chuyển đổi giữa trained và base models
- **🎵 Multi-format Audio**: Hỗ trợ nhiều định dạng audio (.mp3, .wav, .m4a, .flac)
- **📓 Jupyter Integration**: Notebook demo để test từng component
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

### **1. Khởi động ứng dụng**
```bash
python run_app.py
```
- ✅ Kiểm tra environment
- ✅ Tạo thư mục cần thiết
- ✅ Cài đặt FFmpeg (nếu cần)
- ✅ Khởi động web server tại `http://localhost:7861`

### **2. Sử dụng web interface**
1. **Upload Audio**: Chọn file audio từ máy tính
2. **Processing**: Hệ thống tự động xử lý
3. **Results**: Xem kết quả STT và GEC
4. **Download**: Tải kết quả (nếu cần)

### **3. Model Loading Logic**
```
Kiểm tra trained model → Load trained model → Fallback base model
     ↓                        ↓                    ↓
models/gec_trained/    T5 trained model    T5-base model
```

## 🏗️ Cấu trúc dự án

```
nlp-english-speaking-checker/
├── 📁 src/                          # Source code chính
│   ├── 📁 models/                   # AI models
│   │   ├── speech_to_text.py       # Whisper STT wrapper
│   │   ├── grammar_correction.py   # T5 GEC wrapper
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
├── 📄 README.md                   # Documentation
└── 📄 .gitignore                  # Git ignore rules
```

### **Mô tả chi tiết**

- **`src/models/`**: Wrapper classes cho AI models
- **`src/web/`**: Gradio web interface
- **`notebooks/`**: Demo và experimentation
- **`scripts/`**: Setup và utility scripts
- **`requirements.txt`**: Python package dependencies
- **`data/`**: Thư mục lưu trữ dữ liệu
- **`dataset/`**: Thư mục chứa training dataset
- **`models/`**: Thư mục lưu trained models
- **`logs/`**: Thư mục lưu application logs

## 🚀 Quy trình cài đặt

### **Bước 1: Chuẩn bị môi trường**

```bash
# Clone repository
git clone <repository-url>
cd nlp-english-speaking-checker

# Tạo virtual environment
python -m venv venv

# Kích hoạt virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate
```

### **Bước 2: Cài đặt dependencies**

```bash
# Cài đặt tất cả dependencies
pip install -r requirements.txt
```

### **Bước 3: Cài đặt FFmpeg**

**Windows:**
```bash
# Option 1: Chocolatey
choco install ffmpeg

# Option 2: Manual installation
# 1. Download từ https://ffmpeg.org/download.html
# 2. Extract vào C:\ffmpeg
# 3. Thêm C:\ffmpeg\bin vào PATH
```

**Linux:**
```bash
sudo apt update && sudo apt install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

### **Bước 4: Chạy ứng dụng**

```bash
# Chạy web application
python run_app.py
```

**Kết quả:**
- 🌐 Web app khởi động tại: `http://localhost:7861`
- 📱 Mở browser và truy cập URL trên
- 🎙️ Upload audio file để test

### **Bước 5: Test với Jupyter (tùy chọn)**

```bash
# Chạy Jupyter notebook
jupyter notebook notebooks/nlp_english_speaking_checker_experiment.ipynb
```

---

**NLP research**
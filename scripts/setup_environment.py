#!/usr/bin/env python3
"""
Setup script for NLP English Speaking Checker
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def check_ffmpeg():
    """Check if ffmpeg is installed"""
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ ffmpeg is installed")
            return True
    except FileNotFoundError:
        pass
    print("⚠️ ffmpeg not found")
    return False

def install_ffmpeg_windows():
    """Install ffmpeg on Windows"""
    print("📦 Installing ffmpeg on Windows...")
    
    try:
        # Try using chocolatey
        subprocess.run(['choco', 'install', 'ffmpeg', '-y'], 
                     capture_output=True, check=False)
        print("✅ ffmpeg installed via chocolatey")
        return True
    except FileNotFoundError:
        print("⚠️ Chocolatey not found")
        print("📋 Manual installation required:")
        print("1. Download ffmpeg from: https://ffmpeg.org/download.html")
        print("2. Extract to C:\\ffmpeg")
        print("3. Add C:\\ffmpeg\\bin to PATH environment variable")
        print("4. Restart terminal and try again")
        return False

def install_ffmpeg_linux():
    """Install ffmpeg on Linux"""
    print("📦 Installing ffmpeg on Linux...")
    
    try:
        # Try apt (Ubuntu/Debian)
        subprocess.run(['sudo', 'apt', 'update'], capture_output=True, check=False)
        subprocess.run(['sudo', 'apt', 'install', '-y', 'ffmpeg'], 
                     capture_output=True, check=False)
        print("✅ ffmpeg installed via apt")
        return True
    except FileNotFoundError:
        try:
            # Try yum (CentOS/RHEL)
            subprocess.run(['sudo', 'yum', 'install', '-y', 'ffmpeg'], 
                         capture_output=True, check=False)
            print("✅ ffmpeg installed via yum")
            return True
        except FileNotFoundError:
            print("⚠️ Package manager not found")
            return False

def install_ffmpeg_macos():
    """Install ffmpeg on macOS"""
    print("📦 Installing ffmpeg on macOS...")
    
    try:
        # Try using homebrew
        subprocess.run(['brew', 'install', 'ffmpeg'], 
                     capture_output=True, check=False)
        print("✅ ffmpeg installed via homebrew")
        return True
    except FileNotFoundError:
        print("⚠️ Homebrew not found")
        print("📋 Install homebrew first: https://brew.sh/")
        return False

def install_ffmpeg():
    """Install ffmpeg based on operating system"""
    if check_ffmpeg():
        return True
    
    system = platform.system().lower()
    
    if system == 'windows':
        return install_ffmpeg_windows()
    elif system == 'linux':
        return install_ffmpeg_linux()
    elif system == 'darwin':  # macOS
        return install_ffmpeg_macos()
    else:
        print(f"⚠️ Unsupported operating system: {system}")
        return False

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    
    try:
        # Install all requirements
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All requirements installed")
        
        return True
    except Exception as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    
    directories = [
        "models",

        "data/processed",
        "logs",
        "notebooks"
    ]
    
    for dir_path in directories:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        print(f"  ✅ Created: {dir_path}")

def download_nltk_data():
    """Download NLTK data for evaluation"""
    print("📥 Downloading NLTK data...")
    try:
        import nltk
        nltk.download('punkt')
        nltk.download('wordnet')
        print("✅ NLTK data downloaded")
    except Exception as e:
        print(f"⚠️ NLTK download failed: {e}")

def check_dataset():
    """Check if dataset exists"""
    dataset_path = Path("dataset")
    if dataset_path.exists():
        files = list(dataset_path.glob("*.tsv*"))
        if files:
            print(f"✅ Dataset found: {len(files)} files")
            total_size = sum(f.stat().st_size for f in files) / (1024**3)
            print(f"📊 Total size: {total_size:.1f} GB")
        else:
            print("⚠️ Dataset directory exists but no files found")
    else:
        print("⚠️ Dataset directory not found")
        print("💡 Download C4 200M dataset to dataset/ directory")

def main():
    print("🚀 Setting up NLP English Speaking Checker...")
    print("=" * 50)
    
    # Create directories
    create_directories()
    
    # Install requirements
    if not install_requirements():
        print("❌ Failed to install requirements")
        return False
    
    # Install ffmpeg
    if not install_ffmpeg():
        print("⚠️ ffmpeg installation failed - audio processing may not work")
        print("💡 You can still use text-only features")
        print("💡 Manual installation:")
        print("   - Windows: Download from https://ffmpeg.org/download.html")
        print("   - Linux: sudo apt install ffmpeg")
        print("   - macOS: brew install ffmpeg")
    
    # Download NLTK data
    download_nltk_data()
    
    # Check dataset
    check_dataset()
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Quick demo: python run_simple.py")
    print("2. Notebook demo: jupyter notebook notebooks/00_simple_demo.ipynb")
    print("3. Web app: python run_web_app.py")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)

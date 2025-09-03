#!/usr/bin/env python3
"""
Main Application Runner - STT + Grammar Correction
Tích hợp tất cả chức năng vào một script duy nhất
"""

import os
import sys
import subprocess
import platform
from pathlib import Path
import logging
import shutil

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def check_environment():
    """Check if environment is properly setup"""
    logger.info("🔍 Checking environment...")
    
    # Check required directories (requirements directory is not needed at runtime)
    required_dirs = ['src']
    for dir_name in required_dirs:
        if not Path(dir_name).exists():
            raise FileNotFoundError(f"Missing required directory: {dir_name}")
    
    # Check required packages
    try:
        import torch
        import transformers
        import gradio
        logger.info("✅ All required packages are installed")
    except ImportError as e:
        logger.error(f"❌ Missing package: {e}")
        logger.info("💡 Run: pip install -r requirements.txt")
        return False
    
    logger.info("✅ Environment check passed")
    return True

def check_ffmpeg():
    """Check if ffmpeg is installed with better error handling"""
    # Method 1: Try using shutil.which (more reliable)
    ffmpeg_path = shutil.which('ffmpeg')
    if ffmpeg_path:
        logger.info(f"✅ ffmpeg found at: {ffmpeg_path}")
        return True
    
    # Method 2: Try subprocess with shell=True
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                             capture_output=True, text=True, shell=True)
        if result.returncode == 0:
            logger.info("✅ ffmpeg found via subprocess with shell=True")
            return True
    except Exception as e:
        logger.debug(f"ffmpeg check with shell=True failed: {e}")
    
    # Method 3: Try subprocess without shell
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                             capture_output=True, text=True, shell=False)
        if result.returncode == 0:
            logger.info("✅ ffmpeg found via subprocess")
            return True
    except FileNotFoundError:
        pass
    except Exception as e:
        logger.debug(f"ffmpeg check failed: {e}")
    
    # Method 4: Check common ffmpeg paths on Windows
    if platform.system().lower() == 'windows':
        common_paths = [
            r"C:\\ffmpeg\\bin\\ffmpeg.exe",
            r"C:\\Program Files\\ffmpeg\\bin\\ffmpeg.exe",
            r"C:\\Program Files (x86)\\ffmpeg\\bin\\ffmpeg.exe"
        ]
        for path in common_paths:
            if os.path.exists(path):
                logger.info(f"✅ ffmpeg found at: {path}")
                return True
    
    logger.warning("⚠️ ffmpeg not found in PATH or common locations")
    logger.info("💡 Debug info:")
    logger.info(f"   - Current PATH: {os.environ.get('PATH', 'Not set')}")
    logger.info(f"   - Current working directory: {os.getcwd()}")
    return False

def install_ffmpeg():
    """Install ffmpeg if not found"""
    if check_ffmpeg():
        return True
    
    logger.info("🎵 ffmpeg is required for audio processing")
    logger.info("📋 Installing ffmpeg...")
    
    system = platform.system().lower()
    
    if system == 'windows':
        try:
            subprocess.run(['choco', 'install', 'ffmpeg', '-y'], 
                        capture_output=True, check=False)
            logger.info("✅ ffmpeg installed via chocolatey")
            return True
        except FileNotFoundError:
            logger.warning("⚠️ Chocolatey not found")
            logger.info("📋 Manual installation required:")
            logger.info("1. Download ffmpeg from: https://ffmpeg.org/download.html")
            logger.info("2. Extract to C:\\ffmpeg")
            logger.info("3. Add C:\\ffmpeg\\bin to PATH environment variable")
            logger.info("4. Restart terminal and try again")
            return False
    
    elif system == 'linux':
        try:
            subprocess.run(['sudo', 'apt', 'update'], capture_output=True, check=False)
            subprocess.run(['sudo', 'apt', 'install', '-y', 'ffmpeg'], 
                        capture_output=True, check=False)
            logger.info("✅ ffmpeg installed via apt")
            return True
        except FileNotFoundError:
            logger.warning("⚠️ Package manager not found")
            return False
    
    elif system == 'darwin':  # macOS
        try:
            subprocess.run(['brew', 'install', 'ffmpeg'], 
                        capture_output=True, check=False)
            logger.info("✅ ffmpeg installed via homebrew")
            return True
        except FileNotFoundError:
            logger.warning("⚠️ Homebrew not found")
            logger.info("📋 Install homebrew first: https://brew.sh/")
            return False
    
    return False

def create_directories():
    """Create necessary directories"""
    directories = ["models", "logs"]
    for dir_path in directories:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        logger.info(f"✅ Created: {dir_path}")

def setup_environment():
    """Setup environment"""
    logger.info("🚀 Setting up environment...")
    
    try:
        if not check_environment():
            return False
        
        create_directories()
        
        # Install ffmpeg
        if not install_ffmpeg():
            logger.warning("⚠️ ffmpeg installation failed - audio processing may not work")
            logger.info("💡 You can still use text-only features")
        
        # Download NLTK data
        try:
            import nltk
            nltk.download('punkt')
            nltk.download('wordnet')
            logger.info("✅ NLTK data downloaded")
        except Exception as e:
            logger.warning(f"⚠️ NLTK download failed: {e}")
        
        logger.info("✅ Environment setup completed")
        return True
    except Exception as e:
        logger.error(f"❌ Setup failed: {e}")
        return False

def run_web_app():
    """Run web application"""
    logger.info("🌐 Starting web application...")
    
    try:
        from src.web.app import build_interface
        iface = build_interface()
        
        logger.info("✅ Web app started successfully!")
        logger.info("📱 Open your browser at: http://localhost:7861")
        logger.info("🛑 Press Ctrl+C to stop the server")
        
        iface.launch(
            server_name="0.0.0.0",
            server_port=7861,
            share=False,
            show_error=True
        )
    except Exception as e:
        logger.error(f"❌ Web app failed: {e}")
        return False



def main():
    """Main function"""
    logger.info("🎙️📝 Speech to text and Grammar Correction Application")
    logger.info("=" * 50)
    
    # Setup environment
    if not setup_environment():
        logger.error("❌ Environment setup failed. Exiting.")
        return 1
    
    # Run web application directly
    logger.info("🚀 Starting web application...")
    run_web_app()
    
    return 0

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        logger.info("\n🛑 Interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}")
        sys.exit(1)

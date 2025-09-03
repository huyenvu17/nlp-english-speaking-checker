"""
Speech-to-Text Model Wrapper
Enhanced version of the original transcriber.py with additional features
"""

import torch
import time
import logging
from transformers import pipeline
from typing import Optional, Dict, Any
import warnings
import subprocess
import os
import shutil

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SpeechToTextConverter:
    """
    Enhanced Speech-to-Text converter with confidence scoring and error handling.
    Based on the original transcriber.py but with additional features.
    """
    
    def __init__(self, 
                 model_name: str = "openai/whisper-small.en",
                 device: Optional[str] = None,
                 return_timestamps: bool = False):
        """
        Initialize the Speech-to-Text model.
        
        Args:
            model_name: HuggingFace model name
            device: Device to run model on ('cuda', 'cpu', or None for auto)
            return_timestamps: Whether to return word-level timestamps
        """
        self.model_name = model_name
        self.return_timestamps = return_timestamps
        
        logger.info("=== STT MODEL INITIALIZATION ===")
        start_time = time.time()
        
        # Auto-detect device if not specified
        if device is None:
            device = "cuda:0" if torch.cuda.is_available() else "cpu"
        self.device = device
        
        logger.info(f"Initializing model '{model_name}' on device: {device}")
        
        try:
            # Initialize pipeline with error handling
            # Hugging Face pipeline commonly expects an integer device index (0 for CUDA, -1 for CPU)
            device_index = 0 if isinstance(self.device, str) and self.device.startswith("cuda") and torch.cuda.is_available() else (-1 if self.device == "cpu" else self.device)
            self.transcriber = pipeline(
                "automatic-speech-recognition",
                model=model_name,
                device=device_index,
                return_timestamps=return_timestamps
            )
            
            end_time = time.time()
            logger.info(f"Model initialized successfully in {end_time - start_time:.2f} seconds.")
            
        except Exception as e:
            logger.error(f"Failed to initialize model: {str(e)}")
            raise
            
        logger.info("================================")

    def check_ffmpeg(self):
        """Check if ffmpeg is available with better error handling"""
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
        if os.name == 'nt':  # Windows
            common_paths = [
                r"C:\ffmpeg\bin\ffmpeg.exe",
                r"C:\Program Files\ffmpeg\bin\ffmpeg.exe",
                r"C:\Program Files (x86)\ffmpeg\bin\ffmpeg.exe"
            ]
            for path in common_paths:
                if os.path.exists(path):
                    logger.info(f"✅ ffmpeg found at: {path}")
                    # Set environment variable for this session
                    os.environ['FFMPEG_PATH'] = path
                    return True
        
        logger.warning("⚠️ ffmpeg not found in PATH or common locations")
        logger.info("💡 Debug info:")
        logger.info(f"   - Current PATH: {os.environ.get('PATH', 'Not set')}")
        logger.info(f"   - Current working directory: {os.getcwd()}")
        return False

    def _get_ffmpeg_command(self):
        """Get ffmpeg command with proper path"""
        # Check if we have a specific ffmpeg path
        ffmpeg_path = os.environ.get('FFMPEG_PATH')
        if ffmpeg_path and os.path.exists(ffmpeg_path):
            return [ffmpeg_path]
        
        # Try common Windows paths
        if os.name == 'nt':  # Windows
            common_paths = [
                r"C:\ffmpeg\bin\ffmpeg.exe",
                r"C:\Program Files\ffmpeg\bin\ffmpeg.exe",
                r"C:\Program Files (x86)\ffmpeg\bin\ffmpeg.exe"
            ]
            for path in common_paths:
                if os.path.exists(path):
                    return [path]
        
        # Fallback to system PATH
        return ['ffmpeg']

    def transcribe(self, 
                   audio_filepath: str,
                   return_confidence: bool = False) -> Dict[str, Any]:
        """
        Transcribe audio file to text with enhanced output.
        
        Args:
            audio_filepath: Path to audio file
            return_confidence: Whether to return confidence scores
            
        Returns:
            Dictionary containing transcription results
        """
        if audio_filepath is None:
            return {
                "text": "",
                "error": "No audio file provided",
                "processing_time": 0.0
            }
            
        logger.info(f"Processing audio file: {audio_filepath}")
        start_time = time.time()
        
        # Check if ffmpeg is available
        if not self.check_ffmpeg():
            error_msg = "ffmpeg was not found but is required to load audio files from filename"
            logger.error(error_msg)
            return {
                "text": "",
                "error": error_msg,
                "processing_time": 0.0,
                "solution": "Install ffmpeg: python scripts/install_ffmpeg.py"
            }
        
        try:
            # Set ffmpeg path for whisper if found
            ffmpeg_cmd = self._get_ffmpeg_command()
            if len(ffmpeg_cmd) == 1 and ffmpeg_cmd[0] != 'ffmpeg':
                # We have a specific ffmpeg path
                ffmpeg_path = ffmpeg_cmd[0]
                logger.info(f"Using ffmpeg at: {ffmpeg_path}")
                
                # Set environment variable for whisper
                original_path = os.environ.get('PATH', '')
                ffmpeg_dir = os.path.dirname(ffmpeg_path)
                os.environ['PATH'] = ffmpeg_dir + os.pathsep + original_path
                logger.info(f"Updated PATH to include: {ffmpeg_dir}")
            
            # Perform transcription
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                result = self.transcriber(audio_filepath)
            
            # Extract text based on result format
            if isinstance(result, dict):
                text = result.get("text", "")
                chunks = result.get("chunks", [])
            else:
                text = str(result)
                chunks = []
            
            end_time = time.time()
            processing_time = end_time - start_time
            
            logger.info(f"Transcription completed in {processing_time:.2f} seconds.")
            
            # Prepare response
            response = {
                "text": text.strip(),
                "processing_time": processing_time,
                "model_name": self.model_name,
                "device": self.device
            }
            
            # Add timestamps if available
            if self.return_timestamps and chunks:
                response["timestamps"] = chunks
                
            # Add confidence scores if requested and available
            if return_confidence and chunks:
                # Calculate average confidence if available
                confidences = [chunk.get("confidence", 1.0) for chunk in chunks]
                if confidences:
                    response["confidence"] = sum(confidences) / len(confidences)
            
            return response
            
        except Exception as e:
            error_msg = f"Transcription failed: {str(e)}"
            logger.error(error_msg)
            
            # Check if it's an ffmpeg error
            if "ffmpeg" in str(e).lower():
                return {
                    "text": "",
                    "error": error_msg,
                    "processing_time": time.time() - start_time,
                    "solution": "Install ffmpeg and add to PATH, or restart terminal"
                }
            
            return {
                "text": "",
                "error": error_msg,
                "processing_time": time.time() - start_time
            }

    def transcribe_simple(self, audio_filepath: str) -> str:
        """
        Simple transcription method for backward compatibility.
        
        Args:
            audio_filepath: Path to audio file
            
        Returns:
            Transcribed text string
        """
        result = self.transcribe(audio_filepath)
        
        if "error" in result:
            error_msg = f"Error: {result['error']}"
            if "solution" in result:
                error_msg += f" | Solution: {result['solution']}"
            return error_msg
            
        return result["text"]

    def get_model_info(self) -> Dict[str, Any]:
        """
        Get information about the loaded model.
        
        Returns:
            Dictionary with model information
        """
        return {
            "model_name": self.model_name,
            "device": self.device,
            "return_timestamps": self.return_timestamps,
            "gpu_available": torch.cuda.is_available(),
            "gpu_count": torch.cuda.device_count() if torch.cuda.is_available() else 0,
            "ffmpeg_available": self.check_ffmpeg()
        }

    def benchmark(self, audio_filepath: str, num_runs: int = 3) -> Dict[str, float]:
        """
        Benchmark transcription performance.
        
        Args:
            audio_filepath: Path to test audio file
            num_runs: Number of runs for averaging
            
        Returns:
            Performance statistics
        """
        times = []
        
        logger.info(f"Running benchmark with {num_runs} runs...")
        
        for i in range(num_runs):
            result = self.transcribe(audio_filepath)
            if "error" not in result:
                times.append(result["processing_time"])
            else:
                logger.warning(f"Run {i+1} failed: {result['error']}")
        
        if not times:
            return {"error": "All benchmark runs failed"}
        
        return {
            "avg_time": sum(times) / len(times),
            "min_time": min(times),
            "max_time": max(times),
            "num_successful_runs": len(times),
            "num_total_runs": num_runs
        }

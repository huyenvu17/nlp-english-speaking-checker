#!/usr/bin/env python3
"""
Test script for complete pipeline
"""

import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.models.pipeline import STTGECPipeline

def test_pipeline():
    """Test complete pipeline"""
    print("🧪 Testing complete pipeline...")
    
    # Initialize pipeline
    pipeline = STTGECPipeline()
    
    # Test grammar correction only
    test_texts = [
        "im going to the store",
        "cant wait to see you",
        "me and him went there",
        "she dont like it",
        "i have went there",
        "the book is more better",
    ]
    
    print("\n📝 Testing Grammar Correction:")
    for text in test_texts:
        result = pipeline.gec_model.correct(text)
        print(f"Original: {text}")
        print(f"Corrected: {result}")
        print("-" * 50)
    
    # Test pipeline info
    print("\n📊 Pipeline Info:")
    stt_info = pipeline.stt_model.model_name
    gec_info = pipeline.gec_model.get_model_info()
    print(f"STT Model: {stt_info}")
    print(f"GEC Model: {gec_info}")

if __name__ == "__main__":
    test_pipeline()

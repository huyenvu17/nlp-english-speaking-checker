"""
Robust Grammar Error Correction using rule-based approach
"""

import re
from typing import Dict, Optional
import logging

logger = logging.getLogger(__name__)

class GrammarCorrectionModel:
    """
    Robust rule-based grammar correction for production use.
    """
    
    def __init__(self, model_name: str = "robust-rule-based", device: Optional[str] = None):
        self.model_name = model_name
        self.device = device or "cpu"  # Rule-based doesn't need GPU
        
        # Grammar correction rules
        self.rules = [
            # Common grammar fixes
            (r'\b(i)\b', 'I'),  # Capitalize 'i' when alone
            (r'\b(im)\b', "I'm"),  # Fix 'im' -> "I'm"
            (r'\b(ive)\b', "I've"),  # Fix 'ive' -> "I've"
            (r'\b(youre)\b', "you're"),  # Fix 'youre' -> "you're"
            (r'\b(theyre)\b', "they're"),  # Fix 'theyre' -> "they're"
            (r'\b(weve)\b', "we've"),  # Fix 'weve' -> "we've"
            (r'\b(cant)\b', "can't"),  # Fix 'cant' -> "can't"
            (r'\b(dont)\b', "don't"),  # Fix 'dont' -> "don't"
            (r'\b(wont)\b', "won't"),  # Fix 'wont' -> "won't"
            (r'\b(shouldnt)\b', "shouldn't"),  # Fix 'shouldnt' -> "shouldn't"
            (r'\b(wouldnt)\b', "wouldn't"),  # Fix 'wouldnt' -> "wouldn't"
            (r'\b(couldnt)\b', "couldn't"),  # Fix 'couldnt' -> "couldn't"
            (r'\b(havent)\b', "haven't"),  # Fix 'havent' -> "haven't"
            (r'\b(hasnt)\b', "hasn't"),  # Fix 'hasnt' -> "hasn't"
            (r'\b(hadnt)\b', "hadn't"),  # Fix 'hadnt' -> "hadn't"
            (r'\b(isnt)\b', "isn't"),  # Fix 'isnt' -> "isn't"
            (r'\b(arent)\b', "aren't"),  # Fix 'arent' -> "aren't"
            (r'\b(wasnt)\b', "wasn't"),  # Fix 'wasnt' -> "wasn't"
            (r'\b(werent)\b', "weren't"),  # Fix 'werent' -> "weren't"
            (r'\b(doesnt)\b', "doesn't"),  # Fix 'doesnt' -> "doesn't"
            (r'\b(didnt)\b', "didn't"),  # Fix 'didnt' -> "didn't"
            
            # Additional grammar fixes
            (r'\b(me and him)\b', "he and I"),  # Fix subject pronouns
            (r'\b(me and her)\b', "she and I"),
            (r'\b(me and them)\b', "they and I"),
            (r'\b(she dont)\b', "she doesn't"),  # Fix subject-verb agreement
            (r'\b(he dont)\b', "he doesn't"),
            (r'\b(it dont)\b', "it doesn't"),
            (r'\b(they was)\b', "they were"),
            (r'\b(you was)\b', "you were"),
            (r'\b(i have went)\b', "I have gone"),  # Fix irregular verbs
            (r'\b(i have ran)\b', "I have run"),
            (r'\b(i have ate)\b', "I have eaten"),
            (r'\b(more better)\b', "better"),  # Fix double comparatives
            (r'\b(more worse)\b', "worse"),
            (r'\b(most best)\b', "best"),
            (r'\b(most worst)\b', "worst"),
        ]
        
        logger.info("Robust GEC model initialized")

    def correct(self, text: str) -> str:
        """
        Apply robust grammar corrections using rules.
        """
        if not text or text.strip() == "":
            return ""
        
        corrected_text = text
        
        # Apply each rule
        for pattern, replacement in self.rules:
            corrected_text = re.sub(pattern, replacement, corrected_text, flags=re.IGNORECASE)
        
        # Basic sentence capitalization
        if corrected_text and corrected_text[0].islower():
            corrected_text = corrected_text[0].upper() + corrected_text[1:]
        
        # Ensure proper spacing around punctuation
        corrected_text = re.sub(r'\s+([.,!?])', r'\1', corrected_text)
        
        # Fix double spaces
        corrected_text = re.sub(r'\s+', ' ', corrected_text)
        
        # Ensure proper spacing after punctuation
        corrected_text = re.sub(r'([.,!?])([A-Za-z])', r'\1 \2', corrected_text)
        
        return corrected_text.strip()

    def get_model_info(self) -> Dict[str, str]:
        """Get model information"""
        return {
            "model_name": self.model_name,
            "model_type": "rule-based",
            "rules_count": str(len(self.rules)),
            "language": "English only"
        }

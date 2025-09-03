"""
End-to-end Pipeline combining STT and GEC.
"""

from dataclasses import dataclass
from typing import Dict, Any
from .speech_to_text import SpeechToTextConverter
from .grammar_correction import GrammarCorrectionModel

@dataclass
class PipelineResult:
    raw_text: str
    corrected_text: str
    metadata: Dict[str, Any]

class STTGECPipeline:
    def __init__(self,
                 stt_model_name: str = "openai/whisper-small.en",
                 gec_model_name: str = "robust-rule-based"):
        self.stt_model = SpeechToTextConverter(model_name=stt_model_name)
        self.gec_model = GrammarCorrectionModel(model_name=gec_model_name)

    def process_audio(self, audio_file: str) -> PipelineResult:
        stt_result = self.stt_model.transcribe(audio_file)
        raw_text = stt_result.get("text", "") if isinstance(stt_result, dict) else str(stt_result)
        gec_text = self.gec_model.correct(raw_text)

        return PipelineResult(
            raw_text=raw_text,
            corrected_text=gec_text,
            metadata={
                "stt": stt_result,
                "gec_model": self.gec_model.get_model_info()["model_name"],
                "stt_model": self.stt_model.model_name,
            }
        )

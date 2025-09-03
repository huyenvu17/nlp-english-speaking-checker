import gradio as gr
import sys
import os

# Thêm thư mục gốc vào Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.models.pipeline import STTGECPipeline

pipeline = STTGECPipeline()


def stt_gec_interface(audio_file):
    if not audio_file:
        return "", ""
    try:
        result = pipeline.process_audio(audio_file)
        return result.raw_text, result.corrected_text
    except Exception as e:
        return "", f"Error: {e}"


def build_interface():
    return gr.Interface(
        fn=stt_gec_interface,
        inputs=gr.Audio(type="filepath", label="Upload audio file (.wav, .mp3)"),
        outputs=[
            gr.Textbox(label="Transcription"),
            gr.Textbox(label="Grammar-corrected text")
        ],
        title="🎙️ + 📝 English Speech to Text and Grammar Correction",
        description="Upload an English audio file to get transcription and grammar-corrected text.",
        allow_flagging="never"
    )


if __name__ == "__main__":
    iface = build_interface()
    iface.launch(server_name="0.0.0.0", server_port=7861)

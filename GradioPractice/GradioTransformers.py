import gradio as gr
from transformers import pipeline  # ✅ use Hugging Face transformers

# Load pipeline (synchronous)
pipe = pipeline('sentiment-analysis')

def process(text):
    return pipe(text)

demo = gr.Interface(fn=process, inputs="text", outputs="json")
demo.launch()

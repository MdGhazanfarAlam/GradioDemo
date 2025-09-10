import gradio as gr

def welcome(name):
    return f"Welcome to Gradio, {name}!"

with gr.Blocks() as demo:
    gr.Markdown(
    """
        # Hello World!
        start typing below to see the Output.
    """)

    inp = gr.Textbox(placeholder="what is your name?")
    out = gr.Textbox()
    inp.change(welcome,inp , out)

if __name__ == "__main":
    demo.launch()
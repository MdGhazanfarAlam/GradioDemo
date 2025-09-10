import os
import gradio as gr
from dotenv import load_dotenv

# LangChain
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

# Load environment variables
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Initialize LLM
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=GOOGLE_API_KEY)

# Memory for chatbot
memory = ConversationBufferMemory(return_messages=True)

# Conversation chain
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)

# Function for chatbot response
def chat_fn(user_input, history):
    response = conversation.predict(input=user_input)
    history.append((user_input, response))
    return history, history

# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("## 🤖 LangChain + Gradio Chatbot")

    chatbot = gr.Chatbot()
    msg = gr.Textbox(placeholder="Ask me anything...")

    clear = gr.Button("Clear Chat")

    state = gr.State([])

    msg.submit(chat_fn, [msg, state], [chatbot, state])
    clear.click(lambda: ([], []), None, [chatbot, state])

# Run app
if __name__ == "__main__":
    demo.launch()

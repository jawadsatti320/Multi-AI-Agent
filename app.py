import gradio as gr
from agent import run_agent

def chat(user_message: str, history: list):
    if not user_message.strip():
        return "", history

    formatted_history = []
    for user, assistant in history:
        formatted_history.append({"user": user, "assistant": assistant})

    response = run_agent(user_message, formatted_history)
    history.append((user_message, response))
    return "", history

def clear_chat():
    return [], []

with gr.Blocks(
    title="Multi-Tool AI Agent",
    theme=gr.themes.Soft(primary_hue="blue"),
    css="""
    .gradio-container { max-width: 860px !important; margin: auto; }
    .tool-badge { display: inline-block; background: #e8f4f8; color: #1a6b8a;
                  font-size: 12px; padding: 2px 10px; border-radius: 12px; margin: 2px; }
    footer { display: none !important; }
    """
) as demo:

    gr.Markdown("# Multi-Tool AI Agent")
    gr.Markdown("Powered by LangChain + GPT-4o-mini. Ask anything — it searches, calculates, checks weather, and summarizes.")

    with gr.Row():
        for label in ["Web Search", "Calculator", "Weather", "Summarizer"]:
            gr.HTML(f'<span class="tool-badge">{label}</span>')

    chatbot = gr.Chatbot(
        label="Conversation",
        height=460,
        bubble_full_width=False,
        show_copy_button=True,
    )

    with gr.Row():
        msg = gr.Textbox(
            placeholder="Ask me anything... e.g. 'What is the weather in Karachi?' or 'Calculate 15% of 8500'",
            label="",
            scale=9,
            lines=1,
        )
        send_btn = gr.Button("Send", scale=1, variant="primary")

    with gr.Row():
        clear_btn = gr.Button("Clear Chat", size="sm")
        gr.Examples(
            examples=[
                "What is the weather in Karachi right now?",
                "Search: latest news about AI agents in 2025",
                "Calculate: (1500 * 12) + (200 * 52)",
                "Summarize: Artificial intelligence is transforming every industry. From healthcare to finance, AI models are making decisions faster than ever. Companies are investing billions in AI research.",
            ],
            inputs=msg,
            label="Try these examples",
        )

    msg.submit(chat, [msg, chatbot], [msg, chatbot])
    send_btn.click(chat, [msg, chatbot], [msg, chatbot])
    clear_btn.click(clear_chat, outputs=[msg, chatbot])

    gr.Markdown(
        "<div style='text-align:center; color:#888; font-size:12px; margin-top:1rem;'>"
        "Built by Jawad Ahmed — AI Engineer | github.com/jawadsatti320"
        "</div>"
    )

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, share=True)

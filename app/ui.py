import gradio as gr
from app.Story_Generator import generate_story

def create_ui():
    """
    Builds and returns the Gradio UI.
    """
    title = "AI Story Generator"
    description = "Enter a prompt with characters, genre, setting, or a general theme, and let AI craft a short creative story."

    iface = gr.Interface(
        fn=generate_story,
        inputs=gr.Textbox(label="Enter a story prompt", placeholder="e.g. A robot exploring Mars, A village mystery"),
        outputs=gr.Textbox(label="Generated Story"),
        title=title,
        description=description,
        examples=[
            ["A robot exploring Mars"],
            ["A village mystery"],
            ["Friendship between a boy and a talking tree"],
            ["A detective trapped in a dream world"]
        ],
    )
    return iface

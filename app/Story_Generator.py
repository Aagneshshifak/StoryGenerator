from transformers import pipeline

# Load GPT-2 model (small, fast version)
generator = pipeline("text-generation", model="gpt2")

def generate_story(theme: str, max_length: int = 200):
    """
    Generate a short creative story based on the given prompt (characters, genre, setting, or general theme).
    Returns 5-10 sentences of a story.
    """
    if not theme.strip():
        return "Please enter a prompt to inspire the story (e.g., characters, genre, setting, or a general theme)."

    prompt = f"Write a short creative story about {theme}:"
    result = generator(
        prompt, 
        max_length=max_length, 
        num_return_sequences=1, 
        temperature=0.85,
        top_p=0.9,
        repetition_penalty=1.1
    )
    story = result[0]['generated_text']

    # Clean the output (remove repeated prompt text)
    story = story.replace(prompt, "").strip()
    
    # Split into sentences and return 5-10 sentences
    sentences = [s.strip() for s in story.split(".") if s.strip()]
    # Take up to 10 sentences, but at least 5 if available
    num_sentences = min(10, max(5, len(sentences)))
    return ". ".join(sentences[:num_sentences]) + ("." if sentences[:num_sentences] else "")


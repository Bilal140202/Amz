from nim_engine import call_nim

def generate_image_prompts(product):
    prompt = f"Suggest 5 Amazon infographic image ideas for {product.get('title')}"
    return call_nim(prompt)

import requests, os, json

def call_nim(prompt):
    r = requests.post(
        "https://integrate.api.nvidia.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('NVIDIA_API_KEY')}",
            "Content-Type": "application/json"
        },
        json={
            "model": "meta/llama-3.1-70b-instruct",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.6
        }
    )
    return r.json()["choices"][0]["message"]["content"]

def optimize_listing(product, keyword_gaps):
    prompt = f"""
    Optimize Amazon listing for high CTR and conversion.
    Inject missing keywords: {keyword_gaps}
    Return JSON with title, bullets, description, backend_keywords.

    Title: {product.get('title')}
    Bullets: {product.get('bullets')}
    Description: {product.get('description')}
    """
    return json.loads(call_nim(prompt))

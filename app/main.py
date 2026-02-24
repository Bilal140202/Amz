from config import SELLERS
from nim_engine import optimize_listing
from keyword_engine import keyword_gap
from compliance import validate
from image_ai import generate_image_prompts

def process_product(product):
    gaps = keyword_gap(product["title"], [])
    optimized = optimize_listing(product, gaps)

    if validate(optimized["title"]):
        print("Optimized:", optimized["title"])

def main():
    dummy_product = {
        "title": "Sample Product",
        "bullets": ["Feature 1"],
        "description": "Description"
    }

    for seller in SELLERS:
        process_product(dummy_product)

if __name__ == "__main__":
    main()

# Amz - an Amazon listing optimiser (scaffold)

A Python pipeline that rewrites an Amazon product listing with an LLM and checks the result against a few rules. It is a scaffold: the entry point runs on a hardcoded dummy product, and nothing is connected to Amazon's Selling Partner API yet.

## What exists

- `app/nim_engine.py` - calls NVIDIA NIM (`meta/llama-3.1-70b-instruct`) with a prompt that asks for an optimised title, bullets, description and backend keywords, with keyword gaps injected. Returns JSON.
- `app/keyword_engine.py` - keyword gap analysis between a title and target keywords.
- `app/compliance.py` - a banned-claims check over a short list ("cure", "guarantee", "#1", "best seller").
- `app/repricing.py` - undercuts the lowest competitor by 1.00, clamped to a per-seller min and max. Not called from `main.py`.
- `app/image_ai.py` - generates image prompts. Imported but not called.
- `app/performance.py` - performance helpers.
- `app/config.py` - marketplace IDs for IN and US, and a `SELLERS` list with placeholder seller IDs and a price band.
- `.github/workflows/optimize.yml` - runs weekly (Mondays 02:00 UTC) and on demand: installs requirements, then `python app/main.py` with NVIDIA and SP-API secrets from the environment.

## Run it

```bash
pip install -r requirements.txt
export NVIDIA_API_KEY=...        # required by nim_engine
python app/main.py               # prints one optimised dummy title per seller
```

## What it does not do

- No SP-API client, no authentication, no listing updates. The SP-API secrets in the workflow are passed but nothing reads them.
- `SELLERS` holds placeholder IDs (`YOUR_SELLER_ID`), so even the dummy run is not pointed at a real account.
- No persistence, no tests, no error handling around the model call.
- The compliance list is four words long; it is not an Amazon policy checker.

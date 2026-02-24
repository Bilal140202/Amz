import re
from collections import Counter

def extract_keywords(texts):
    words = []
    for t in texts:
        words += re.findall(r'\b[a-zA-Z]{4,}\b', t.lower())
    return Counter(words)

def keyword_gap(own, competitors):
    own_words = set(extract_keywords([own]).keys())
    comp_words = extract_keywords(competitors)
    return list(set(comp_words.keys()) - own_words)[:20]

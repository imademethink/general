import json
import tiktoken
from toon import encode

# token calculation from LLM perspective

# 1. Prepare your data (uniform arrays see the highest savings)
data = {
    "users": [
        {"id": 1, "name": "Alice", "role": "admin", "status": "active"},
        {"id": 2, "name": "Bob", "role": "user", "status": "offline"},
        {"id": 3, "name": "Charlie", "role": "editor", "status": "active"},
        {"id": 4, "name": "Diana"}
    ]
}

# 2. Convert to formats
json_str = json.dumps(data)
toon_str = encode(data)

# 3. Calculate tokens using OpenAI's standard encoding (cl100k_base)
def get_token_count(text: str):
    encoding = tiktoken.get_encoding("cl100k_base")
    return len(encoding.encode(text))

json_tokens = get_token_count(json_str)
toon_tokens = get_token_count(toon_str)

# 4. Output results
savings = json_tokens - toon_tokens
percent_saved = (savings / json_tokens) * 100

print(f"JSON Tokens: {json_tokens}")
print(f"TOON Tokens: {toon_tokens}")
print(f"Exact Savings: {savings} tokens ({percent_saved:.2f}%)")

print("=================================================")
print("=================================================")

import json
from toon import encode


# # 1. Design Philosophy: AI-Native vs. General Purpose
#
# data = {"status": "success", "msg": "Hello World"}
# # JSON: Standard for APIs
# print("JSON: Standard for APIs       ==>" + json.dumps(data))
# # Output: {"status": "success", "data": "Hello World"}
# # TOON: Optimized for LLM prompts
# print("TOON: Standard for LLM prompts==>" + encode(data))
# print("=================================================")
# print("=================================================")



# 2. Token Efficiency: Stripping Syntactic Noise
# TOON removes braces and quotes to save 30–60% on API costs
# JSON (approx 15 tokens): {"id": 1, "user": "admin"}
# TOON (approx 6 tokens): id: 1\nuser: admin





# # 3. Tabular Arrays: Declaring Schema Once
# users = [
#     {"id": 1, "name": "Alice", "role": "admin"},
#     {"id": 2, "name": "Bob", "role": "editor"},
#     ["red", "green", "blue"]
# ]
# print(encode(users))
# print("=================================================")
# print("=================================================")

#
#
#
#
#
#
# # 4. Structural Markers: Brackets vs. Indentation
# nested = {"org": {"dept": {"name": "AI Ops"}}}
# # TOON Output:
# # org:
# #   dept:
# #     name: AI Ops
# print(encode(nested))
# print("=================================================")
# print("=================================================")

#
#
#
#
# # 5. Schema Awareness: Explicit Guardrails
# # Array length is explicit in TOON: tags[3]: ai,python,data
# print(encode({"tags": ["ai", "python", "data"]}))
# print("=================================================")
# print("=================================================")
#
#
#
# 6. LLM Accuracy: Reducing Signal-to-Noise
# Pass TOON string directly into an LLM prompt
# users = [
#     {"id": 1, "name": "Alice", "role": "admin"},
#     {"id": 2, "name": "Bob", "role": "editor"},
#     ["red", "green", "blue"]
# ]
# prompt = f"Extract the user name from this data:\n{encode(users)}"
# print(prompt)
# print("=================================================")
# print("=================================================")
#
#
#
#
# 7. Data Types: Implicit and Explicit Strictness
# Quoting only happens when necessary (e.g., strings containing commas)
# data = {"msg": "Hello, World", "val": 42}
# print(encode(data))
# # Output: msg: "Hello, World"\nval: 42
# print("=================================================")
# print("=================================================")
#
#
#
#
#
#
# # 9. Tooling and Maturity: Native vs. Specialized
# # JSON is built-in; TOON requires a specialized parser
#
#
#
#
#
#
# 10. Complexity Trade-offs: Uniformity vs. Nesting
# TOON loses its tabular edge with non-uniform mixed arrays.
# Mixed types force TOON into a less efficient list format with '-' markers
mixed = [
         {"id": 1}, "text only", {"active": True},
         {"id": 2}, "text new", {"active": False}
]
print(encode(mixed))
print("=================================================")
print("=================================================")


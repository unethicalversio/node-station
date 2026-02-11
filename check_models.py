import google.generativeai as genai

# Your Key
genai.configure(api_key="AIzaSyDkoeCCwjgkb4R47vk-8lSscXOQBj2rhlY")

print("--- AVAILABLE MODELS ---")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"Name: {m.name}")
except Exception as e:
    print(f"Error: {e}")
print("------------------------")

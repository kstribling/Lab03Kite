"""
import google.generativeai as genai

genai.configure(api_key="AIzaSyC5nTlEr6WXsGQ6bkDfiVesDWYGzWemx5U")

for model in genai.list_models():
    print(model.name)

    """

import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY_HERE")

models = genai.list_models()

for m in models:
    print(m.name, m.supported_generation_methods)

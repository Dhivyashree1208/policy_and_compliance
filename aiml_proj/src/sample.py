import google.generativeai as genai
genai.configure(api_key="AIzaSyA0PFsw7s0euN4iBEq3sIHqB0Vner-oVg8")

models = genai.list_models()
for m in models:
    print(m.name)


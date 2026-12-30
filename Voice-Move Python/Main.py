# This is the main source code file for the app-(name not finalised)
import google.generativeai as gemini
import os

# Read the API key from the environment, never from the code
api_key = os.environ.get("GEMINI_API_KEY", "").strip()
if not api_key:
    raise SystemExit(
        "GEMINI_API_KEY is not set. Create a key at https://aistudio.google.com/apikey "
        "and set it before running this script (see the README)."
    )
gemini.configure(api_key=api_key)

# Initialize the model
model = gemini.GenerativeModel('gemini-2.5-flash')

# Generate text
question=input('What do You Want To Ask: ')
response = model.generate_content(question)
print('Ans\n',response.text)

import google.generativeai as genai

genai.configure(api_key="AIzaSyDCMIIeGTpibWLFdEVAVUBIOwV7oWxPvtM")

print("Available models:")
for m in genai.list_models():
    print(m.name)

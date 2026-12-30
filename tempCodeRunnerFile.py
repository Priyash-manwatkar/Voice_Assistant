 else:
        # ai request
       word= c.lower()
       response = ollama.chat(
        model="llama3.2",
         messages=[
          {
            "role": "user",
            "content": c.lower()
        }]
)

    speak(response["message"]["content"])
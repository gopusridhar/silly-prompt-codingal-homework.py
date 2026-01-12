from openai import OpenAI

client = OpenAI(api_key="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")

def generate_response(prompt):
  response = client.chat.completions.create(
      model="gpt-4o-mini",
      messages=[
          {"role": "user", "content": prompt}
      ]
  )
  return response.choices[0].message.content

def silly_prompt():
  print("Welcome to the AI Prompt Engineering Tutorial!")
  print("In this activity, we will learn about **Clarity an Specificity** and **Contextual Information** in crafting prompts for AI.")
  print("\nPlease enter a vauge prompt, making it more specific, and then adding context.")

  vauge_prompt=input("\nPlease enter a vauge prompt(e.g., 'Tell me about technology'): ")

  print(f"\nYour vauge prompt: {vauge_prompt}")
  vauge_response=generate_response(vauge_prompt)
  print("\nAI's response to the vauge prompt:")
  print(vauge_response)

  specific_prompt=input("\nNow, make the prompt more specific (e.g., 'Explain how AI works in self-driving cars'): ")

  print(f"\nYour specific prompt: {specific_prompt}")
  specific_response=generate_response(specific_prompt)
  print("\nAI's response to the specific prompt:")
  print(specific_response)

  contextual_prompt=input("\nNow, add context to your specific prompt (e.g., 'Given the advancements in autonomous vehicles, explain how AI is used in self-driving cars to make real-time driving decisions'): ")

  print(f"\nYour contextual prompt: {contextual_prompt}")
  contextual_response=generate_response(contextual_prompt)
  print(f"\nAI's response to the contextual prompt:")
  print(contextual_response)

  print("\n---Reflection---")
  print("1. How did the AI's response change when the prompt was made more specific?")
  print("2. How did the AI's response improve with the added context?")
  print("3. Which prompt produced the most relevant and tailored response? Why?")

silly_prompt()

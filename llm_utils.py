import os

def generate_answer(query, relevant_chunks, api_key, provider):
    """Generates an answer using the selected API provider (OpenAI, Groq, or Gemini)."""
    if not api_key:
        return f"⚠️ Error: Please enter a valid API key for {provider} in the sidebar."
        
    context_str = "\n\n".join(
        [f"[Page {c['page']}]: {c['text']}" for c in relevant_chunks]
    )
    
    prompt = f"""You are an accurate PDF research assistant. Answer the user's question using ONLY the provided context snippets below. 
If the answer cannot be found in the context, state clearly: "I could not find the answer to this question in the uploaded document."

CONTEXT SNIPPETS:
{context_str}

USER QUESTION:
{query}
"""

    try:
        # --- OPTION 1: GROQ (Free & Fast) ---
        if provider == "Groq (Free/Llama 3)":
            from groq import Groq
            client = Groq(api_key=api_key)
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "You are a helpful document assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2
            )
            return response.choices[0].message.content

        # --- OPTION 2: GOOGLE GEMINI (Free Tier Available) ---
        elif provider == "Google Gemini":
            from google import genai
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
            )
            return response.text

        # --- OPTION 3: OPENAI ---
        elif provider == "OpenAI":
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful document assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2
            )
            return response.choices[0].message.content

    except Exception as e:
        return f"⚠️ **{provider} Error:** {str(e)}"
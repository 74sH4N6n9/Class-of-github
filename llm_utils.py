import os
from openai import OpenAI

def generate_answer(query, relevant_chunks, api_key):
    """Generates an answer using OpenAI GPT-4o-mini based ONLY on provided context."""
    client = OpenAI(api_key=api_key)
    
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
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful and concise document assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )
    
    return response.choices[0].message.content
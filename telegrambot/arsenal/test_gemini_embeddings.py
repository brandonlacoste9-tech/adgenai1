import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env
load_dotenv()

def test_gemini_embedding():
    print("🐝 Initializing Imperial Knowledge Test...")
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ ERROR: GEMINI_API_KEY not found in environment.")
        return

    # Configure Gemini API
    genai.configure(api_key=api_key)
    
    test_text = "The Maximus Empire is a sovereign digital ecosystem built for Quebec, expanding globally via Colony OS."
    
    print(f"\nTarget Text: '{test_text}'")
    print("Generating embedding using models/text-embedding-004...")
    
    try:
        result = genai.embed_content(
            model="models/text-embedding-004",
            content=test_text,
            task_type="retrieval_document",
            title="Maximus Core Identity"
        )
        
        embedding_vector = result.get('embedding', [])
        dimensions = len(embedding_vector)
        
        if dimensions > 0:
            print(f"\n✅ SUCCESS! Embedding generated successfully.")
            print(f"🔸 Dimensions: {dimensions} (Expected: 768)")
            print(f"🔸 Sample points: {embedding_vector[:5]}...")
        else:
            print("\n❌ FAILED: The embedding vector was empty.")
            
    except Exception as e:
        print(f"\n❌ FAILED: An error occurred while contacting the Gemini API.")
        print(f"Details: {str(e)}")

if __name__ == "__main__":
    test_gemini_embedding()

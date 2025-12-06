import os
import sys
from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, RateLimitError, APIConnectionError

# 1. Load the key from .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Add this debug line
print(f"Debug Raw Key: {repr(api_key)}")

if not api_key:
    print("❌ Error: 'OPENAI_API_KEY' not found in environment variables.")
    sys.exit(1)

print(f"Testing key: {api_key[:8]}...{api_key[-4:]}")

# 2. Initialize Client
client = OpenAI(api_key=api_key)

try:
    # 3. Attempt a minimal, zero-cost request (Listing models)
    # If this works, the key is valid and the account is active.
    client.models.list()
    
    # 4. Attempt a tiny token generation to verify write access/quota
    # (Listing models sometimes works even with 0 credits, so this double-checks)
    client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Test"}],
        max_tokens=1
    )
    
    print("✅ SUCCESS: Key is valid and has active credits/quota.")

except AuthenticationError:
    print("🚫 FAILED: Invalid API Key. Please check the characters.")

except RateLimitError:
    print("⚠️  QUOTA EXCEEDED: The key is valid, but you have no credits left or have hit your limit.")

except APIConnectionError:
    print("🔌 NETWORK ERROR: Could not connect to OpenAI. Check your internet.")

except Exception as e:
    print(f"❌ UNEXPECTED ERROR: {e}")
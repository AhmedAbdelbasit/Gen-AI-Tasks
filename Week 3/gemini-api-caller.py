from dotenv import load_dotenv
import os
from google import genai

# Reads the .env file and loads GEMINI_API_KEY into os.environ
load_dotenv()

# Gemini 3.8 Flash Paid Tier pricing (per 1,000,000 tokens, through Dec 31, 2026)
INPUT_PRICE_PER_1M = 0.75
OUTPUT_PRICE_PER_1M = 3.75  # Applies to both response and thinking tokens

# Automatically uses GEMINI_API_KEY from the environment
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain how DNS resolution works in three bullet points with maxiumum 50 words total."
)

print(response.text)

# 3. Extract and report token counts
usage = response.usage_metadata
input_tokens = usage.prompt_token_count or 0
output_tokens = usage.candidates_token_count or 0
thinking_tokens = usage.thoughts_token_count or 0
billable_output_tokens = output_tokens + thinking_tokens
total_tokens = usage.total_token_count or 0

print("\n=== Token Usage ===")
print(f"Input tokens:    {input_tokens}")
print(f"Output tokens:   {output_tokens}")
print(f"Thinking tokens: {thinking_tokens}")
print(f"Total tokens:    {total_tokens}")

# 4. Calculate and report estimated Paid Tier cost (Free Tier is $0.00)
input_cost = (input_tokens / 1_000_000) * INPUT_PRICE_PER_1M
output_cost = (billable_output_tokens / 1_000_000) * OUTPUT_PRICE_PER_1M
total_cost = input_cost + output_cost

print("\n=== Estimated Cost (Paid Tier) ===")
print(f"Input cost:  ${input_cost:.8f}")
print(f"Output cost: ${output_cost:.8f}")
print(f"Total cost:  ${total_cost:.8f} (Free Tier: $0.00)")
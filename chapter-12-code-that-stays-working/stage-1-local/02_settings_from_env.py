# Lesson 2 · Settings live OUTSIDE the code, in environment variables.
#
#     python3 chapter-12-code-that-stays-working/stage-1-local/02_settings_from_env.py
#
# Then try (Mac/Linux):     FRAUD_THRESHOLD=0.8 python3 chapter-12-.../02_settings_from_env.py
#          (PowerShell):    $env:FRAUD_THRESHOLD="0.8"; py chapter-12-...\02_settings_from_env.py
import os

threshold = float(os.environ.get("FRAUD_THRESHOLD", "0.5"))   # "0.5" is the safe default
api_key_set = "ANTHROPIC_API_KEY" in os.environ

print(f"threshold = {threshold}")
print(f"API key present? {api_key_set}")        # NEVER print the key itself

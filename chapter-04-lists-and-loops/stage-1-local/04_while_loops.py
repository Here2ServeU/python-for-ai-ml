# Lesson 4 · A while loop repeats AS LONG AS a question stays True.
# AI systems use this to retry a failed request a few times, then give up.
#
#     python3 chapter-04-lists-and-loops/stage-1-local/04_while_loops.py

attempt = 1
max_attempts = 3
success = False

while attempt <= max_attempts and not success:
    print(f"attempt {attempt}: calling the AI service...")
    success = attempt == 3            # pretend it works on the 3rd try
    attempt = attempt + 1

print("worked!" if success else "gave up")
# Always give a while loop a way to stop, or it runs forever (Ctrl + C stops it).

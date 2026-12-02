import sys
from review import ask

path, prompt = sys.argv[1], sys.argv[2]
for attempt in range(3):
    try:
        print(ask(path, prompt, max_tokens=1400))
        break
    except Exception as e:
        print('retry', attempt, type(e).__name__, e, file=sys.stderr)
import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

short_prompt = "Explain API timeout."

long_prompt = (
    "A synthetic support ticket reports an API timeout. "
    "The database is healthy, but API credentials have expired. "
    "Explain the likely root cause and suggest safe next checks."
)

def count_tokens(text):
    tokens = encoding.encode(text)
    return len(tokens)

print("Short prompt tokens:", count_tokens(short_prompt))
print("Long prompt tokens:", count_tokens(long_prompt))

result = encoding.encode("Hi how are you .")
print(type(result))

def test_token_ounter():
    assert count_tokens("") == 0
    assert count_tokens("Hello") >= 0

test_token_ounter()

MAX_INPUT_TOKENS = 10

if count_tokens(long_prompt) > MAX_INPUT_TOKENS:
    print("Input too long: reduce or split safely.")

    
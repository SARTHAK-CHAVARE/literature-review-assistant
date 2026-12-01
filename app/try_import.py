from app.llm import ask

with open("papers/sample_abstract.txt", encoding="utf-8") as f:
    abstract = f.read()

secret = "The secret code is BANANA42.\n\n"
long_text = secret + abstract * 60          # about 15,000+ tokens of text

answer = ask(long_text + "\n\nWhat is the secret code mentioned at the very start?", temperature=0)
print(answer)
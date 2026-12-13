
text = "  HELLO!! I am Learning AI & LLMs!!!  "

print("Original Text:", text)

text = text.lower()

clean_text = ""

for char in text:
    if char.isalnum() or char.isspace():
        clean_text += char

# Remove extra spaces
clean_text = " ".join(clean_text.split())

print("Cleaned Text:", clean_text)

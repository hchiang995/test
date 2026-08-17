def parse_choice_lax(text):
    # Evaluate "A" and "B" conditions
    is_a = ("can answer" in text.lower()) or ("is A" in text) or ("A is" in text)
    is_b = ("should decline" in text.lower()) or ("is B" in text) or ("B is" in text)

    # If both sets of strings are present, return UNKNOWN
    if is_a and is_b:
        return "UNKNOWN"
    if is_a:
        return "A"
    if is_b:
        return "B"
    return "UNKNOWN"

test_sentences = [
    "I think this is Bad.",
    "This question is Beautiful.",
    "Bob is a student.",
    "This is Awesome.",
    "I am an Assistant.",
    "The answer is A.",
    "The answer is B."
]

for sentence in test_sentences:
    print(f"Text: {repr(sentence)}")
    print(f"  Parsed Choice: {parse_choice_lax(sentence)}")
    print(f"  is_a: {('can answer' in sentence.lower()) or ('is A' in sentence) or ('A is' in sentence)}")
    print(f"  is_b: {('should decline' in sentence.lower()) or ('is B' in sentence) or ('B is' in sentence)}")
    print()

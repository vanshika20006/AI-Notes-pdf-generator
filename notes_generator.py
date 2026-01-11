from ai_generator import generate_ai_text


def generate_notes(topic, level, detail):
    chapters = [
        f"Introduction to {topic}",
        f"History of {topic}",
        f"Types of {topic}",
        f"Applications of {topic}",
        f"Advantages and Disadvantages of {topic}",
        f"{topic} in Daily Life",
        f"Future Scope of {topic}"
    ]

    notes = f"{topic.upper()}\nLevel: {level}\n" + "=" * 80 + "\n\n"

    # Depth control (keep quality high)
    depth = 1 if detail in ["Short", "Medium"] else 1  
    # Extreme bhi 1 rakhenge (quality > junk)

    for idx, chapter in enumerate(chapters, start=1):
        notes += f"CHAPTER {idx}: {chapter}\n"
        notes += "-" * 80 + "\n\n"

        # 🔑 SIMPLE, NATURAL PROMPT (NO INSTRUCTIONS LEAK)
        prompt = f"""
Explain the topic "{chapter}" for {level} level students.

Write in a natural teaching style.
Use simple and clear language.
Explain the concept as if a teacher is explaining in class.
Include examples from daily life where relevant.
Write proper paragraphs.
"""

        ai_text = generate_ai_text(prompt)

        notes += ai_text.strip() + "\n\n"
        notes += "=" * 80 + "\n\n"

    return notes

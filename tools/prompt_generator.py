
"""Sekai Prompt Builder - Cinematic AI video prompt generator."""

def ask(label, default="Not specified"):
    value = input(f"{label}: ").strip()
    return value or default


def main():
    print("\n=== SEKAI PROMPT BUILDER ===\n")

    subject = ask("Main character or subject")
    action = ask("Action")
    environment = ask("Environment")
    camera = ask("Camera movement")
    lighting = ask("Lighting and atmosphere")
    style = ask("Visual style", "Cinematic realism")
    audio = ask("Audio requirements", "Natural sound only, no music")
    continuity = ask("Continuity constraints")

    prompt = f"""
CINEMATIC VIDEO GENERATION PROMPT

SUBJECT:
{subject}

ACTION:
{action}

ENVIRONMENT:
{environment}

CAMERA:
{camera}

LIGHTING AND ATMOSPHERE:
{lighting}

VISUAL STYLE:
{style}

AUDIO:
{audio}

CONTINUITY:
{continuity}

QUALITY REQUIREMENTS:
Maintain coherent character identity, realistic movement,
consistent lighting, natural physics and cinematic composition.
Avoid unwanted visual changes and artificial transitions.
"""

    filename = "sekai_cinematic_prompt.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(prompt.strip())

    print(f"\nPrompt successfully generated: {filename}")


if __name__ == "__main__":
    main()

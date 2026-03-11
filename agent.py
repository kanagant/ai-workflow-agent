from schemas import ExtractionResult, ActionItem
import re
from typing import List

KNOWN_NAMES = {"Jordan", "Alex", "Morgan"}

def is_greeting_or_meta(line: str) -> bool:
    lower = line.lower().strip()
    return (
        lower.startswith("subject:")
        or lower.startswith("hi")
        or lower.startswith("thanks")
        or lower == ""
    )

def extract_action_items(text: str) -> List[ActionItem]:
    action_items = []
    sentences = re.split(r'(?<=[.!?])\s+', text)

    for sentence in sentences:
        sentence = sentence.strip()
        lower = sentence.lower()

        if is_greeting_or_meta(sentence):
            continue

        # Detect strong action phrases
        if any(kw in lower for kw in [
            "need to",
            "can you",
            "should",
            "please",
            "update",
            "prepare",
            "finish"
        ]):

            # Assign only if explicitly instructed
            assignee = None
            for name in KNOWN_NAMES:
                if f"{name}," in sentence or f"{name} " in sentence:
                    assignee = name

            # Detect deadline
            due_match = re.search(
                r"(next\s+\w+|\w+\s+\d{1,2}|week of\s+\w+\s+\d{1,2})",
                sentence,
                re.IGNORECASE
            )
            due = due_match.group(0) if due_match else None

            action_items.append(
                ActionItem(
                    description=sentence,
                    assignee=assignee,
                    due=due,
                    priority=None,
                    context=None
                )
            )

    return action_items


def extract(email_text: str) -> ExtractionResult:

    subject_match = re.search(r"Subject:\s*(.*)", email_text)
    subject = subject_match.group(1).strip() if subject_match else "No subject found"

    action_items = extract_action_items(email_text)

    # Stakeholders: only real people names
    stakeholders = [name for name in KNOWN_NAMES if name in email_text]

    deadlines = re.findall(
        r"(next\s+\w+|\w+\s+\d{1,2}|week of\s+\w+\s+\d{1,2})",
        email_text,
        re.IGNORECASE
    )

    return ExtractionResult(
        subject=subject,
        summary="Structured action items extracted using rule-based automation (LLM layer pluggable).",
        action_items=action_items,
        stakeholders=stakeholders,
        deadlines=list(set(deadlines)),
        raw_text=email_text,
        confidence=0.9
    )
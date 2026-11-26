"""Redact personal data from text before it is stored. Best effort: review output before sharing."""
import re

EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\w)(?:\+\d{1,3}[\s\-]?)?(?:\(?\d{2,4}\)?[\s\-]?)\d{3}[\s\-]?\d{3,4}(?!\w)")
SA_ID = re.compile(r"(?<!\d)\d{13}(?!\d)")


def redact(text):
    text = EMAIL.sub("[email]", text)
    text = SA_ID.sub("[id]", text)
    return PHONE.sub("[phone]", text)

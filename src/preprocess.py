import re
from bs4 import BeautifulSoup, MarkupResemblesLocatorWarning
import warnings

warnings.filterwarnings("ignore", category=MarkupResemblesLocatorWarning)

URL_REGEX   = re.compile(r"http\S+|www\.\S+")
EMAIL_REGEX = re.compile(r"\S+@\S+")
NUM_REGEX   = re.compile(r"\d+")
SPACE_REGEX = re.compile(r"\s+")

def clean_text(text):
    # If empty or missing input, return empty string
    if not isinstance(text, str) or not text.strip():
        return ""

    # Strip HTML
    text = BeautifulSoup(text, "html.parser").get_text(" ")

    # Lowercase the text
    text = text.lower()

    # Mask URLs, then emails, then numbers
    text = URL_REGEX.sub(" <url> ", text)
    text = EMAIL_REGEX.sub(" <email> ", text)
    text = NUM_REGEX.sub(" <num> ", text)

    # Collapse repeated whitespace and trim the ends
    text = SPACE_REGEX.sub(" ", text).strip()
    return text

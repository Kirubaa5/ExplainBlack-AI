import unicodedata
import re
from typing import Optional, Tuple

def normalize_text(text: str) -> str:
    if not text:
        return ""
    normalized = unicodedata.normalize("NFKC", text)
    # collapse whitespace
    return re.sub(r'\s+', ' ', normalized).strip().lower()

def validate_evidence(response_text: str, quote: Optional[str], label: str) -> Tuple[bool, Optional[int], Optional[int]]:
    """
    Validates whether the evidence quote originates in the submitted response text.
    Returns (is_valid, start_offset, end_offset)
    """
    if label not in ("DEMONSTRATED", "CONTRADICTED"):
        return True, None, None

    if not quote or not quote.strip():
        return False, None, None

    norm_response = normalize_text(response_text)
    norm_quote = normalize_text(quote)

    if not norm_quote:
        return False, None, None

    # Check substring match on normalized text
    idx = norm_response.find(norm_quote)
    if idx == -1:
        # Try looser matching if punctuation differed
        # Simple containment check
        if norm_quote not in norm_response:
            return False, None, None

    # Find raw offset in response text if possible
    raw_idx = response_text.lower().find(quote.lower().strip())
    if raw_idx != -1:
        return True, raw_idx, raw_idx + len(quote)

    return True, None, None

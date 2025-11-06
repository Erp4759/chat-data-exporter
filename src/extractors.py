"""Contact extraction functions for WhatsApp and Telegram"""
import re
from typing import Optional
from .patterns import WHATSAPP_COMPILED, TELEGRAM_COMPILED, TELEGRAM_BLACKLIST
from .validators import clean_phone_number, format_number


def extract_whatsapp_number(text: str) -> Optional[str]:
    """Extract WhatsApp number - returns FIRST valid match only"""
    if not text:
        return None
    
    for pattern in WHATSAPP_COMPILED:
        match = pattern.search(text)
        if match:
            number = match.group(1) if match.groups() else None
            if number:
                formatted = format_number(clean_phone_number(number))
                if formatted:  # Will be empty string if invalid
                    return formatted
    
    return None


def extract_telegram_username(text: str) -> Optional[str]:
    """Extract Telegram username - returns FIRST valid match only"""
    if not text:
        return None
    
    # First, try to find t.me/ links (most reliable)
    tme_pattern = re.compile(r'(?:https?://)?(?:t\.me|telegram\.me|telegram\.dog)/([a-zA-Z0-9_]{5,32})', re.IGNORECASE)
    match = tme_pattern.search(text)
    if match:
        username = match.group(1)
        if username.lower() not in TELEGRAM_BLACKLIST:
            return f"https://t.me/{username}"
    
    # Only check @username patterns if "telegram" word is nearby
    if 'telegram' in text.lower():
        # Find @usernames only when telegram context exists
        at_pattern = re.compile(r'(?:@|%40)([a-zA-Z][a-zA-Z0-9_]{4,31})(?:\b|$)', re.IGNORECASE)
        for match in at_pattern.finditer(text):
            username = match.group(1)
            if username and len(username) >= 5:
                username_lower = username.lower()
                if username_lower not in TELEGRAM_BLACKLIST:
                    # Verify it's near "telegram" word (within 100 chars)
                    pos = match.start()
                    context_start = max(0, pos - 100)
                    context_end = min(len(text), pos + 100)
                    context = text[context_start:context_end].lower()
                    
                    if 'telegram' in context:
                        return f"https://t.me/{username}"
    
    return None

"""Regex patterns and compiled patterns for contact extraction"""
import re

# Enhanced patterns for finding social media links
WHATSAPP_PATTERNS = [
    # Standard WhatsApp URLs
    r'(?:https?://)?(?:wa\.me|api\.whatsapp\.com|web\.whatsapp\.com|chat\.whatsapp\.com)/(?:send\?phone=)?(\+?\d{10,15})',
    r'whatsapp://send\?(?:phone|abid)=(\+?\d{10,15})',
    # WhatsApp numbers in text with context
    r'[Ww]hats[Aa]pp[:\s]*(\+?\d[\d\s\-\(\)\.]{9,15})',
    # Data attributes
    r'data-(?:whatsapp|wa|phone)=["\'](\+?\d{10,15})["\']',
    r'(?:tel|phone)=["\'](\+?\d{10,15})["\'][^>]*whatsapp',
    # Click handlers
    r'onclick=["\'][^"\']*whatsapp[^"\']*phone=(\+?\d{10,15})',
]

TELEGRAM_PATTERNS = [
    # Telegram URLs
    r'(?:https?://)?(?:t\.me|telegram\.me|telegram\.dog)/(?:joinchat/)?([a-zA-Z0-9_\-]{5,32})',
    r'tg://(?:resolve|join)\?(?:domain|invite)=([a-zA-Z0-9_\-]{5,32})',
    # Telegram usernames
    r'(?:@|%40)([a-zA-Z][a-zA-Z0-9_]{4,31})(?:\b|$)',
    r'[Tt]elegram[:\s]*(?:@)?([a-zA-Z0-9_]{5,32})',
    # Data attributes
    r'data-(?:telegram|tg|username)=["\'](?:@)?([a-zA-Z0-9_]{5,32})["\']',
]

# Additional phone patterns for Russian numbers
PHONE_PATTERNS = [
    r'(?:\+7|8)?[\s\-\(]?9\d{2}[\s\-\)]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}',  # Russian
    r'\+?\d{1,4}[\s\-\(]?\d{1,4}[\s\-\)]?\d{1,4}[\s\-]?\d{1,4}[\s\-]?\d{0,4}',  # International
]

# Telegram blacklist of common false positives
TELEGRAM_BLACKLIST = {
    'telegram', 'share', 'button', 'widget', 'login', 'channel', 'group',
    'context', 'media', 'keyframes', 'charset', 'function', 'graph',
    'import', 'export', 'click', 'email', 'format', 'formatjs',
    'yandex', 'google', 'facebook', 'twitter', 'instagram',
    'integration', 'webviewproxy', 'address', 'example', 'gmail'
}


def compile_patterns():
    """Pre-compile regex patterns for performance"""
    whatsapp_compiled = [re.compile(p, re.IGNORECASE | re.MULTILINE) for p in WHATSAPP_PATTERNS]
    telegram_compiled = [re.compile(p, re.IGNORECASE | re.MULTILINE) for p in TELEGRAM_PATTERNS]
    phone_compiled = [re.compile(p, re.IGNORECASE) for p in PHONE_PATTERNS]
    return whatsapp_compiled, telegram_compiled, phone_compiled


# Pre-compiled patterns for global use
WHATSAPP_COMPILED, TELEGRAM_COMPILED, PHONE_COMPILED = compile_patterns()

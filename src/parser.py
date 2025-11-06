"""HTML parsing for contact extraction"""
from typing import Tuple, Optional
from bs4 import BeautifulSoup
from .extractors import extract_whatsapp_number, extract_telegram_username


def parse_html(html: str, url: str) -> Tuple[Optional[str], Optional[str]]:
    """Parse HTML for social media links - returns FIRST match found"""
    soup = BeautifulSoup(html, 'html.parser')
    
    whatsapp = None
    telegram = None
    
    # 1. Check regular links first (most reliable)
    for link in soup.find_all('a', href=True):
        href = link.get('href', '')
        
        if not whatsapp and any(x in href for x in ['wa.me', 'whatsapp', 'api.whatsapp.com']):
            whatsapp = extract_whatsapp_number(href)
        
        if not telegram and 't.me' in href:
            telegram = extract_telegram_username(href)
    
    # 2. Check in scripts and attributes
    if not whatsapp or not telegram:
        for script in soup.find_all('script'):
            script_text = script.string or ''
            if script_text:
                if not whatsapp and 'whatsapp' in script_text.lower():
                    whatsapp = extract_whatsapp_number(script_text)
                if not telegram and ('telegram' in script_text.lower() or 't.me' in script_text.lower()):
                    telegram = extract_telegram_username(script_text)
    
    # 3. Check social media sections (footer, contacts, etc.)
    if not whatsapp or not telegram:
        social_selectors = ['[class*="social"]', '[class*="contact"]', 'footer', '.contacts']
        for selector in social_selectors:
            elements = soup.select(selector)
            for elem in elements:
                elem_html = str(elem)
                if not whatsapp:
                    whatsapp = extract_whatsapp_number(elem_html)
                if not telegram:
                    telegram = extract_telegram_username(elem_html)
    
    # 4. Full text search as last resort
    if not whatsapp or not telegram:
        full_text = soup.get_text(separator=' ', strip=True)
        if not whatsapp:
            whatsapp = extract_whatsapp_number(full_text)
        if not telegram:
            telegram = extract_telegram_username(full_text)
    
    return whatsapp, telegram

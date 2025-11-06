"""Phone number validation and formatting utilities"""
import re


def clean_phone_number(number: str) -> str:
    """Clean and normalize phone number"""
    if not number:
        return ""
    # Remove all non-digit characters except +
    cleaned = re.sub(r'[^\d+]', '', number)
    return cleaned


def is_valid_phone_number(number: str) -> bool:
    """Validate if string is a real phone number"""
    if not number:
        return False
    
    # Remove all non-digits except +
    clean = re.sub(r'[^\d+]', '', number)
    
    # Remove leading +
    digits_only = clean.lstrip('+')
    
    # Must have only digits after cleaning
    if not digits_only.isdigit():
        return False
    
    # Check length: international numbers are typically 10-15 digits
    if len(digits_only) < 10 or len(digits_only) > 15:
        return False
    
    # Check for suspicious patterns
    # Reject numbers that are all same digit (e.g., 11111111111)
    if len(set(digits_only)) == 1:
        return False
    
    # Reject numbers with 4+ consecutive same digits (e.g., 1111, 0000)
    if re.search(r'(\d)\1{3,}', digits_only):
        return False
    
    # Reject obvious repeating patterns (e.g., 1414, 0404)
    for i in range(len(digits_only) - 3):
        if digits_only[i:i+2] == digits_only[i+2:i+4]:
            return False
    
    # Check for invalid country codes
    # Country code 0 doesn't exist
    if digits_only.startswith('0'):
        return False
    
    # For Russian numbers (country code 7)
    if digits_only.startswith('7'):
        # Should be 11 digits total (7 + 10)
        if len(digits_only) != 11:
            return False
        # Must be 89xx
        if digits_only[1] != '9':
            return False
    # For other international numbers
    else:
        # Country code 1 (US/Canada) - should be 11 digits total
        if digits_only.startswith('1'):
            if len(digits_only) != 11:
                return False
        # Most other countries: 10-13 digits is reasonable
        elif len(digits_only) < 10 or len(digits_only) > 13:
            return False
    
    return True


def format_number(number: str) -> str:
    """Format phone number with proper country code"""
    number = number.strip()
    if not number:
        return ""
    
    # Remove any spaces, dashes, parentheses
    number = clean_phone_number(number)
    
    # Validate before formatting
    if not is_valid_phone_number(number):
        return ""
    
    # Handle Russian numbers
    if number.startswith('+7'):
        return number
    elif number.startswith('7') and len(number) == 11:
        return '+' + number
    elif number.startswith('8') and len(number) == 11:
        return '+7' + number[1:]
    elif len(number) == 10 and number[0] == '9':
        # Likely Russian mobile without country code
        return '+7' + number
    else:
        # Keep international format if present
        if not number.startswith('+'):
            return '+' + number
        return number

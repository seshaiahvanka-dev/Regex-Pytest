import re


def extract_indian_numbers(text):
    pattern = r'\+91-[6-9]\d{9}|[6-9]\d{9}|91\s[6-9]\d{9}'
    x = re.findall(pattern,text)
    return x

def test_indian_numbers():
    text = "Call +91-9876543210 or 9123456789 or 1234567890" 
    assert extract_indian_numbers(text) == ["+91-9876543210", "9123456789"] 
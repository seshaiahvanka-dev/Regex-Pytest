import re


def extract_urls(text):
    urls = re.findall(r'(https?://[^\s]+|www\.[^\s]+)',text)
    return [url.rstrip('.,!') for url in urls]

def test_urls(): 
    text = "Visit https://google.com, www.example.org!" 
    assert extract_urls(text) == ["https://google.com", "www.example.org"] 
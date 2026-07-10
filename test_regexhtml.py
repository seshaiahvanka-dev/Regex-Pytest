import re


def extract_tags(html: str) -> list: 
    return re.findall(r'<\s*([A-Za-z0-9]+)',html)

def test_tags(): 
    html = "<div><p>Hello</p></div>" 
    assert extract_tags(html) == ["div", "p"] 
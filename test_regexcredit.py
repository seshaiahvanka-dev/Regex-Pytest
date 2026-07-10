import re


def mask_card(text: str) -> str: 
    return re.sub(r'\d(?=\d{4})','*',text)

def test_mask_card(): 
    assert mask_card("1234567812345678") == "************5678"
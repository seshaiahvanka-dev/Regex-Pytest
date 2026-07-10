import re


def extract_dates(text: str) -> list:
    dmy = re.findall(r'\b(\d{2})/(\d{2})/(\d{4})\b',text)
    ymd = re.findall(r'\b(\d{4})-(\d{2})-(\d{2})\b',text)
    res = []
    for d,m,y in dmy:
        res.append(f'{y}-{m}-{d}')
    for y,m,d in ymd:
        res.append(f'{y}-{m}-{d}')
    return res

def test_dates(): 
    text = "Dates: 12/05/2023 and 2024-01-15" 
    assert extract_dates(text) == ["2023-05-12", "2024-01-15"] 
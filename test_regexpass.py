import re


def is_strong_password(password:str)->bool:
    if len(password)>=8 and re.search(r'[A-Z]',password) and re.search(r'[a-z]',password) and re.search(r'\d',password) and re.search(r'\W',password) and not re.search(r'\s',password):
        return True
    return False

def test_password(): 
    assert is_strong_password("Str0ng@Pass") 
    assert not is_strong_password("weakpass") 
    assert not is_strong_password("NoSpecial123") 
import re


def parse_logs(text: str) -> list:
    lines = text.strip().splitlines()
    res = []
    for line in lines:
        parts = line.split(" ",2)
        if len(parts) == 3:
            level,date,msg = parts
            res.append({"level":level,"date":date,"msg":msg})
    return res
                

def test_logs(): 
    logs = "INFO 2024-01-01 User logged in" 
    result = parse_logs(logs) 
    assert result[0]["level"] == "INFO" 
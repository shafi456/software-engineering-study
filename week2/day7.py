def format_taka(amount: float) -> str:
    return f"Tk {amount:,.2f}"


def summarize_week(hours: list[float]) -> tuple[float, float, int]:
    size = len(hours)
    if(size == 0):
        return (0, 0, 0)
    total = 0
    count_overtime = 0
    for hour in hours:
        total += hour
        if(hour > 8):
            count_overtime += 1
    average = total / size
    return (total, average, count_overtime)


def clean_name(raw: str) -> str:
    raw = raw.split()
    name = ""
    for item in raw:
        if(item[0] != " "):
            if(name != ""):
                name += " "
            item = item[0].upper() + item[1:].lower()
            name += (item)
    return name


def check_password(password: str) -> list[str]:
    size = len(password)
    details = []
    if(size < 8):
        details.append("too short")
    no_digit = True
    for i in range(1, len(password)):
        digit = str(i)
        if(digit in password):
            no_digit = False
    if(no_digit is True):
        details.append("no digit")
    uppercase = False
    for char in password:
        if(ord(char) >= ord("A") and ord(char) <= ord("Z")):
            uppercase = True
    if(not(uppercase)):
        details.append("no uppercase letter")
    lowercase = False
    for char in password:
        if(ord(char) >= ord("a") and ord(char) <= ord("z")):
            lowercase = True
    if(not(lowercase)):
        details.append("no lowercase letter")
    return details


def is_palindrome(text: str) -> bool:
    text = text.lower()
    text = text.split()
    temp = text
    text = ""
    for i in temp:
        text += i
    text = text.split(sep=',')
    temp = text
    text = ""
    for i in temp:
        text += i
    text = text.split(sep=':')
    temp = text
    text = ""
    for i in temp:
        text += i
    n = len(text)
    for i, char in enumerate(text):
        if(text[i] != text[n-i-1]):
            return False
    return True
    
    


print(format_taka(1250.5))
print(format_taka(1234567))
print(summarize_week([8, 10, 9.5, 8, 7]))
print(summarize_week([]))
print(clean_name("  rahim   uddin ") )
print(clean_name("NUSRAT jahan"))
print(check_password("abc"))
print(check_password("Dhaka2026"))
print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("race a car"))

if __name__ == "__main__":
    assert format_taka(1250.5) == "Tk 1,250.50"
    assert summarize_week([8, 10, 9.5, 8, 7]) == (42.5, 8.5, 2)
    assert summarize_week([]) == (0, 0, 0)
    assert clean_name("  rahim   uddin ") == "Rahim Uddin"
    assert check_password("abc") == ["too short", "no digit", "no uppercase letter"]
    assert check_password("Dhaka2026") == []
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("race a car")
    print("All tests passed!")
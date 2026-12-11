def format_taka(amount: float) -> str:
    return f"Tk {amount:,.2f}"


def summarize_week(hours: list[float]) -> tuple[float, float, int]:
    size = len(hours)
    if not(size):
        return (0, 0, 0)
    total = sum(hours)
    count_overtime = 0
    for hour in hours:
        if hour > 8:
            count_overtime += 1
    average = total / size
    return (total, average, count_overtime)


def clean_name(raw: str) -> str:
    return " ".join(word.capitalize() for word in raw.split())

def check_password(password: str) -> list[str]:
    size = len(password)
    details = []
    if size < 8:
        details.append("too short")
    no_digit = True
    for i in range(0, 10):
        digit = str(i)
        if digit in password:
            no_digit = False
    if no_digit:
        details.append("no digit")
    uppercase = False
    for char in password:
        if(char.isupper()):
            uppercase = True
    if not(uppercase):
        details.append("no uppercase letter")
    lowercase = False
    for char in password:
        if(char.islower()):
            lowercase = True
    if not(lowercase):
        details.append("no lowercase letter")
    return details


def is_palindrome(text: str) -> bool:
    text = "".join(ch for ch in text if ch.isalnum())
    text = text.lower()
    reverse = text[::-1]
    return text == reverse
    

if __name__ == "__main__":
    assert format_taka(1250.5) == "Tk 1,250.50"
    assert summarize_week([8, 10, 9.5, 8, 7]) == (42.5, 8.5, 2)
    assert summarize_week([]) == (0, 0, 0)
    assert clean_name("  rahim   uddin ") == "Rahim Uddin"
    assert check_password("abc") == ["too short", "no digit", "no uppercase letter"]
    assert check_password("Dhaka2026") == []
    assert check_password("Password9") == []
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("Was it a car or a cat I saw?")
    assert is_palindrome("No 'x' in Nixon")
    assert not is_palindrome("race a car")
    print("All tests passed!")
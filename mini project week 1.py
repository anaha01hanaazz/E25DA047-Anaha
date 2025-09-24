import re

def check_password_strength(password):
    strength = 0
    remarks = ""
    if len(password) >= 8:
        strength += 1
    else:
        remarks += "Password should be at least 8 characters long.\n"
    if re.search(r"\d", password):
        strength += 1
    else:
        remarks += "Password should include at least one digit.\n"
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        remarks += "Password should include at least one uppercase letter.\n"
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        remarks += "Password should include at least one lowercase letter.\n"
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        remarks += "Password should include at least one special character.\n"
    if strength == 5:
        remarks = "Strong password ✅"
    elif strength >= 3:
        remarks = "Moderate password ⚠️\n" + remarks
    else:
        remarks = "Weak password ❌\n" + remarks

    return remarks
pwd = input("Enter your password: ")
print(check_password_strength(pwd))

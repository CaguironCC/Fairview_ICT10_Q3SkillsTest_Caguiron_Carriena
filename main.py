from js import document
from pyodide.ffi import create_proxy
import re

# ----- validation core -----
def check_username(u):
    return len(u) >= 7

def check_password_length(p):
    return len(p) >= 10

def check_password_letter(p):
    return bool(re.search(r'[A-Za-z]', p))

def check_password_number(p):
    return bool(re.search(r'[0-9]', p))

def all_password_ok(p):
    return check_password_length(p) and check_password_letter(p) and check_password_number(p)

# ----- update UI rules and message (real-time) -----
def update_ui(event=None):
    username = document.getElementById("username").value
    password = document.getElementById("password").value

    # individual rule checks
    user_ok = check_username(username)
    len_ok = check_password_length(password)
    letter_ok = check_password_letter(password)
    number_ok = check_password_number(password)

    # update rule list classes (visual ok/not ok)
    rule_len = document.getElementById("ruleMin")
    rule_let = document.getElementById("ruleLetter")
    rule_num = document.getElementById("ruleNumber")

    # apply 'rule-ok' class if satisfied
    rule_len.className = "rule-ok" if len_ok else ""
    rule_let.className = "rule-ok" if letter_ok else ""
    rule_num.className = "rule-ok" if number_ok else ""

    # username specific feedback
    username_fb = document.getElementById("usernameRule")
    if user_ok:
        username_fb.innerHTML = "✓ Username OK (7+ chars)"
        username_fb.style.color = "#166133"
    else:
        needed = max(0, 7 - len(username))
        if needed == 0:
            username_fb.innerHTML = "✗ Username must be at least 7 characters"
        else:
            username_fb.innerHTML = f"✗ Username needs {needed} more character(s)"
        username_fb.style.color = "#ac2c34"

    # main message area (like sample: password too short etc)
    msg_div = document.getElementById("mainMessage")
    if not user_ok:
        msg_div.innerHTML = "✗ Username too short (min 7)"
        msg_div.className = "action-message error-msg"
    else:
        # username ok, check password
        if not len_ok:
            need = 10 - len(password)
            msg_div.innerHTML = f"✗ Your password is too short. Add at least {need} more character/s to proceed."
            msg_div.className = "action-message error-msg"
        elif not letter_ok:
            msg_div.innerHTML = "✗ Password must contain at least one letter"
            msg_div.className = "action-message error-msg"
        elif not number_ok:
            msg_div.innerHTML = "✗ Password must contain at least one number"
            msg_div.className = "action-message error-msg"
        else:
            msg_div.innerHTML = "✓ All rules satisfied — you can sign up"
            msg_div.className = "action-message success-msg"

    # if both fields empty, neutral
    if username == "" and password == "":
        msg_div.innerHTML = "Waiting for input..."
        msg_div.className = "action-message"

# ----- signup click: final verification -----
def on_signup_click(event):
    username = document.getElementById("username").value
    password = document.getElementById("password").value

    user_ok = check_username(username)
    len_ok = check_password_length(password)
    letter_ok = check_password_letter(password)
    number_ok = check_password_number(password)

    if user_ok and len_ok and letter_ok and number_ok:
        # all good: show alert success
        document.getElementById("mainMessage").innerHTML = "✓ Account created successfully!"
        document.getElementById("mainMessage").className = "action-message success-msg"
    else:
        # show detailed alert (as requested)
        if not user_ok:
            msg = f"Username must be at least 7 characters (currently {len(username)})."
        elif not len_ok:
            msg = f"Password too short — add {10 - len(password)} more character(s)."
        elif not letter_ok:
            msg = "Password must contain at least one letter."
        elif not number_ok:
            msg = "Password must contain at least one number."
        else:
            msg = "Please meet all rules."
        # also update main message
        document.getElementById("mainMessage").innerHTML = "✗ " + msg
        document.getElementById("mainMessage").className = "action-message error-msg"

# ----- attach event listeners -----
def init():
    username_inp = document.getElementById("username")
    password_inp = document.getElementById("password")
    signup_btn = document.getElementById("signupBtn")

    # realtime update proxy
    update_proxy = create_proxy(update_ui)
    username_inp.addEventListener("input", update_proxy)
    password_inp.addEventListener("input", update_proxy)

    # signup click proxy
    click_proxy = create_proxy(on_signup_click)
    signup_btn.addEventListener("click", click_proxy)

    # initial UI set
    update_ui()

# start everything
init()

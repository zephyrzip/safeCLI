import msvcrt
import os
import getpass

def masked_input(prompt="Password: "):
    print(prompt, end="", flush=True)
    password = ""

    while True:
        ch = msvcrt.getch()

        if ch in (b"\r", b"\n"):  # Enter
            print()
            break
        elif ch == b"\x08":  # Backspace
            if password:
                password = password[:-1]
                print("\b \b", end="", flush=True)
        elif ch == b"\x03":  # Ctrl+C
            raise KeyboardInterrupt
        else:
            password += ch.decode("utf-8", errors="ignore")
            print("*", end="", flush=True)

    return password

def secure_input(prompt: str) -> str:
    """
    Cross-platform password input.
    Uses masked input on Windows.
    Falls back to silent input elsewhere with a warning.
    """
    if os.name == "nt":
        return masked_input(prompt)
    else:
        print("ℹ️ Password input will not be echoed on this system.")
        return getpass.getpass(prompt)

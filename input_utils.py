import msvcrt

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

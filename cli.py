
import argparse
import getpass
from pathlib import Path

from cryptography.exceptions import InvalidTag

from src.crypto import encrypt, decrypt
from src.carriers import (
    hide_image, extract_image,
    hide_audio, extract_audio,
    hide_text, extract_text
)

# ==========================================
# CRYPHA-X-PRO DARK CYBER COLOUR THEME
# ==========================================

RESET = "\033[0m"

# Cyber colours
NEON_GREEN = "\033[38;2;0;255;156m"       # #00FF9C
CYBER_BLUE = "\033[38;2;0;127;168m"       # Dark Blue
NEON_PURPLE = "\033[38;2;150;70;190m"     # Muted Purple
CYBER_RED = "\033[38;2;210;45;65m"        # Dark Red
ELECTRIC_CYAN = "\033[38;2;0;160;180m"    # Muted Cyan

# Readable dark-theme text
WHITE = "\033[38;2;166;179;176m"
MENU_TEXT = "\033[38;2;192;128;144m"

# ==========================================
# BANNER
# ==========================================

BANNER = NEON_GREEN + r"""
  ____  _                    ____  _     _      _     _
 / ___|| |_ ___  __ _  ___  / ___|| |__ (_) ___| | __| |
 \___ \| __/ _ \/ _` |/ _ \ \___ \| '_ \| |/ _ \ |/ _` |
  ___) | ||  __/ (_| | (_) | ___) | | | | |  __/ | (_| |
 |____/ \__\___|\__, |\___/ |____/|_| |_|_|\___|_|\__,_|
                |___/
""" + ELECTRIC_CYAN + """
       MULTI-CARRIER STEGANOGRAPHY
""" + RESET

CARRIERS = {
    "1": "image",
    "2": "audio",
    "3": "text"
}


# ==========================================
# MESSAGE FUNCTIONS
# ==========================================

def success(message):
    print(NEON_GREEN + f"\n[+] {message}" + RESET)


def error(message):
    print(CYBER_RED + f"\n[!] {message}" + RESET)


def info(message):
    print(ELECTRIC_CYAN + f"[*] {message}" + RESET)


def get_funcs(kind):
    return {
        "image": (hide_image, extract_image),
        "audio": (hide_audio, extract_audio),
        "text": (hide_text, extract_text)
    }[kind]


# ==========================================
# HIDE PAYLOAD
# ==========================================

def hide_flow(kind, cover, output, message=None, payload_file=None):

    if bool(message is not None) == bool(payload_file):
        raise ValueError("Provide exactly one payload.")

    if message is not None:
        data = message.encode("utf-8")

    else:
        if not payload_file:
            raise ValueError("Payload file path cannot be empty.")

        data = Path(payload_file).read_bytes()

    password = getpass.getpass(
        NEON_PURPLE + "Set password: " + RESET
    )

    if not password:
        raise ValueError("Password cannot be empty.")

    confirm = getpass.getpass(
        NEON_PURPLE + "Confirm password: " + RESET
    )

    if password != confirm:
        raise ValueError("Passwords do not match.")

    hide, _ = get_funcs(kind)

    info("Encrypting payload...")
    encrypted = encrypt(data, password)

    info("Embedding encrypted payload...")
    hide(cover, output, encrypted)

    success(f"Payload encrypted and embedded: {output}")


# ==========================================
# EXTRACT PAYLOAD
# ==========================================

def extract_flow(kind, cover, output):

    _, extract = get_funcs(kind)
    encrypted_data = extract(cover)

    while True:

        password = getpass.getpass(
            NEON_PURPLE + "Enter password: " + RESET
        )

        if not password:
            error("Password cannot be empty.")
            continue

        try:
            data = decrypt(encrypted_data, password)
            break

        except InvalidTag:
            error("Incorrect password! Try again.")

        except ValueError as e:
            error(f"Decryption error: {e}")
            return

    if output:

        Path(output).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        Path(output).write_bytes(data)

        success(f"Recovered payload saved: {output}")

    else:

        try:
            print(NEON_GREEN + "\n[+] SECRET MESSAGE" + RESET)
            print(WHITE + "----------------------------" + RESET)
            print(WHITE + data.decode("utf-8") + RESET)
            print(WHITE + "----------------------------" + RESET)

        except UnicodeDecodeError:
            error(
                "Binary payload detected. Please provide an output path."
            )


# ==========================================
# INTERACTIVE MENU
# ==========================================

def interactive():

    while True:

        print(BANNER)

        print(
            CYBER_BLUE + "[1] " +
            MENU_TEXT + "Hide encrypted payload" + RESET
        )

        print(
            CYBER_BLUE + "[2] " +
            MENU_TEXT + "Extract payload" + RESET
        )

        print(
            CYBER_BLUE + "[3] " +
            MENU_TEXT + "Exit" + RESET
        )

        op = input(
            NEON_PURPLE + "\nSTEGO-SHIELD > " + RESET
        ).strip()

        if op == "3":
            success("Goodbye!")
            break

        if op not in ("1", "2"):
            error("Invalid selection.")
            continue

        try:

            # Carrier selection
            print(
                ELECTRIC_CYAN +
                "\n========== CARRIER ==========" + RESET
            )

            print(CYBER_BLUE + "[1] " + MENU_TEXT + "Image PNG" + RESET)
            print(CYBER_BLUE + "[2] " + MENU_TEXT + "Audio WAV" + RESET)
            print(CYBER_BLUE + "[3] " + MENU_TEXT + "Text TXT" + RESET)

            carrier_choice = input(
                NEON_PURPLE + "Select carrier > " + RESET
            ).strip()

            if carrier_choice not in CARRIERS:
                error("Invalid carrier selection.")
                continue

            kind = CARRIERS[carrier_choice]

            # Hide operation
            if op == "1":

                cover = input(
                    NEON_PURPLE +
                    "\nOriginal carrier file path > " + RESET
                ).strip().strip('"').strip("'")

                # Payload selection
                print(
                    ELECTRIC_CYAN +
                    "\n========== PAYLOAD ==========" + RESET
                )

                print(CYBER_BLUE + "[1] " + MENU_TEXT + "Message" + RESET)
                print(CYBER_BLUE + "[2] " + MENU_TEXT + "File" + RESET)

                payload_choice = input(
                    NEON_PURPLE + "Select payload > " + RESET
                ).strip()

                if payload_choice not in ("1", "2"):
                    error("Invalid payload selection.")
                    continue

                output = input(
                    NEON_PURPLE +
                    "Output carrier path > " + RESET
                ).strip().strip('"').strip("'")

                if not output:
                    error("Output path cannot be empty.")
                    continue

                if payload_choice == "1":

                    message = input(
                        NEON_PURPLE + "Secret message > " + RESET
                    )

                    if not message:
                        error("Message cannot be empty.")
                        continue

                    hide_flow(
                        kind,
                        cover,
                        output,
                        message=message
                    )

                else:

                    payload_file = input(
                        NEON_PURPLE +
                        "Payload file path > " + RESET
                    ).strip().strip('"').strip("'")

                    hide_flow(
                        kind,
                        cover,
                        output,
                        payload_file=payload_file
                    )

            # Extract operation
            else:

                cover = input(
                    NEON_PURPLE +
                    "\nStego file path > " + RESET
                ).strip().strip('"').strip("'")

                output = input(
                    NEON_PURPLE +
                    "Save recovered file to "
                    "(leave blank to print text) > " + RESET
                ).strip().strip('"').strip("'")

                extract_flow(
                    kind,
                    cover,
                    output if output else None
                )

        except (ValueError, OSError) as e:
            error(str(e))

        except Exception as e:
            error(f"Operation failed: {e}")

        input(
            ELECTRIC_CYAN +
            "\nPress Enter to return to main menu..." + RESET
        )


# ==========================================
# COMMAND LINE ARGUMENTS
# ==========================================

def main():

    parser = argparse.ArgumentParser(
        description="CRYPHA-X PRO Multi-Carrier Steganography"
    )

    sub = parser.add_subparsers(dest="cmd")

    hide_parser = sub.add_parser("hide")

    hide_parser.add_argument(
        "--carrier",
        choices=["image", "audio", "text"],
        required=True
    )

    hide_parser.add_argument("--cover", required=True)
    hide_parser.add_argument("--output", required=True)

    group = hide_parser.add_mutually_exclusive_group(required=True)

    group.add_argument("--message")
    group.add_argument("--payload-file")

    extract_parser = sub.add_parser("extract")

    extract_parser.add_argument(
        "--carrier",
        choices=["image", "audio", "text"],
        required=True
    )

    extract_parser.add_argument("--cover", required=True)
    extract_parser.add_argument("--output")

    args = parser.parse_args()

    try:

        if args.cmd is None:
            interactive()

        elif args.cmd == "hide":

            hide_flow(
                args.carrier,
                args.cover,
                args.output,
                args.message,
                args.payload_file
            )

        elif args.cmd == "extract":

            extract_flow(
                args.carrier,
                args.cover,
                args.output
            )

    except (ValueError, OSError) as e:
        raise SystemExit(
            CYBER_RED + f"\n[!] Error: {e}" + RESET
        )


if __name__ == "__main__":
    main()

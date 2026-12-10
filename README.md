# CRYPHA-X PRO

Interactive multi-carrier steganography learning project for Kali Linux.

## Features
- Interactive terminal menu with hide / extract workflows
- PNG image LSB carrier
- WAV audio LSB carrier (8-bit and 16-bit PCM)
- TXT carrier using zero-width Unicode characters
- Text messages or arbitrary file payloads
- AES-256-GCM authenticated encryption with PBKDF2-HMAC-SHA256
- Capacity checks and password prompts

Use only on files you own or are authorized to modify. Steganography is not
undetectable. Resizing, recompressing, editing, or transcoding carriers may
destroy embedded data. This project is for education and authorized testing.

## Kali setup
```bash
unzip CRYPHA-X-PRO.zip
cd CRYPHA-X-PRO
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

## CLI mode
```bash
python main.py --help
python main.py hide --carrier image --cover samples/carrier.png --output output/hidden.png --message "Hello"
python main.py extract --carrier image --cover output/hidden.png
```

For a file payload, replace `--message "Hello"` with `--payload-file path/to/file`.
For audio use `--carrier audio` and WAV files. For text use `--carrier text`
and TXT files.

## Project layout
```text
CRYPHA-X-PRO/
├── main.py
├── requirements.txt
├── src/
│   ├── cli.py
│   ├── crypto.py
│   └── carriers.py
├── samples/
├── output/
└── tests/
```

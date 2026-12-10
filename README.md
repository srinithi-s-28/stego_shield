# StegoShield – Multi-Carrier Steganography Tool

StegoShield is a Python-based cybersecurity learning project developed for Kali Linux. It explores how confidential information can be embedded inside ordinary digital files and recovered through password-protected extraction.

The project combines multiple steganography techniques with authenticated encryption to demonstrate secure data hiding across different file formats.

## Project Features

- **Interactive CLI:** Simple terminal interface for hiding and extracting data.
- **Image Steganography:** Uses Least Significant Bit (LSB) techniques to embed data in PNG images.
- **Audio Steganography:** Hides information inside WAV audio files using LSB techniques, supporting 8-bit and 16-bit PCM.
- **Text Steganography:** Uses zero-width Unicode characters to conceal information within text files.
- **Multiple Payload Types:** Supports both text messages and file-based payloads.
- **Data Encryption:** Protects hidden content using AES-256-GCM authenticated encryption.
- **Password-Based Security:** Uses PBKDF2-HMAC-SHA256 for deriving encryption keys from passwords.
- **Capacity Validation:** Checks whether a carrier file has enough space for the selected payload.
- **Secure Extraction:** Requires the correct password to recover hidden information.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development |
| Kali Linux | Development and testing environment |
| Pillow | PNG image processing |
| Cryptography | AES-256-GCM encryption |
| NumPy | Audio data processing |
| WAV | Audio carrier format |
| Unicode | Text-based data hiding |
| Git & GitHub | Version control |

## Project Structure

```text
StegoShield/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── cli.py
│   ├── crypto.py
│   └── carriers.py
│
├── samples/
│   ├── carrier.png
│   ├── carrier.wav
│   └── carrier.txt
│
├── output/
│
└── tests/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/StegoShield.git
cd StegoShield
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the environment

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start StegoShield

```bash
python main.py
```

## Command-Line Usage

Display available commands:

```bash
python main.py --help
```

### Hide a message inside an image

```bash
python main.py hide --carrier image --cover samples/carrier.png --output output/hidden.png --message "Hello"
```

### Extract a hidden message

```bash
python main.py extract --carrier image --cover output/hidden.png
```

### Other supported carriers

- Audio: Use `--carrier audio` with WAV files.
- Text: Use `--carrier text` with TXT files.

For file-based payloads, use `--payload-file` instead of `--message`.

## Security and Usage Notes

- Use only files you own or have permission to modify.
- Hidden information is encrypted before embedding.
- The correct password is required for successful decryption.
- Steganography does not guarantee invisibility or protection against detection.
- Image resizing, recompression, audio transcoding, and text editing may damage or destroy hidden information.
- Keep passwords and sensitive files outside the public repository.

## Project Objective

The objective of StegoShield is to understand and implement practical data-hiding techniques, explore encryption integration, and study how different digital file formats can be used as carriers for confidential information.

# Base64 Encoder/Decoder

A simple CLI tool to encode and decode Base64 strings and files.

**More cybersecurity tools at [Entry To Cyber](https://entrytocyber.com)**

---

## Features

- Encode text to Base64
- Decode Base64 to text
- Encode/decode files
- Interactive mode
- Quiet mode for scripting

## Installation

```bash
git clone https://github.com/soufnow/base64-tool.git
cd base64-tool
```

No dependencies - Python 3.6+ only.

## Usage

### Encode Text

```bash
python base64_tool.py "Hello World"
# Output: SGVsbG8gV29ybGQ=
```

### Decode Text

```bash
python base64_tool.py "SGVsbG8gV29ybGQ=" -d
# Output: Hello World
```

### Encode File

```bash
python base64_tool.py image.png -f
```

### Decode to File

```bash
python base64_tool.py encoded.txt -f -d -o output.png
```

### Quiet Mode (for scripts)

```bash
echo "secret" | xargs python base64_tool.py -q
```

## Example Output

```
==================================================
        BASE64 ENCODER/DECODER
==================================================

  Mode:   Encode
  Input:  Hello World

--------------------------------------------------
  Result: SGVsbG8gV29ybGQ=

--------------------------------------------------
  More tools: https://entrytocyber.com
==================================================
```

## Options

| Flag | Description |
|------|-------------|
| `-d, --decode` | Decode mode (default: encode) |
| `-f, --file` | Treat input as file path |
| `-o, --output` | Output decoded data to file |
| `-q, --quiet` | Output result only |

## Use Cases

- **API Development**: Encode credentials for Basic Auth
- **Data Transfer**: Encode binary data for JSON/XML
- **CTF Challenges**: Quick Base64 operations
- **Email Attachments**: Encode files for MIME

## Related Tools

- [Hash Generator](https://github.com/soufnow/hash-generator) - MD5/SHA hashing
- [Password Generator](https://github.com/soufnow/password-generator) - Secure passwords
- [Subnet Calculator](https://entrytocyber.com/subnet-mask-calculator.html) - Network subnetting
- [Entry To Cyber](https://entrytocyber.com) - Cybersecurity resources

## Author

**Soufiane Taoufik** - [entrytocyber.com](https://entrytocyber.com)

## License

MIT License

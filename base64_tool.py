#!/usr/bin/env python3
"""
Base64 Encoder/Decoder - Encode and decode Base64 strings and files.

Author: Soufiane Taoufik
Website: https://entrytocyber.com
"""

import argparse
import base64
import sys
import os


def encode_text(text: str) -> str:
    """Encode text to Base64."""
    return base64.b64encode(text.encode('utf-8')).decode('utf-8')


def decode_text(encoded: str) -> str:
    """Decode Base64 to text."""
    return base64.b64decode(encoded).decode('utf-8')


def encode_file(filepath: str) -> str:
    """Encode file contents to Base64."""
    with open(filepath, 'rb') as f:
        return base64.b64encode(f.read()).decode('utf-8')


def decode_to_file(encoded: str, output_path: str) -> None:
    """Decode Base64 and write to file."""
    with open(output_path, 'wb') as f:
        f.write(base64.b64decode(encoded))


def is_valid_base64(s: str) -> bool:
    """Check if string is valid Base64."""
    try:
        base64.b64decode(s, validate=True)
        return True
    except Exception:
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Base64 Encoder/Decoder",
        epilog="More tools at: https://entrytocyber.com"
    )

    parser.add_argument("input", nargs="?", help="Text to encode/decode or file path")
    parser.add_argument("-d", "--decode", action="store_true",
                        help="Decode Base64 (default is encode)")
    parser.add_argument("-f", "--file", action="store_true",
                        help="Treat input as file path")
    parser.add_argument("-o", "--output", metavar="FILE",
                        help="Output to file (for decoding)")
    parser.add_argument("-q", "--quiet", action="store_true",
                        help="Output result only")

    args = parser.parse_args()

    # Interactive mode
    if not args.input:
        if not args.quiet:
            print("\n" + "=" * 50)
            print("        BASE64 ENCODER/DECODER")
            print("=" * 50)

        mode = input("\n  [E]ncode or [D]ecode? ").strip().lower()
        args.decode = mode.startswith('d')
        args.input = input("  Enter text: ").strip()

        if not args.input:
            print("Error: No input provided", file=sys.stderr)
            sys.exit(1)

    # File mode
    if args.file:
        if not os.path.isfile(args.input):
            print(f"Error: File not found: {args.input}", file=sys.stderr)
            sys.exit(1)

        if args.decode:
            # Read base64 from file and decode
            with open(args.input, 'r') as f:
                encoded = f.read().strip()
            if args.output:
                decode_to_file(encoded, args.output)
                result = f"Decoded to: {args.output}"
            else:
                result = decode_text(encoded)
        else:
            result = encode_file(args.input)
    else:
        # Text mode
        try:
            if args.decode:
                result = decode_text(args.input)
            else:
                result = encode_text(args.input)
        except Exception as e:
            print(f"Error: Invalid input - {e}", file=sys.stderr)
            sys.exit(1)

    # Output
    if args.quiet:
        print(result)
    else:
        print("\n" + "=" * 50)
        print("        BASE64 ENCODER/DECODER")
        print("=" * 50)
        print(f"\n  Mode:   {'Decode' if args.decode else 'Encode'}")

        if args.file:
            print(f"  File:   {args.input}")
        else:
            display = args.input[:35] + "..." if len(args.input) > 35 else args.input
            print(f"  Input:  {display}")

        print("\n" + "-" * 50)

        if len(result) > 500:
            print(f"  Result ({len(result)} chars):")
            print(f"  {result[:200]}...")
            print(f"  ...{result[-100:]}")
        else:
            print(f"  Result: {result}")

        print("\n" + "-" * 50)
        print("  More tools: https://entrytocyber.com")
        print("=" * 50 + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Fastest Run-Length Encoder.

Reads the one line in /input/<id>.in (1 to 900,000 lowercase
letters) and writes its run-length encoding to /output/<id>.out:
aaabbc becomes a3b2c1, every run carrying its count, even 1.

Method, hand-written 2026-12-21 after a GitHub search returned
only zero-star hobby encoders: one pass over the raw bytes with a
bytearray sink. On a 900,000-letter line of short runs this beat
a str loop, itertools.groupby (sum and len forms) and a regex
finditer in local timing, and it imports nothing beyond os, so
interpreter start stays lean. The line end (LF, CRLF or none) is
stripped before encoding so it is never counted as a run.
Revised once by hand: bytearray sink over a list of strings.
"""
import os


def encode(data):
    if data.endswith(b"\n"):
        data = data[:-1]
        if data.endswith(b"\r"):
            data = data[:-1]
    if not data:
        return b""
    out = bytearray()
    prev = data[0]
    count = 1
    for byte in data[1:]:
        if byte == prev:
            count += 1
        else:
            out.append(prev)
            out += str(count).encode()
            prev = byte
            count = 1
    out.append(prev)
    out += str(count).encode()
    return bytes(out)


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    os.makedirs("/output", exist_ok=True)
    for name in names:
        with open("/input/" + name, "rb") as handle:
            result = encode(handle.read())
        with open("/output/" + name[:-3] + ".out", "wb") as handle:
            handle.write(result + b"\n")


if __name__ == "__main__":
    main()

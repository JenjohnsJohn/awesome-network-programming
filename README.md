# Awesome Network programming

Decode length-prefixed messages across arbitrary reads.

## Decision

A single stream read may contain a partial prefix or several messages. Compare a delimiter protocol, which needs escaping for arbitrary bytes, with a two-byte unsigned big-endian size. Pass the returned remainder into the next call. Treat any leftover bytes at EOF as a truncated frame.

## Reading path

1. [Understand partial reads](https://docs.python.org/3/howto/sockets.html)
2. [Compare network byte order formats](https://docs.python.org/3/library/struct.html)
3. [Consider readexactly for asynchronous code](https://docs.python.org/3/library/asyncio-stream.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def decode(data):
    frames = []
    start = 0
    while start + 2 <= len(data):
        size = int.from_bytes(data[start:start+2], "big")
        if size > 4096:
            raise ValueError("oversize frame")
        end = start + 2 + size
        if end > len(data):
            break
        frames.append(data[start+2:end])
        start = end
    return frames, data[start:]

assert decode(b"\x00\x01A\x00") == ([b"A"], b"\x00")
assert decode(b"\x00\x02A") == ([], b"\x00\x02A")
assert decode(b"\x00\x00\x00\x01B") == ([b"", b"B"], b"")
```

## Limitations

Frames are capped at 4096 bytes. Bound the read size and idle time separately in a real server. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

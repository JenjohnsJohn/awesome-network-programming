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


if __name__ == "__main__":
    assert decode(b"\x00\x01A\x00") == ([b"A"], b"\x00")
    assert decode(b"\x00\x02A") == ([], b"\x00\x02A")
    assert decode(b"\x00\x00\x00\x01B") == ([b"", b"B"], b"")
    print("All examples passed")

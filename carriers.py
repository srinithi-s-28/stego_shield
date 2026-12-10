from pathlib import Path
from PIL import Image
import wave, struct

MAGIC = b"CRYPHAXP"
ZW0, ZW1 = "\u200b", "\u200c"
TEXT_MARK = "\u2063CRYPHAX_START\u2063"
TEXT_END = "\u2063CRYPHAX_END\u2063"

def pack(payload: bytes) -> bytes:
    return MAGIC + len(payload).to_bytes(4, "big") + payload

def unpack(blob: bytes) -> bytes:
    if len(blob) < 12 or blob[:8] != MAGIC:
        raise ValueError("No CRYPHA-X payload found.")
    n = int.from_bytes(blob[8:12], "big")
    if n < 1 or len(blob) < 12+n:
        raise ValueError("Payload is incomplete or corrupted.")
    return blob[12:12+n]

def bits(data):
    for b in data:
        for s in range(7, -1, -1):
            yield (b >> s) & 1

def bytes_from_bits(seq):
    out, cur, count = bytearray(), 0, 0
    for bit in seq:
        cur = (cur << 1) | bit
        count += 1
        if count == 8:
            out.append(cur); cur = 0; count = 0
    if count:
        raise ValueError("Incomplete hidden data.")
    return bytes(out)

def _extract_lsb(values):
    it = iter(values)
    header = bytes_from_bits(_take(it, 96))
    if header[:8] != MAGIC:
        raise ValueError("No CRYPHA-X payload found.")
    length = int.from_bytes(header[8:12], "big")
    return bytes_from_bits(_take(it, length*8))

def _take(it, n):
    for _ in range(n):
        try: yield next(it)
        except StopIteration: raise ValueError("Carrier does not contain complete data.")

def hide_image(cover, output, payload):
    im = Image.open(cover).convert("RGB")
    data = pack(payload)
    if len(data)*8 > im.width*im.height*3:
        raise ValueError("Image capacity is too small. Use a larger PNG.")
    pix = list(im.getdata()); bitit = iter(bits(data)); new = []
    for px in pix:
        ch = list(px)
        for i in range(3):
            try: ch[i] = (ch[i] & 254) | next(bitit)
            except StopIteration: break
        new.append(tuple(ch))
    im.putdata(new); Path(output).parent.mkdir(parents=True, exist_ok=True)
    im.save(output, "PNG")

def extract_image(path):
    im = Image.open(path).convert("RGB")
    return _extract_lsb((c & 1 for px in im.getdata() for c in px))

def hide_audio(cover, output, payload):
    data = pack(payload)
    with wave.open(str(cover), "rb") as w:
        params, frames = w.getparams(), bytearray(w.readframes(w.getnframes()))
    width = params.sampwidth
    if width not in (1, 2):
        raise ValueError("WAV must be 8-bit or 16-bit PCM.")
    if len(data)*8 > len(frames):
        raise ValueError("WAV capacity is too small. Use a longer WAV.")
    it = iter(bits(data))
    for i in range(len(frames)):
        try: frames[i] = (frames[i] & 254) | next(it)
        except StopIteration: break
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(output), "wb") as w:
        w.setparams(params); w.writeframes(bytes(frames))

def extract_audio(path):
    with wave.open(str(path), "rb") as w:
        width = w.getsampwidth()
        frames = w.readframes(w.getnframes())
    if width not in (1, 2):
        raise ValueError("WAV must be 8-bit or 16-bit PCM.")
    return _extract_lsb((b & 1 for b in frames))

def hide_text(cover, output, payload):
    text = Path(cover).read_text(encoding="utf-8")
    encoded = "".join(ZW1 if b else ZW0 for b in bits(pack(payload)))
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    Path(output).write_text(text + "\n" + TEXT_MARK + encoded + TEXT_END, encoding="utf-8")

def extract_text(path):
    text = Path(path).read_text(encoding="utf-8")
    if TEXT_MARK not in text or TEXT_END not in text:
        raise ValueError("No CRYPHA-X payload found in text file.")
    hidden = text.split(TEXT_MARK, 1)[1].split(TEXT_END, 1)[0]
    vals = [1 if c == ZW1 else 0 for c in hidden if c in (ZW0, ZW1)]
    return unpack(bytes_from_bits(vals))

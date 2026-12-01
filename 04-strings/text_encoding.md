# Text, Bytes and Encodings
Memory holds numbers, not letters. An **encoding** is the agreement that maps characters to numbers and numbers to bytes.

## 1. Characters become numbers
- **ASCII** (1960s) maps 128 characters to 0-127: `'A'` is 65, `'a'` is 97, `'0'` is 48. Enough for English only.
- **Unicode** gives every character in every writing system (and emoji) a unique number called a **code point**, written `U+0041` for `'A'`. There are over 1.1 million possible code points.
- In Python, `ord('A')` gives the code point and `chr(65)` converts back.

## 2. Code points become bytes
Unicode says which number a character is. An **encoding** says how to store that number as bytes.
| Encoding | Bytes per character | Notes |
|---|---|---|
| ASCII | 1 | 128 characters only |
| Latin-1 | 1 | 256 characters, Western European |
| **UTF-8** | 1 to 4 | The web standard. ASCII text is identical in UTF-8 |
| UTF-16 | 2 or 4 | Windows, Java, JavaScript internals |
| UTF-32 | 4 | Simple but wasteful |

UTF-8 uses 1 byte for English letters, 2 for `é`, 3 for `€` and most Asian characters, and 4 for emoji.

## 3. `str` and `bytes` are different types
- `str`: a sequence of Unicode characters (what you read and write).
- `bytes`: a sequence of numbers 0-255 (what files, networks and memory hold).
```py
'café'.encode('utf-8')          # str -> bytes   b'caf\xc3\xa9'
b'caf\xc3\xa9'.decode('utf-8')  # bytes -> str   'café'
```
`len(str)` counts characters. `len(bytes)` counts bytes. They differ for anything outside ASCII.

C++ comparison: `std::string` is a sequence of bytes and knows nothing about encoding. A Python `str` is real text.

## 4. What goes wrong
- **Wrong decoder, garbled text (mojibake):** decoding UTF-8 bytes as Latin-1 turns `é` into `Ã©`.
- **Cannot encode:** `'€'.encode('ascii')` raises `UnicodeEncodeError`.
- **Invalid bytes:** `b'\xff'.decode('utf-8')` raises `UnicodeDecodeError`.
- **Looks the same, not equal:** `é` can be one character (`U+00E9`) or `e` plus a combining accent (`U+0065 U+0301`). Use `unicodedata.normalize('NFC', text)` before comparing.
- **One symbol, several code points:** some emoji are sequences, so `len()` can surprise you.

## 5. Rules of thumb
1. Use UTF-8 everywhere.
2. Decode bytes to `str` as early as possible, work with `str`, and encode as late as possible.
3. Always pass `encoding='utf-8'` to `open()` for text files (see section 15).
4. Never guess the encoding in production. Find out what the source uses.

See `text_encoding.py`.

## Key takeaways
1. Text is numbers plus an agreement on how to read them.
2. Unicode assigns numbers, encodings (UTF-8) turn them into bytes.
3. `str` is text, `bytes` is raw data. Convert explicitly.
4. Garbled text almost always means the wrong encoding was used to decode.

## Exercises
1. Print `ord(c)` for each letter of your name. Print `chr(ord('a') - 32)`. What happened?
2. Encode `'Hello, 世界 😀'` in UTF-8, UTF-16 and UTF-32. Compare the byte lengths.
3. Make mojibake on purpose, then repair it with `.encode('latin-1').decode('utf-8')`.
4. Write a function that converts lowercase to uppercase using only `ord` and `chr`.

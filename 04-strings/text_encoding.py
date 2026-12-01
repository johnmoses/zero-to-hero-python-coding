"""
Characters, code points and bytes
"""
import unicodedata

# Characters are numbers
for ch in ('A', 'a', '0', ' ', 'é', '€', '世', '😀'):
    print(f'{ch!r:>6}  code point U+{ord(ch):04X}  decimal {ord(ch)}')
print(chr(72), chr(105), chr(0x1F600))

# Uppercase and lowercase letters differ by 32 in ASCII
print('a ->', ord('a'), '| A ->', ord('A'), '| difference:', ord('a') - ord('A'))

# Same text, different encodings, different byte counts
text = 'Hello, 世界 😀'
print('\nlen(text) characters:', len(text))
for name in ('utf-8', 'utf-16', 'utf-32'):
    data = text.encode(name)
    print(f'{name:<7} {len(data):>3} bytes')
print('utf-8 bytes:', text.encode('utf-8'))

# UTF-8 byte length per character
for ch in ('A', 'é', '€', '😀'):
    print(f'{ch!r:>4} -> {len(ch.encode("utf-8"))} byte(s) in UTF-8:', ch.encode('utf-8'))

# str versus bytes
s = 'café'
b = s.encode('utf-8')
print('\nstr  :', s, len(s))
print('bytes:', b, len(b))
print('back :', b.decode('utf-8'))
print('first byte as number:', b[0], '| type:', type(b[0]).__name__)

# Errors when the encoding does not fit
try:
    '€'.encode('ascii')
except UnicodeEncodeError as e:
    print('\nUnicodeEncodeError:', e)
try:
    b'\xff'.decode('utf-8')
except UnicodeDecodeError as e:
    print('UnicodeDecodeError:', e)
print('with errors="replace":', b'caf\xff'.decode('utf-8', errors='replace'))

# Mojibake: decoding with the wrong encoding, then repairing it
garbled = 'café'.encode('utf-8').decode('latin-1')
print('\nmojibake:', garbled)
print('repaired:', garbled.encode('latin-1').decode('utf-8'))

# Looks equal, is not equal: normalisation
one = '\u00e9'          # é as one code point
two = 'e\u0301'         # e + combining accent
print('\nlooks the same:', one, two)
print('equal:', one == two, '| lengths:', len(one), len(two))
print('equal after NFC:', unicodedata.normalize('NFC', one) == unicodedata.normalize('NFC', two))

# Emoji built from several code points
family = '👨‍👩‍👧'
print('\nfamily emoji:', family, '| len:', len(family), '| code points:', [hex(ord(c)) for c in family])

import base64, re

BLOB = '''ZQRmZQWwZwtlBGWxZwtlLmWxZwHmAwWvZmHlZwqwAwDlBGZ4ZwLjBQAvZzV3LmV5ZwN3AwWuAmVlZGMzZmDlLmMzZwp2AGZ4ZwZmMQZmZ2ZjLGZ3ZmDlLt=='''
KEY_A = ''.join(map(chr,[79,86,69,82,76,79,82,68]))
KEY_B = ''.join(map(chr,[78,65,77,69,76,69,83,83]))

def r13(s):
    import codecs
    return codecs.decode(s, 'rot_13')

def bx(h, k):
    d = bytes.fromhex(h); kb=k.encode()
    return bytes([b ^ kb[i%len(kb)] for i,b in enumerate(d)]).decode()

def unrail(cipher, rails=4):
    pattern=[]
    rail=0; direction=1
    for _ in cipher:
        pattern.append(rail)
        rail += direction
        if rail == rails-1 or rail == 0:
            direction *= -1
    counts=[pattern.count(r) for r in range(rails)]
    pos=0; rows=[]
    for c in counts:
        rows.append(list(cipher[pos:pos+c])); pos += c
    out=[]
    idx=[0]*rails
    for r in pattern:
        out.append(rows[r][idx[r]]); idx[r]+=1
    return ''.join(out)

def unvig(text, key):
    out=[]; ki=0
    for ch in text:
        if ch.isalpha():
            base = 65 if ch.isupper() else 97
            k = ord(key[ki % len(key)].lower()) - 97
            out.append(chr((ord(ch)-base-k)%26+base))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)

x = r13(BLOB)
x = base64.b64decode(x).decode()
x = bx(x, KEY_A)
x = unrail(x, 4)
x = unvig(x, KEY_B)

print(x)
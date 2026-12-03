import sys
data = open(sys.argv[1], "rb").read()
print("size", len(data))
i = 8
def leb(i):
    r = s = 0
    while True:
        b = data[i]; i += 1
        r |= (b & 0x7f) << s; s += 7
        if b < 0x80: return r, i
while i < len(data):
    sid = data[i]; i += 1
    size, i = leb(i)
    end = i + size
    if sid == 0:
        n, j = leb(i)
        print("custom", data[j:j+n].decode(errors="replace"), size)
    else:
        print("section", sid, size)
    i = end

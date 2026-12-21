import re
def key(t):
    t = t.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    t = re.sub(r"^[^A-Za-z]+|[^A-Za-z]+$", '', t)
    t = re.sub(r"'s$", '', t, flags=re.I)
    return t.lower()

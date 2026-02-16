def ReverseStr(data):
    revdata=""
    for d in data:
        revdata=d+revdata
    return revdata
print(ReverseStr("hello"))
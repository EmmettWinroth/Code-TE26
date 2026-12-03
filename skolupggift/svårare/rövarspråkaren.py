out = ""
mode = str(input(" 1 = Svenska till rövar\n 2 = rövar till svenska \n vad vill do göra: "))
skip = ["å","ö","ä","u","o","i","e","a","\t"," "]
work = []

def sv_röv(inp,skip=["å","ö","ä","u","o","i","e","a","\t"," "]):
    for i in range(len(inp)):
        work.append(inp[i])

    for j in range(len(inp)):
        if work[j] not in skip:
            work[j] = work[j]+"o"+work[j]

    return "".join(work)

def röv_sv(inp,work="",steps=0,skip=["å","ö","ä","u","o","i","e","a","\t"," "]):
    steps = len(inp)
    while steps != 0:
        if inp[0] in skip:
            steps -= 1
            work = work + inp[0]
            inp = inp[1:len(inp)]
        else:
            steps -= 3
            work = work + inp[0]
            inp = inp[3:len(inp)]
    return work

if mode == "1":
    out = sv_röv(str(input("ange text: ")))
elif mode == "2":
    out = röv_sv(str(input("ange text: ")))
print(out)
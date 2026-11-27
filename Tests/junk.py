skip = ["å","ö","ä","u","o","i","e","a","\t"," "]
inp = "hohelollolo"
work = ""
for i in range(5):
    if inp[0] in skip:
        work = work+inp[0]
        inp = inp[1:]
    elif inp[0] not in skip:
        work = work+inp[0]
        inp = inp[3:]
    else:
        done = True
    print(work)
    print(inp)
print(work)
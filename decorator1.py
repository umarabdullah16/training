def greet(oldfunc):
    def newfunc(name):
        return "Hello "+str(oldfunc(name))
    return newfunc

@greet
def getname(name):
    return name
print(getname("umar"))


def triple(oldfunc):
    def newfunc(val):
        return 3*oldfunc(val+100)
    return newfunc
@greet
@triple
def cube(n):
    return n**3
print(cube(10))




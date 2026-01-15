import sys
def mult(n):
    for i in range(1,10):
        result=n*i
        print(n,"x",i,"=",result)
if __name__=="__main__":
    if len(sys.argv)<2:
        print("error")
    else:
        n=int(sys.argv[1])
        print(mult(n)) 
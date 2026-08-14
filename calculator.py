int1=(int(input("Enter a number :")))
opreator=input("input a number : ")
int2=(int(input("Enter a number :")))
if(opreator=="+"):
    print("result",int1+int2)
elif(opreator=="-"):
    print("result",int1-int2)
elif(opreator=="*"):
    print("result",int1*int2)
elif(opreator=="/"):
    if(int2==0):
        print("error")
    else: 
        print("Result",int1/int2)
else:
    print("invalid opreator")
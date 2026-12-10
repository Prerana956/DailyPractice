def division(a,b):
    while(True):
        try:
            c = a/b
            print(c)
            break
        except:
            print("\n the dividion by 0 is not allowed")
        finally:
            if(b==0):
                b=eval(input("\n please reebter denominator:"))
division(5,0)
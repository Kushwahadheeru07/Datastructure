def factorail(n):
    ##base conditon
    if n==0:
        return 1
    else:
        return n*factorail(n-1)
    
n=5
print(factorail(n))
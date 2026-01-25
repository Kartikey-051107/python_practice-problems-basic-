n=int(input("enter a no n="))
s=65+n-1

for i in range(0,n):
    start=s-i
    for j in range(s-i,s+1):
        print(chr(j),end="")
    print()
    
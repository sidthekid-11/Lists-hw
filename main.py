start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

s = []
es = []
os = []

for i in range(start, end + 1):
    sq = i * i   
    s.append(sq)  
#maam like this?
    if sq % 2 == 0:
        es.append(sq)
    else:
        os.append(sq)

print("Squares:", s)
print("Even squares:", es)
print("Odd squares:", os)
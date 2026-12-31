
# if the four input password allow only numbers
from string import digits 

for i in digits:
    for j in digits:
        for k in digits:
            for l in digits:
                print(i,j,k,l)

# if the four input password allow only alphabets
from string import ascii_letters

for p in ascii_letters:
    for q in ascii_letters:
        for r in ascii_letters:
            for s in ascii_letters:
                print(p,q,r,s)


# if the four input password allow only alphabets, digit, punctuation
from string import ascii_letters, digits, punctuation

for a in ascii_letters + digits + punctuation:
    for b in ascii_letters + digits + punctuation:
        for c in ascii_letters + digits + punctuation:
            for d in ascii_letters + digits + punctuation:
                print(a,b,c,d)



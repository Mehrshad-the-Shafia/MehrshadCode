# Groups
g1 = ["A","D","G","J","M","P","S","V","Y"]
g2 = ["B","E","H","K","N","Q","T","W","Z"]
g3 = ["C","F","I","L","O","R","U","X"]
# Subgroups
sg = [["A","D","G"],["J","M","P"],["S","V","Y"],["B","E","H"],["K","N","Q"],["T","W","Z"],["C","F","I"],["L","O","R"],["U","X"]]
# Getting group number from each letter
def get_group(letter):
    letter = letter.upper()
    if  letter in g1:
        return 1
    elif letter in g2:
        return 2
    elif letter in g3:
        return 3
    else:
        return None
# Getting subgroup number from each letter
def get_subgroup(letter):
    letter = letter.upper()
    for i, subgroup in enumerate(sg,1):
        if letter in subgroup:
            return i
    return None
# Getting position of a nummber in groups for each letter
def get_position(letter):
    letter = letter.upper()
    if letter in g1:
        return g1.index(letter) + 1
    elif letter in g2:
        return g2.index(letter) + 1
    elif letter in g3:
        return g3,index(letter) + 1
    else:
        return None
# Prime numbers for spaces and punctuation
def get_prime():
    prime_num = sympy.primerange(5,5000)
    return list(prime_num)
prime_out = get_prime()
# Encoding
def encoder(text):
    text = text.upper()
    encoded = []
    prime-index = 0
# Making the 3-digit numbers and prime numbers sensable
    for ch in text:
        if ch.isalpha():
            g = get_group(ch)
            sg = get_subgroup(ch)
            pos = get_position(ch)
            code = f"{g}{sg}{pos}"
            encoded.append(code)
        elif ch == " " or not ch.isalnum():
            prime = prime_out[prime_index]
            prime_index += 1
            encoded.append(str(prime))
        else:
            pass
    return " ".join(encoded)

encoded = encoder("hi")
print("Encoded:",encoded)

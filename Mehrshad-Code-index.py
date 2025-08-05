import sympy
# Groups
g1 = ("A","D","G","J","M","P","S","V","Y")
g2 = ("B","E","H","K","N","Q","T","W","Z")
g3 = ("C","F","I","L","O","R","U","X")
# Subgroups
sg = (("A","D","G"),("J","M","P"),("S","V","Y"),("B","E","H"),("K","N","Q"),("T","W","Z"),("C","F","I"),("L","O","R"),("U","X"))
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
        return g3.index(letter) + 1
    else:
        return None
# Prime numbers for spaces and punctuation
def get_prime():
    prime_list = []
    prime_num = sympy.primerange(5,10000)
    prime_list = prime_list.append(prime_num)
primer = get_prime()
# Encoding
def encoder(text):
    text = text.upper()
    encoded = []
    the_prime = 0

    for ch in text:
        if ch.isalpha():
            g = get_group(ch)
            sg = get_subgroup(ch)
            pos = get_position(ch)
            code = f"{g}{sg}{pos}"
            encoded.append(code)
        elif ch == " " or not ch.isalnum():
            prime = primer[the_prime]
            the_prime += 1
            encoded.append(str(prime))
        else:
            pass
        e = "".join(encoded)
        return e
# Decoding
def decoder(cotext):
    parts = cotext.split()
    decoded = []
    for part in parts:
        if part.isdigit():
            if part[0] not in ["1", "2", "3"]:
                 r = decoded.append(" ")
                 return r
            else:
                if len(part) != 3:
                    r = decoded.append("$")
                    return r
                    continue
                else:
                    # example is "k"
                    cg = int(part[0]) #2
                    cpos = int(part[2])
                    cpos = cpos - 1
                    if cg == 1:
                        r = g1[cpos]
                    elif cg == 2:
                        r = g2[cpos]
                    elif cg == 3:
                        r = g3[cpos]
                    else:
                        pass
                    return r
                            
                
#

f = decoder("5")
print(f)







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
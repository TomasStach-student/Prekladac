

def translation(slovo):
    x="aeiouy"
    y="bcdfghjklmnpqrstvwxyz"
    z=" "
    count=0
    while count<len(slovo):
        if slovo[count]in x:
            z+=slovo[count]
            count+=3
        elif slovo[count]in y:
            z += slovo[count]
            count += 2
        else:
            z+=slovo[count]
            count += 1
    return z
print(translation("heeeeloliooo"))
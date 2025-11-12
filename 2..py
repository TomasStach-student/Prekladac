import random

def translation(slovo):
    x="aeiouy"
    y="bcdfghjklmnpqrstvwxyz"
    z=" "
    count=0
    while count<len(slovo):
        if slovo[count]in x:
            for i in range(3):
                z+=slovo[count]
            count+=1
        elif slovo[count]in y:
            a=random.randint(0,5)
            z+=slovo[count]
            z+=x[a]
            count+=1
        else:
            z+=slovo[count]
            count+=1
    return z

print(translation("hello"))
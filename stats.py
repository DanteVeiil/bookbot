def get_num_words(frank):
    with open(frank) as k:
        f = k.read()
        franker = f.split()
        k = len(franker)
        return k

def letters(frank):
    with open(frank)as k:
        resu = {}
        resul = []

        fk = k.read()
        franker = fk.lower()
        for i in franker:
            if i in resu:
                resu[i] += 1
            else:
                resu[i] = 1

        return resu

def order(resu):
    resul = []
    for i in resu:
        s = {"char": i, "num": resu[i]}
        resul.append(s)
    
    return resul

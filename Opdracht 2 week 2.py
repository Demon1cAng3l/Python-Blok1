grootte = int(input("Hoe groot moet de vierkant zijn? "))
binnen_symbool = input("Welk symbool moet de binnenkant zijn? ")
rand_symbool = input("Welk symbool moet de rand zijn? ")


for rij in range(grootte):
    regel = ""
    for kolom in range(grootte):
        
        if rij == 0 or rij == grootte - 1 or kolom == 0 or kolom == grootte - 1:
            regel += rand_symbool
        else:
            regel += binnen_symbool
    print(regel)

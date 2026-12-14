#Aloitus

def alku():
    while True:
        print("Heräät kylmyyteen. Avatessasi silmäsi huomaat makaavasi lattialla. On liaan pimeää, joten et näe missä olet. Ilma on tunkkaista ja voit kuulla",
            "jonkin koputtavan ikkunaan.\nMitä teet?")
        print()
        vaihtoehto = input("1. Katso ympärillesi, 2. Mene ääntä kohti, 3. Tunnustelo kannatko mitään. 4. Mene takas nukkumaan (Lopeta peli) (Valitse 1, 2, 3 tai 4): ")

        if vaihtoehto == "1":  # tässä näät miten eri valinnat johtavat eri funktioihin.
            katso_ympärillesi()
        elif vaihtoehto == "2":
            ikkuna()
        elif vaihtoehto == "3":
            tarkista_taskut()
        elif vaihtoehto == "4":
            print("(Valitsit 4) Nukahdat takaisin.")
            print()
            print("Kiitos pelaamisesta! Avaa peli uudelleen jos haluat pelata uudestaan :D")
            break
        else:
            print("Valinta ei ole mahdollinen.")

def katso_ympärillesi():
    while True:
        print("(Valitsit 1) On liian pimeää nähdäksesi mitään. Huomaat kuitenkin kuunvalon loistavan vasemmanpuoleisen ikkunan läpi. Se on kuitenkin tarpeeksi",
        "näyttämään esineiden ääriviivat. \nMitä teet?")
        print()
        vastaus = input("1. Tunnustele seiniä. 2. Mene kohti isointa esinettä. 3. Palaa takaisin: ")
        
        if vastaus == "1":
            print("(Valitsit 1) Kun tunnustelet seiniä kädelläsi tunnet miten tapetti irtoaa helposti. Pystyt kuitenkin pysymään reitillä etkä harhaille ympäriinsä. Hetken kuluttua tunnet materiaalin vaihtuvan. Mitä tunnet ei ole enään seinä vaan ovi. \nHaluatko avat oven?")
            print()
            valinta = input("1. Kyllä. 2. Ei: ")
            if valinta == "1":
                # Laita tähän uusi funktio, joka jatkaa tarinaa oven jälkee. Esim. käytävä(): #
                pass # väliaikainen "pass", saa poistaa #

            elif valinta == "2":
                print("Menet takaisin.")
                print()

        elif vastaus == "3":
            break

def ikkuna():
    while True:
        print("(Valitsit 2) Kuulet kun lattialaudat narisevat jokaisella askeleella. Huomaat äänen kuuluvan läheisestä ikkunasta. Kun katsot siitä läpi huomaat",
        "metsää ympärilläsi. \nIkkuna itsessään on rikki ja lasinsiruja on ikkunalaudalla,"
        "\nMitä teet?")
        print()
        vastaus = input("1. Ota lasinsirut, 2. Katso kuinka korkea pudotus on, 3. Palaa takaisin: ")
        if vastaus == "1":
            print("(Valitsit 1) Otat varovasti lasinsirut ja laitat ne mukaasi.")

        if vastaus == "3":
            break
                    
def tarkista_taskut():
    with open("taskut.txt", "w", encoding="utf-8") as tiedosto:
        tiedosto.write("Tulitikkuaski, Kuva, Kynä")

    print("(Valitsit 3) Tunnustelet taskujasi ja huomaat kantavasi seuraavia esineitä: ")
    with open("taskut.txt", encoding="utf-8") as tiedosto:
        sisältö = tiedosto.read()
        print(sisältö)

alku()

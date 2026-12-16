#Importataan time moduuli, jotta voidaan käyttää time.sleep() funktiota. Tämä kikka löytyi lähteissä mainitusta Youtube videosta.
import time

#Pelaajan tavarat
taskut = ["Kuva", "Kynä"]

#Tavaroiden tarkastaminen
def katso_taskut():
    print("Kannat seuraavia tavaroita:")

    #Näyttää tavarat
    for tavara in taskut:
        print("-", tavara)

#Tallentaa valinnat teksti tiedostoon, jotta käyttäjä voi katsoa sitä ja muistaa mitä teki
def tallenna_valinta(valinta):

    tallennetut = []

    #Lukee tiedoston
    try:
        with open("valinnat.txt", "r", encoding="utf-8") as tiedosto:
            for rivi in tiedosto:
                tallennetut.append(rivi.strip().lower())

    #Jos ei ole tiedostoa, niin ohittaa sen lukemisen
    except FileNotFoundError:
        pass

    #Jos valinta ei ole tiedostossa, niin tekee tiedoston ja lisää sen sinne
    if valinta.lower() not in tallennetut:
        with open("valinnat.txt", "a", encoding="utf-8") as tiedosto:
            tiedosto.write(valinta + "\n")

#Komennot
def kysy(kysymys):
    while True:
        vastaus = input(kysymys).strip().lower()

        #Kun pelaaja kirjoittaa: lopeta, missä vain pelin kohtaa
        #Lopettaa pelin
        if vastaus == "lopeta":
            print("Peli lopetettu. Kiitos pelaamisesta!")
            quit()

        #Kun pelaaja kirjoittaa: taskut, missä vain pelin kohtaa
        #Näyttää mitä pelaaja omistaa
        elif vastaus == "taskut":
            katso_taskut()
            continue

        #Kun pelaaja kirjoittaa: käytä, missä vain pelin kohtaa.
        #Käyttää tavaran minkä pelaaja kirjoittaa, esim. Kuva
        elif vastaus == "käytä":
            kayta_tavaraa()
            continue

        else:
            return vastaus
        
#Tavaroiden käyttäminen
def kayta_tavaraa():
    print("Mitä haluat käyttää? ")

    tavara = kysy("Esine: ")
    if tavara == "takaisin":
        return

    #Jos pelaaja kirjoittaa, kuva, kun on valitsemassa tavaran käyttämistä:
    if tavara == "kuva":
        if "Kuva" in taskut:
            print("Kuva on rutattu. Suoristamisen jälkeen huomaat kuvan olevan sinusta.")
            print("Kääntäessäsi kuvan huomaat sen takana lukevan: 9524")
            print("Mitä varten numero on siinä?")

        #Jos pelaajalla ei ole kuvaa:
        else:
            print("Sinulla ei ole kuvaa.")

    #Jos pelaaja kirjoittaa, kynä, kun on valitsemassa tavaran käyttämistä:
    elif tavara == "kynä":
    
        if "Kynä" in taskut:
            print("Kynä on lyijykynä, se vaikuttaa olevan ehjä.")

        #Jos pelaajalla ei ole kynää:
        else:
            print("Sinulla ei ole kynää")

    #Jos pelaaja kirjoittaa, lasinsirut, kun on valitsemassa tavaran käyttämistä:
    elif tavara == "lasinsirut":
        if "Lasinsirut" in taskut:
            print("Lasinsirut ovat peräisin ikkunasta. Ne ovat hyviä teräviä ja hauraita.")

        #Jos pelaajalla ei ole lasinsiruja:
        else:
            print("Sinulla ei ole lasinsiruja")

    #Jos pelaaja kirjoittaa, rikkinäinen kartta, kun on valitsemassa tavaran käyttämistä:
    elif tavara == "rikkinäinen kartta":
        if "Rikkinäinen kartta" in taskut:
            print("Löysit kartan auton penkiltä. Vaikka se on rikkinäinen ja kulunut sitä pystyy lukemaan.")
            print("Kartta vaikuttaa näyttävän lähialueen. Siinä näkyy pieni talo metsän keskellä. Päättelet tämän olevan sijaintisi.")
            print("Huomaat, miten kauempana vaikuttaa olevan jokin kylä. Ehkä saat sieltä vastauksia tilanteeseesi?")

        #Jos pelaajalla ei ole rikkinäistä karttaa:
        else:
            print("Sinulla ei ole karttaa")


    #Jos pelaaja kirjoittaa, autonavaimet, kun on valitsemassa tavaran käyttämistä:
    elif tavara == "autonavaimet":
        if "Autonavaimet" in taskut:
            print("Löysit autonavaimet kuluneesta kassakaapista. Ne näyttävät vanhoilta ja mekaanisilta.")
            print("Ehkä auto on vielä jossain?")

        #Jos pelaajalla ei ole autonavaimia:
        else:
            print("Sinulla ei ole autonavaimia")


        #Jos pelaaja kirjoittaa jotakin, mitä ei vielä omista:
    else:
        print("Et voi käyttää kyseistä esinettä")
    
def intro():
    open("valinnat.txt", "w", encoding="utf-8").close()

    print("Tervetuloa seikkailupeliin!")
    print("Tässä pelissä voit tehdä valintoja, jotka vaikuttavat tarinan kulkuun.")
    time.sleep(2)
    print("Voit kirjoittaa 'lopeta' missä tahansa pelin kohdassa lopettaaksesi pelin.")
    time.sleep(2)
    print("Voit kirjoittaa 'taskut' missä tahansa pelin kohdassa nähdäksesi mitä tavaroita kannat.")
    time.sleep(2)
    print("Voit kirjoittaa 'käytä' missä tahansa pelin kohdassa käyttääksesi tavaraa, jonka olet löytänyt. (Tämä kannattaa muistaa!)")
    time.sleep(3)
    print("Onnea seikkailuun!")
    time.sleep(3)
    print()
    print("------------------------------------------------------------------")
    print()
    aloitus()

#Aloitus
def aloitus():
    while True:
        print("Heräät kylmyyteen, avatessasi silmäsi huomaat makaavasi lattialla. Kuunvalon ansiosta näet ympärillesi.")
        print("Ilma on tunkkaista. Missä tahansa oletkin, paikka vaikuttaa hylätyltä. Et tiedä miten jouduit tänne, muistisi on sakea.")
        print("Kuulet jonkin koputtavan ikkunaan")

        while True:
            print("1. Katso ympärillesi")
            print("2. Mene ääntä kohti")
            print("3. Katso kannatko mitään")
            print("4. Lopeta peli")

            aloitus_valinta = kysy("Mitä teet? ")
            print()

            #Pelaaja katsoo ympärille. Menee katso_ymparille() kohtaan
            if aloitus_valinta == "1":
                tallenna_valinta("Katsoi ympärille")
                katso_ymparille()

            #Pelaajaa menee ääntä kohti. Menee aani() kohtaan
            elif aloitus_valinta == "2":
                tallenna_valinta("Katsoi äänen")
                aani()

            #Pelaaja katsoo mitä hänellä on. Menee katso_taskut() kohtaan
            elif aloitus_valinta == "3":
                katso_taskut()

            #Pelaaja lopettaa pelin
            elif aloitus_valinta == "4":
                print("Peli lopetettu. Kiitos pelaamisesta!")
                quit()

            #Pelaaja syöttää valinnan, joka ei ole mahdollinen
            else:
                print("Valitse jokin vaihtoehdoista (1, 2, 3 tai 4)")

# Reitti 1 (main)
def katso_ymparille(): 
    print("Katsot ympärillesi. Oikealla näkyy vaatekaappi ja vasemmallasi on ovi.")
    while True:
        print("1. Tutki vaatekaappia")
        print("2. Mene ovelle")
        print("3. Mene takaisin")

        yleiskatsaus_valinta = kysy("Minne haluat mennä? ")
        print()
        #Pelaaja tutkii vaatekaapin. Menee kaappi() kohtaan
        if yleiskatsaus_valinta == "1":
            tallenna_valinta("Katsoi vaatekaapin")
            kaappi()

        #Pelaaja menee ovelle/käytävälle. Menee kaytava() kohtaan
        elif yleiskatsaus_valinta == "2":
            tallenna_valinta("Meni ovelle")
            kaytava()

        #Pelaaja menee takaisin aloitukseen. Menee aloitus() kohtaan
        elif yleiskatsaus_valinta == "3":
            return

        #Pelaaja valitsee valinnnan, joka ei ole mahdollinen
        else:
            print("Valitse jokin vaihtoehdoista (1, 2 tai 3)")

#Reitti 2 (side quest)
def aani():
    print("Menet ääntä kohti, se vaikuttaa tulevan ikkunasta. Oksa koputtaa rikkinäistä ikkunaa tuulen takia.")
    while True:
        print("1. Tutki ikkunaa")
        print("2. Mene takaisin")

        aani_valinta = kysy("Mitä haluat tehdä? ")
        print()

        #Pelaaja menee ääntä kohti/tutkii ikkunan. Menee ikkuna() kohtaan
        if aani_valinta == "1":
            tallenna_valinta("Tutki ikkunan")
            ikkuna()

        #Pelaaja menee takaisin aloitukseen. Menee aloitus() kohtaan
        elif aani_valinta == "2":
            return

        #Pelaaja valitsee valinnan, joka ei ole mahdollinen
        else:
            print("Valitse jokin vaihtoehdoista (1 tai 2)")
            
#Ikkuna
def ikkuna():
    print("Menet ikkunalle. Huomaat sen olevan rikki, lasinsiruja on lattialla ja ikkunalaudalla.")
    print("Koputus tulee puun oksasta, mikä osuu ikkunaan tuulen takia.")

    while True:
        print("1. Katso ulos")
        print("2. Ota lasinsirut")
        print("3. Mene takaisin")

        ikkuna_valinta = kysy("Mitä haluat tehdä? ")
        print()

        #Pelaaja katsoo ikkunan läpi
        if ikkuna_valinta == "1":
            tallenna_valinta("Katsoi ulos")
            print("Ulkona on pimeää ja puita on kaikkialla. Olet metsässä.")

        #Pelaaja ottaa lasinsirut
        elif ikkuna_valinta == "2":
            tallenna_valinta("Otti lasinsirut")
            print("Sait seuraavan esineen: Lasinsirut")
            taskut.append("Lasinsirut")
            return

        #Pelaaja menee takaisin
        elif ikkuna_valinta == "3":
            return 

        #Pelaaja valitsee vaihtoehdon, joka ei ole mahdollinen
        else:
            print("Valitse jokin vaihtoehdoista (1, 2 tai 3)")

#Vaatekaappi
def kaappi():
    print("Avaat kaapin. Siellä ei ole mitään muuta kuin repeytyneitä vaatteita, ne ovat hyödyttömiä.")
    return

#Käytävä (main)
def kaytava():
    print("Ovi ei ole lukossa, se vaikuttaa olevan laho. Avatessasi oven huomaat olevasi käytävässä.")
    print("Oikealla on ovi, mikä on kiinni. Vasemmalla on huone, minkä ovi on jo auki.")

    while True:
        print("1. Oikealle")
        print("2. Vasemmalle")
        print("3. Takaisin")
        kaytava_kysymys = kysy("Minne haluat mennä? ")
        print()

        #Pelaaja menee oikealle ovelle. Menee oikea_ovi() kohtaan
        if kaytava_kysymys == "1":
            tallenna_valinta("Meni oikealle sijaitsevalle ovelle")
            oikea_ovi()

        #Pelaaja menee vasemmalle olevaan kassakaappihuoneeseen. Menee kassakaappihuone() kohtaan
        elif kaytava_kysymys == "2":
            tallenna_valinta("Meni vasemmalle kassakaappihuoneeseen")
            kassakaappihuone()

        #Pelaaja palaa takaisin edelliseen huoneeseen. Menee katso_ymparille() kohtaan
        elif kaytava_kysymys == "3":
            return

        #Pelaaja valitsee vaihtoehdon, joka ei ole mahdollinen
        else:
            print("Valitse jokin vaihtoehdoista (1, 2 tai 3)")


#Kassakaappi huone
def kassakaappihuone():
    print("Päätät mennä vasemmalla olevaan huoneeseen. Huomaat miten siellä ei ole mitään muuta kuin pölyä, hämähäkinverkkoja, ja kassakaappi.")
    while True:
        print("1. Tutki kassakaappia")
        print("2. Mene takaisin")
        kassakaappihuone_kysymys = kysy("Mitä haluat tehdä? ")
        print()
        #Pelaaja tutkii kassakaappia. Menee kassakaappi() kohtaan
        if kassakaappihuone_kysymys == "1":
            tallenna_valinta("Katsoi kassakaappiin")
            print("Saavut kassakaapin luokse. Se on vanhahko ja vaikuttaa olevan lukossa.")
            print("Tarkemmalla katsonnalla huomaat sen tarvitsevan nelinumeroisen koodin.")
            kassakaappi()

        #Pelaaja menee takaisin käytävälle. Menee kaytava() kohtaan        
        elif kassakaappihuone_kysymys == "2":
            print("Päätät mennä takaisin")
            return
                #Pelaaja valitsee vaihtoehdon, joka ei ole mahdollinen
        else:
            print("Valitse jokin vaihtoehdoista (1 tai 2)")



#Kassakaappi
def kassakaappi():
    while True:
        print("Haluatko yrittää avata kassakaapin?")
        print("1. Kyllä")
        print("2. Ei")

        kassakaappi_kysymys = kysy("Valitse: ")
        print()
        #Tarvitsee 4 numeroisen koodin joka on 9524, pelaaja löytää sen kuva esineen takana

        if kassakaappi_kysymys == "1":
            koodi = kysy("Syötä koodi: ")
            print()

            #Jos koodi on oikein. Meenee autonavainten saamisen jälkeen kassakaappihuone() kohtaan 
            if koodi == "9524":
                print("Koodi on oikein! Kassakaappi narisee auki ja sisältä löytyy haaleita papereita sekä pölyisiä osakekirjoja.")
                print("Kaapista löytyy myös pölyiset autonavaimet, päätät ottaa ne talteen.")
                print("Sait seuraavan esineen: Autonavaimet")
                taskut.append("Autonavaimet")
                return 
            
            #Jos koodi on väärin. Menee takaisin kassakaappi() kohtaan
            else:
                print("Koodi on väärin. Kassakaappi pysyy lukittuna.")
                return 
            
        #Pelaaja ei avaa kassakaappia.
        elif kassakaappi_kysymys == "2":
            print("Et avaa kassakaappia")

            #Palaa takaisin. Menee kassakaappihuone() kohtaan
            return
        
        #Pelaaja valitsee vaihtoehdon, joka ei ole mahdollinen
        else:
            print("Valitse jokin vaihtoehdoista (1 tai 2)")
    
#Oikea ovi
def oikea_ovi():
    while True:
        print("Ovi vaikuttaa olevan tiukasti kiinni. Voit varmaan kuitenkin avata sen kovalla iskulla.")
        print("1. Kyllä")
        print("2. Ei")
        oikea_ovi_kysymys = kysy("Yritätkö avata oven? ")
        print()

        if oikea_ovi_kysymys == "1":
            tallenna_valinta("Avasi oikealla sijaitsevan oven")
            print("Paiskaat koko kehon voimalla ovea.")
            print("Ovi aukeaa, aiheuttaen ulkoilman pääsevän sisälle. Ilma on raikkaampaa ulkona, mutta on myös kylmempi.")
            ulkona()
            return

        elif oikea_ovi_kysymys == "2":
            print("Et avaa ovea")
            return

        else:
            print("Valitse jokin vaihtoehdoista (1 tai 2)")

def ulkona():
    print("Katsoessa ympärille huomaat melkein pelkkää metsää, kuitenkin talon edustalla on hylätty auto.")
    while True:
        print("1. Mene auton luokse")
        print("2. Mene takaisin sisälle")
        ulkona_kysymys = kysy("Mitä haluat tehdä? ")
        print()

        #Pelaaja menee auton luokse. Menee auto() kohtaan    
        if ulkona_kysymys == "1":
            tallenna_valinta("Meni auton luokse")
            auto()
        elif ulkona_kysymys == "2":
            #Pelaaja menee takaisin sisälle. Menee kaytava() kohtaan
            print("Menet takaisin sisälle")
            return
        else:
            print("Valitse jokin vaihtoehdoista (1 tai 2)")

def auto():
    print("Saavut auton luokse. Se vaikuttaa hylätyltä ja vanhalta. Ikkunat ovat rikki ja metalli on ruosteessa.")
    print("Tarkemmin tarkasteltuna käy ilmi, että renkaat ovat ehjät. Konepellin alla olevat osat ovat ehjiä.")
    print("Voit tästä päätellä auton olevan toimintakykyinen. Et kuitenkaan näe autonavaimia virtalukossa.")
    print("Ehkä ne löytyvät talosta?")
    while True:
        print("1. Mene takaisin taloon")
        print("2. Katso voitko avata auton oven")

        auto_kysymys = kysy("Mitä haluat tehdä? ")
        print()

        #Palaa takisin käytävälle. Menee kaytava() kohtaan
        if auto_kysymys == "1":
            print("Menet takaisin taloon")
            return

        #Onnistui avaamaan auton/voitti pelin
        elif auto_kysymys == "2":
            if taskut.count("Autonavaimet") > 0:
                tallenna_valinta("Avasi oven ja sai auton käyntiin, voitti pelin")
                print("Autonavaimet, jotka löysit talosta loksahtavat auton lukkoon, saat sen auki ja pääset sisälle. Onneksesi auto toimii ja voit lähteä ajamaan pois.")
                print("Nimetön sankari jatkaa matkaansa autolla, jättäen taakseen hylätyn talon.")
                time.sleep(3)
                print()
                print("Tarina päättyy tähän. Onneksi olkoon! Olet voittanut pelin!")
                quit()

            else:
                #Yritti avata auton, mutta ei omista autonavaimia
                tallenna_valinta("Yritti avata auton oven")
                print("Kokeilet auton kahvaa ulkopuolelta, mutta ovi ei aukea.")
                print("Huomaat kuitenkin ikkunan olevan tarpeeksi rikki työntääksesi kätesi sen läpi.")
                print("Ehkä voisit yrittää avata auton sisältä päin työntämällä kätesi rikkinäisen ikkunan läpi?")

                while True:
                    print("1. Kyllä")
                    print("2. Ei")
                    tyonna = kysy("Työnnätkö? ")
                    print()

                    #Pelaaja työntää käden läpi:
                    if tyonna == "1":
                        tallenna_valinta("Työnsi kätensä ikkunan läpi")
                        print("Kurotat kätesi varovasti ikkunan läpi.")
                        print("Onneksesi onnistut siinä ilman vahinkoja ja saat oven auki sisältä päin.")
                        print("Huomaat auton penkillä olevan rikkinäisen kartan ja päätät ottaa sen mukaan")
                        print("Saat seuraavan esineen: Rikkinäinen kartta")
                        #Kartta lisätään
                        taskut.append("Rikkinäinen kartta")
                        break

                    #Pelaaja ei työnnä kättä läpi. Menee takaisin kaytava() kohtaan
                    elif tyonna == "2":
                        print("Päätät olla avaamatta autoa")
                        return
                    else:
                        print("Valitse jokin vaihtoehdoista (1 tai 2)")
        else:
            print("Valitse jokin vaihtoehdoista (1 tai 2)")
intro()
#Pelaajan tavarat
taskut = ["Kuva", "Kynä"]

#Tavaroiden tarkastaminen
def katso_taskut():
    print("Kannat seuraavia tavaroita:")
    for tavara in taskut:
        print("-", tavara)

#Komennot
def kysy(kysymys):
    while True:
        vastaus = input(kysymys).strip().lower()

        if vastaus == "lopeta":
            print("Peli lopetettu. Kiitos pelaamisesta!")
            quit()

        elif vastaus == "taskut":
            katso_taskut()
            continue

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

    if tavara == "kuva":
        if "Kuva" in taskut:
            print("Kuva on rutattu. Suoristamisen jälkeen huomaat kuvan olevan sinusta.")
            print("Kääntäessäsi kuvan huomaat sen takana lukevan: 9524")
        else:
            print("Sinulla ei ole kuvaa.")

    elif tavara == "kynä":
    
        if "Kynä" in taskut:
            print("Kynä on lyijykynä, se vaikuttaa olevan ehjä.")
    
        else:
            print("Sinulla ei ole kynää")
    else:
        print("Et voi käyttää kyseistä esinettä")
    

#Aloitus
def aloitus():
    while True:
        print("Heräät kylmyyteen, avatessasi silmäsi huomaat makaavasi lattialla. Kuunvalon ansiosta näet ympärillesi.")
        print("Ilma on tunkkaista. Missä tahansa oletkin, paikka vaikuttaa hylätyltä. Kuulet kuitenkin jonkin koputtavan ikkunaan")

        while True:
            print("1. Katso ympärillesi")
            print("2. Mene ääntä kohti")
            print("3. Katso kannatko mitään")
            print("4. Lopeta peli")

            aloitus_valinta = kysy("Mitä teet? ")

            if aloitus_valinta == "1":
                katso_ymparille()
            elif aloitus_valinta == "2":
                aani()
            elif aloitus_valinta == "3":
                katso_taskut()
            elif aloitus_valinta == "4":
                print("Peli lopetettu. Kiitos pelaamisesta!")
                quit()
            else:
                print("Valitse jokin vaihtoehdoista (1, 2, 3 tai 4)")

# reitti 1 (main)
def katso_ymparille(): 
    print("Katsot ympärillesi. Huomaat oikealla olevan vaatekaapin ja vasemalla oven.")
    while True:
        print("1. Tutki vaatekaappia")
        print("2. Mene ovelle")
        print("3. Mene takaisin")
        yleiskatsaus_valinta = kysy("Minne haluat mennä? ")

        if yleiskatsaus_valinta == "1":
            kaappi()
        elif yleiskatsaus_valinta == "2":
            kaytava()
        elif yleiskatsaus_valinta == "3":
            return aloitus()
        else:
            print("Valitse jokin vaihtoehdoista (1, 2 tai 3)")

#Reitti 2 (side quest)
def aani():
    print("Menet ääntä kohti, se vaikuttaa tulevan ikkunasta. Oksa koputtaa rikkinäistä ikkunaa tuulen takia.")
    while True:
        print("1. Tutki ikkunaa")
        print("2. Mene takaisin")

        aani_valinta = kysy("Mitä haluat tehdä? ")
        if aani_valinta == "1":
            ikkuna()
        elif aani_valinta == "2":
            return aloitus()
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

        if ikkuna_valinta == "1":
            print("Ulkona on pimeää ja puita on kaikkialla. Olet metsässä.")

        elif ikkuna_valinta == "2":
            print("Sait seuraavan esineen: Lasinsirut")
            taskut.append("Lasinsirut")
            return
        elif ikkuna_valinta == "3":
            return 
        else:
            print("Valitse jokin vaihtoehdoista (1, 2 tai 3)")

#Vaatekaappi
def kaappi():
    print("Avaat kaapin. Siellä ei ole muita kun rikkinäisiä vaatteita, ne ovat hyödyttömiä.")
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

        if kaytava_kysymys == "1":
            oikea_ovi()
        elif kaytava_kysymys == "2":
            kassakaappi_huone()
        elif kaytava_kysymys == "3":
            return katso_ymparille()
        else:
            print("Valinta ei ole mahdollinen")

#Kassakaappi huone
def kassakaappi_huone():
    print("Päätät mennä vasemmalla olevaan huoneeseen. Huomaat miten siellä ei ole mitään muuta kuin pölyä, hämähäkinverkkoja, ja kassakaappi.")
    while True:
        print("1. Katso kassakaappi")
        print("2. Mene takaisin")
        kassakaappi_huone_kysymys = kysy("Mitä haluat tehdä? ")

        if kassakaappi_huone_kysymys == "1":
            print("Saavut kassakaapin luokse. Se on vanhahko ja vaikuttaa olevan lukossa.")
            print("Tarkemmalla katsonnalla huomaat sen tarvitsevan nelinumeroisen koodin.")
            kassakaappi()

        elif kassakaappi_huone_kysymys == "2":
            print("Päätät mennä takaisin")
            #Pelaaja menee takaisin käytävälle
            return kaytava()


#Kassakaappi
def kassakaappi():
    while True:
        print("Haluatko yrittää avata kassakaapin?")
        print("1. Kyllä")
        print("2. Ei")

        kassakaappi_kysymys = kysy("Valitse: ")
        if kassakaappi_kysymys == "1":
            koodi = int(input("Syötä koodi: "))

            if koodi == 9524:
                print("Koodi on oikein! Kassakaappi narisee auki ja sisältä löytyy haaleita papereita sekä pölysiä osakekirjoja.")
                print("Kaapista löytyy myös pölyset autonavaimet, päätät ottaa ne talteen.")
                print("Saat seuraavan esineen: Autonavaimet")
                taskut.append("Autonavaimet")
                return kassakaappi_huone()
            else:
                print("Koodi on väärin. Kassakaappi pysyy lukittuna.")
                return kassakaappi()
            
            #Tarvitsee 4 numeroisen koodin joka on 9524, pelaaja löytää sen kuva esineen takana

        elif kassakaappi_kysymys == "2":
            print("Menet takaisin")
            #Palaa takaisin huoneeseen
            return kassakaappi_huone()
    
#Oikea ovi
def oikea_ovi():
    while True:
        print("Ovi vaikuttaa olevan tiukasti kiinni. Voit varmaan kuitenkin avata sen kovalla iskulla.")
        print("1.Kyllä")
        print("2. Ei")
        oikea_ovi_kysymys = kysy("Yritätkö avata oven? ")

        if oikea_ovi_kysymys == "1":
            print("Paiskaat koko kehon voimalla ovea.")
            print("Ovi aukeaa, aiheuttaen ulko ilman tulevan sisään. Ilma on raikkaampaa ulkona, mutta on myös kylmempi.")
            print("Katsoessa ympärille huomaat melkein pelkkää metsää, kuitenkin talon edustalla on hylätty auto.")

            print("1. Mene auton luokse")
            print("2. Mene takaisin sisälle")
            ulkona_kysymys = kysy("Mitä haluat tehdä? ")

            #Menee auton luokse
            if ulkona_kysymys == "1":
                auto()
                #Menee takaisin käytävä vaihtoehtoon
            elif ulkona_kysymys == "2":
                return kaytava()
        
        elif oikea_ovi_kysymys == "2":
            return kaytava()

def auto():
    print("Saavut auton luokse. Se vaikuttaa hylätyltä ja vanhalta. Ikkunat ovat rikki ja metalli on ruosteessa.")
    print("Lähemmällä tutkinnalla huomaat renkaiden olevan ehjät. Konepellin alla olevat osat ovat ehjiä.")
    print("Voit tästä päätellä auton olevan toimintakykyinen. Et kuitenkaan näe autonavaimia virtalukossa.")
    print("Ehkä ne löytyvät talosta?")
    while True:
        print("1. Mene takaisin taloon")
        print("2. Katso voitko avata auton oven")

        auto_kysymys = kysy("Mitä haluat tehdä? ")

        if auto_kysymys == "1":
            return kaytava()


        elif auto_kysymys == "2":
            if taskut.count("Autonavaimet") > 0:
                print("Autonavaimet jotkä löysit talosta loksahtavat auton lukot auki ja pääset sisälle. Onneksesi auto toimii ja voit lähteä ajamaan pois.")
                print("Nimetön sankari jatkaa matkaansa autolla, jättäen taakseen hylätyn talon.")
                print()
                print("Tarina päätty tähän. Onneksi olkoon! Olet voittanut pelin!")
                quit()

            else:
                print("Kokeilet auton ulkoa päin ovenkahvaa, mutta ovi ei aukea.")
                print("Huomaat kuitenkin ikkunan olevan tarpeeksi rikki työntääksesi kätesi sen läpi.")
                print("Ehkä voisit yrittää avata auton sisältä päin työntämällä kätesi rikkinäisen ikkunan läpi?")

                print("1. Kyllä")
                print("2. Ei")
                tyonna = kysy("Työnnätkö? ")
                if tyonna == "1":
                    print("Kurotat kätesi varovasti ikkunan läpi.")
                    print("Onneksesi onnistut siinä ilman vahinkoja ja saat oven auki sisältä päin.")
                    print("Huomaat auton penkillä olevan rikkinäisen kartan ja päätät ottaa sen mukaan")
                    print("Saat seuraavan esineen: Rikkinäinen kartta")
                    #Kartta lisätään
                    taskut.append("Rikkinäinen kartta")
                elif tyonna == "2":
                    print("Päätät olla avaamatta autoa")
                    return kaytava()
aloitus()
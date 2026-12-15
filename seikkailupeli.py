#Aloitus valintojen vaihtoehdot:
aloitus_valinnat = [
    "Katso ympärillesi",
    "Mene ääntä kohti",
    "Katso kannatko mitään"
]


#Pelaajan tavarat
#Mitää tavaroista ei poisteta, autonavaimet lisätään kun pelaaja saa kassakaappista ne
#Kassakaapin saa auki koodilla 9524
taskut = ["Kuva", "Kynä"]
#Paikat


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

        elif vastaus == "käytä":
            kayta_tavaraa()
        else:
            return vastaus
        
#Tavaroiden käyttäminen
def kayta_tavaraa():
    print("Mitä haluat käyttää?")

    tavara = kysy("Esine: ")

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
    print("Heräät kylmyyteen, avatessasi silmäsi huomaat makaavasi lattialla. Kuunvalon ansiosta näet ympärillesi.")
    print("Ilma on tunkkaista. Missä tahansa oletkin, paikka vaikuttaa hylätyltä. Kuulet kuitenkin jonkin koputtavan ikkunaan")

    while True:
        print("Mitä teet?")

        #Tämä kohta v pitää lisätä jokaiseen valintaan käytteän kyseisen kohdan lista valintaa. Esim. ikkuna_valinnat = [
        for i in range(len(aloitus_valinnat)):
            print(f"{i + 1}. {aloitus_valinnat[i]}")

        aloitus_valinta = kysy("Valitse: ")

        print("1. Katso ympärillesi")
        print("2. Mene ääntä kohti")
        print("3. Katso kannatko mitään")
        print("Lopeta")


        #Katso ympärille poisto
        if aloitus_valinta == "1" and "Katso ympärillesi" in aloitus_valinnat:
            aloitus_valinnat.remove("Katso ympärillesi")

            #Aloituksen ensimmäinen valinta (katso ympärille):
            if aloitus_valinta == "1":
                print("Katsot ympärillesi. Huomaat oikealla olevan ikkunan, vasemmalla vaatekaapin ja edessäsi oven.")

                print("1. Tutki ikkuna")
                print("2. Tutki vaatekaappi")
                print("3. Mene ovelle")
                yleiskatsaus_valinta = kysy("Minne haluat mennä? ")

                if yleiskatsaus_valinta == "1":
                    ikkuna()
                elif yleiskatsaus_valinta == "2":
                    kaappi()
                elif yleiskatsaus_valinta == "3":
                    kaytava()

            #Aloitus valinnan toinen valinta (katso ääni) poisto:
        elif aloitus_valinta == "2" and "Mene ääntä kohti" in aloitus_valinnat:
            aloitus_valinnat.remove("Mene ääntä kohti")
            aani()
        elif aloitus_valinta == "3":
            katso_taskut()


        else:
            print("Valinta ei ole mahdollinen")
def aani():
    print("Menet ääntä kohti, se vaikuttaa tulevan ikkunasta. Oksa koputtaa rikkinäistä ikkunaa tuulen takia.")
    return

#Ikkuna
#Ikkuna vaihtoehdot
#Pelaajan valittua Katso ulos tai Ota lasinsirut, niin ne poistuvat valinnoista
ikkuna_valinnat = [
    "Katso ulos",
    "Ota lasinsirut",
    "Mene takaisin"
]
def ikkuna():
    print("Menet ikkunalle. Huomaat sen olevan rikki, lasinsiruja on lattialla ja ikkunalaudalla.")
    print("Koputus tulee puun oksasta, mikä osuu ikkunaan tuulen takia.")

    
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
        #Pelaaja menee takaisin aloitukseen
        return
    
    else:
        print("Valinta ei ole mahdollinen")

#Vaatekaappi
def kaappi():
    print("Avaat kaapin. Siellä ei ole muita kun rikkinäisiä vaatteita, ne ovat hyödyttömiä.")
    return

#Käytävä
#Käytävä valinnat
kaytava_valinnat = [
    "Oikealle",
    "Vasemmalle",
    "Takaisin"
]
def kaytava():
    #Ei poista mitään vaihtoehtoja
    print("Ovi ei ole lukossa, se vaikuttaa olevan laho. Avatessasi oven huomaat olevasi käytävässä.")
    print("Oikealla on ovi, mikä on kiinni. Vasemmalla on huone, minkä ovi on jo auki.")

    print("1. Oikealle")
    print("2. Vasemmalle")
    print("3. Takaisin")
    kaytava_kysymys = kysy("Minne haluat mennä? ")

    if kaytava_kysymys == "1":
        oikea_ovi()
    elif kaytava_kysymys == "2":
        kassakaappi_huone()
    elif kaytava_kysymys == "3":
        return
    else:
        print("Valinta ei ole mahdollinen")

#Kassakaappi huone
#Kassakaappi huone kysymykset:
kassakaappi_huone_valinnat = [
    "Katso kassakaappi",
    "Mene takaisin"
]
def kassakaappi_huone():
    print("Päätät mennä vasemmalla olevaan huoneeseen. Huomaat miten siellä ei ole mitään muuta kuin pölyä, hämähäkinverkkoja, ja kassakaappi.")

    print("1. Katso kassakaappi")
    print("2. Mene takaisin")
    kassakaappi_huone_kysymys = kysy("Mitä haluat tehdä? ")

    if kassakaappi_huone_kysymys == "1":
        print("Saavut kassakaapin luokse. Se on vanhahko ja vaikuttaa olevan lukossa.")
        print("Tarkemmalla katsonnalla huomaat sen tarvitsevan nelinumeroisen koodin.")
        print("Haluatko avata kassakaapin?")
        kassakaappi()

    elif kassakaappi_huone_kysymys == 2:
        print("Päätät mennä takaisin")
        #Pelaaja menee takaisin käytävälle
        return

kassakaappi_valinnat = [
    "Kyllä",
    "Ei"

]
def kassakaappi():
    print("1. Kyllä")
    print("2. Ei")

    kassakaappi_kysymys = kysy("Valitse: ")
    if kassakaappi_kysymys == "1":
        int(input("Syötä koodi: "))
        #Tarvitsee 4 numeroisen koodin joka on 9524, pelaaja löytää sen kuva esineen takana


    elif kassakaappi_kysymys == "2":
        print("Menet takaisin")
        #Palaa takaisin huoneeseen, ilman kassakaappi vaihtoehdon poistamista
        return


#Oikea ovi valinnat:
oikea_ovi_valinnat = [
    "Kyllä",
    "Ei"
]
def oikea_ovi():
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

        #Menee auto kohtaan:
        if ulkona_kysymys == "1":
            auto()

            #Menee takaisin käytävä vaihtoehtoon:
        elif ulkona_kysymys == "2":
            return
    
    elif oikea_ovi_kysymys == "2":
        #Ei poista oikea_ovi_kysymystä (pelaaja voi mennä ovelle myöhemmin)
        return

auto_valinnat = [
    "Mene takaisin taloon",
    "Katso voitko avata auton oven"
]
def auto():
    print("Saavut auton luokse. Se vaikuttaa hylätyltä ja vanhalta. Ikkunat ovat rikki ja metalli on ruosteessa.")
    print("Lähemmällä tutkinnalla huomaat renkaiden olevan ehjät. Konepellin alla olevat osat ovat ehjiä.")
    print("Voit tästä päätellä auton olevan toimintakykyinen. Et kuitenkaan näe autonavaimia virtalukossa.")
    print("Ehkä ne löytyvät talosta?")

    print("1. Mene takaisin taloon")
    print("2. Katso voitko avata auton oven")

    auto_kysymys = kysy("Mitä haluat tehdä? ")

    if auto_kysymys == "1":
        #Ei poista auto_kysymystä
        return
    
    elif auto_kysymys == "2":
        print("Kokeilet auton ulkoa päin ovenkahvaa, mutta ovi ei aukea.")
        print("Huomaat kuitenkin ikkunan olevan tarpeeksi rikki työntääksesi kätesi sen läpi.")
        print("Ehkä voisit yrittää avata auton sisältä päin työntämällä kätesi rikkinäisen ikkunan läpi?")

        tyonna = kysy("Työnnätkö? ")
        print("1. Kyllä")
        print("2. Ei")
        if tyonna == "1":
            print("Kurotat kätesi varovasti ikkunan läpi.")
            print("Onneksesi onnistut siinä ilman vahinkoja ja saat oven auki sisältä päin.")
            print("Huomaat auton penkillä olevan rikkinäisen kartan ja päätät ottaa sen mukaan")
            #Kartta lisätään
            taskut.append("Rikkinäinen kartta")
        elif tyonna == "2":
            print("Päätät olla avaamatta autoa")
            return kaytava
aloitus()
kysy()

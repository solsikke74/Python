import random

from browser import document #Lar Python finne og endre ting på nettsiden. 
from browser import window #Lar Python vise meldinger og innholdsbokser. 

hemmelig = random.randint(1, 100) #Hemmelige tallet som skal gjettes.

def Opptelling(event):  # Kjører når knappen trykkes

    tall = 1
    tekst = ""  #Fungerer som en tom streng som vi kan legge til tallene i før den blir skrevet ut på nettsiden.

    while tall <= 10:
        tekst = tekst + str(tall) + " "
        tall = tall + 1

    document["resultatopp"].text = tekst #Her skrives teksten ut på diven "resultatopp" på nettsiden.

document["Opptellingbtn"].bind(
    "click",
    Opptelling
)

def Nedtelling(event):  # Kjører når knappen trykkes

    tall = 10
    tekst = ""  #Fungerer som en tom streng som vi kan legge til tallene i før den blir skrevet ut på nettsiden.

    while tall >= 1:
        tekst = tekst + str(tall) + " "
        tall = tall - 1

    document["resultatned"].text = tekst #Her skrives teksten ut på diven "resultatned" på nettsiden.

document["Nedtellingbtn"].bind(  #Kobles til en knapp på nettsiden som har id "Nedtellingbtn"
    "click",
    Nedtelling
)

def sjekkpassord(event):

    passord = document["passord"].value  #Finn det brukeren har skrevet inn i feltet med id passord, og lagre det i variabelen passord.

    while passord != "python":
        document["resultatpassord"].text = (
            "Feil passord! Skriv python."
        )
        return

    document["resultatpassord"].text = (
        "Velkommen!"
    )

document["start"].bind(
    "click",
    sjekkpassord
)

def Tilfeldig(event):  # Kjører når knappen trykkes
    tall = random.randint(1, 10)
    tekst = str(tall)

    document["resultatilfeldig"].text = tekst #Her skrives teksten ut på diven "resultatilfeldig" på nettsiden.

document["Tilfeldigbtn"].bind(  #Kobles til en knapp på nettsiden som har id "Tilfeldigbtn"
    "click",
     Tilfeldig
)

def Terning(event):  # Kjører når knappen trykkes
    tall = random.randint(1, 6)
    tekst = str(tall)

    document["resultatterning"].text = tekst #Her skrives teksten ut på diven "resultatterning" på nettsiden.

document["Terningbtn"].bind(  #Kobles til en knapp på nettsiden som har id "Terningbtn"
    "click",
     Terning
)




def start_spill(event): #Funksjonen kjører når spilleren trykker på knappen. 


    gjett = int(                       #vi bruker int() for å gjøre om det spilleren skriver inn til et tall.
        window.prompt(
            "Gjett et tall mellom 1 og 100"
        )
    )

    if gjett < hemmelig:
        document["resultat"].text = (
            "For lavt!"
        )

    elif gjett > hemmelig:
        document["resultat"].text = (
            "For høyt!"
        )
    else:
        document["resultat"].text = (
            "Riktig!"
        )

document["randombtn"].bind(
    "click",
    start_spill
)


def Tilfeldigdyr(event):

    dyr = [
        "hund",
        "katt",
        "hest"
    ]

    tekst = random.choice(dyr)

    document["resultatilfeldigdyr"].text = tekst


document["tilfeldigdyr"].bind(
    "click",
    Tilfeldigdyr
)
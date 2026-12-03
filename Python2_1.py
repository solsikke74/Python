from browser import document #Lar Python finne og endre ting på nettsiden. 
from browser import window #Lar Python vise meldinger og innholdsbokser. 


def Opptelling(event):  # Kjører når knappen trykkes

    tall = 1

    tekst = ""

    while tall <= 10:

        tekst = tekst + str(tall) + " "

        tall = tall + 1

    document["resultatopp"].text = tekst

document["Opptellingbtn"].bind(
    "click",
    Opptelling
)

def Nedtelling(event):  # Kjører når knappen trykkes

    tall = 10

    tekst = ""

    while tall >= 1:
        tekst = tekst + str(tall) + " "

        tall = tall - 1

    document["resultatned"].text = tekst

document["Nedtellingbtn"].bind(
    "click",
    Nedtelling
)

from browser import document

def start_spill(event):

    passord = document["passord"].value

    while passord != "python":
        document["resultat"].text = (
            "Feil passord! Skriv python."
        )
        return

    document["resultat"].text = (
        "Velkommen!"
    )

document["start"].bind(
    "click",
    start_spill
)
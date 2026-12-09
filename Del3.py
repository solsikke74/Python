from browser import document
from browser import window

def AlleDyr(event):

    alledyr = [
        "hund",
        "katt",
        "hest"
    ]

    tekst = ""

    for dyr in alledyr:
        tekst = tekst + dyr + " "

    document["alledyr"].text = tekst


document["Alledyrbtn"].bind(
    "click",
    AlleDyr
)

def DyrNull(event):

    dyrnull = [
        "hund",
        "katt",
        "hest"
    ]

    print(dyrnull[0])

    document["dyrnull"].text = dyrnull[0]


document["DyrNullbtn"].bind(
    "click",
    DyrNull
)


from browser import document  # Gir tilgang til HTML-elementene på nettsiden

# Funksjon med parameteren navn
def hilsen(navn):
    return "Hei " + navn  # Lager og returnerer en hilsen


# Kjøres når brukeren klikker på knappen
def hei(event):

    # Henter teksten som brukeren har skrevet i input-feltet
    navn = document["navninput"].value

    # Skriver hilsenen ut på nettsiden
    document["navn"].text = hilsen(navn)


# Kobler knappen til funksjonen hei()
document["navnbtn"].bind(
    "click",
    hei
)
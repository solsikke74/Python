from browser import document #Lar Python finne og endre ting på nettsiden. 
from browser import window #Lar Python vise meldinger og innholdsbokser. 
import random

hemmelig = random.randint(1, 100) #Hemmelige tallet som skal gjettes.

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

document["start"].bind(
    "click",
    start_spill
)
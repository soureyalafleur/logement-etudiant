 logements = [
    {"nom": "Studio Bastos", "quartier": "Bastos", "prix": 45000},
    {"nom": "Chambre Ngoa", "quartier": "Ngoa-Ekelle", "prix": 20000},
    {"nom": "Studio Melen", "quartier": "Melen", "prix": 30000},
]

budget = int(input("Votre budget maximum en FCFA : "))

print("Logements disponibles :")
for l in logements:
    if l["prix"] <= budget:
        print("-", l["nom"], "|", l["quartier"], "|", l["prix"], "FCFA")




etudiant = {
    "Nom": "JOY",
    "Age": 21,
    "Notes": [7,5,3,9]

} 

def calculer_moyenne(etu):
    somme = 0 
    for note in etu["Notes"]:
        somme += note #Meme chose que somme = somme + note
    return round(somme / len(etu["Notes"]),1)

moyenne = calculer_moyenne(etudiant)
print(f"Moyenne de {etudiant['Nom']} vaut {moyenne}")
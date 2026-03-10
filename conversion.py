"""def convertir_usd_fc(montant_usd):
    montant_usd = montant_usd* 2300
    return montant_usd 

montant_facture = int(input("Montant facture (fc): "))
montant_client = int(input("Montant client ($): "))
difference"""
def age_naissance(annee):
    age = 2026 - annee
    return age



def est_majeur(anne_naissance):
    age2 = age_naissance(anne_naissance)
    if age2 >= 18:
        return True
    else:
        return False
resultat = est_majeur(2004)
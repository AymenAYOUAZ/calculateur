def calculer_tva(prix_ht, taux_tva):
    return prix_ht * 120

prix_ttc = calculer_tva(100)
print(f"total TTC: {prix_ttc}")

def calculer_remise(prix: float, remise_pct: float) -> float:
    calculer_remise(100, 20) -> 80.0
    return prix * (1 - remise_pct / 100)


def beg_foerderpruefung(positionstext: str, gewerk: str, gebaeudeart: str = "Wohngebäude") -> dict:
    """
    Prüft eine Rechnungsposition auf Förderfähigkeit nach BEG WG.

    Parameter:
    - positionstext: Beschreibung der Rechnungsposition
    - gewerk: z. B. 'HLS', 'Elektro', 'Fenster'
    - gebaeudeart: z. B. 'Wohngebäude mit 8 WE'

    Rückgabe:
    - Dict mit Bewertung (Ja/Nein/Teilweise), Begründung, technischem Bezug
    """
    text = positionstext.lower()
    foerderbar = False
    teilfoerderbar = False
    begruendung = ""
    bezug = ""

    # Regelbasierte Analyse
    if "dämmung" in text or "wärme" in text:
        foerderbar = True
        bezug = "Gebäudehülle / Dämmmaßnahme"
    elif "heizkörper" in text or "rohrleitung" in text or "thermostat" in text:
        foerderbar = True
        bezug = "Heiztechnik / Wärmeverteilung"
    elif "pumpe" in text or "speicher" in text:
        foerderbar = True
        bezug = "Wärmeerzeugung / Effizienztechnik"
    elif "wc" in text or "waschtisch" in text or "armatur" in text:
        foerderbar = False
        bezug = "Sanitärkomfort"
        begruendung = "Sanitärobjekte gelten als nicht förderfähig (Komfortausstattung)"
    elif "baubeheizung" in text or "verpackung" in text:
        foerderbar = False
        bezug = "Baustellenbetrieb / Logistik"
        begruendung = "Temporäre oder logistische Leistungen sind nicht förderfähig"
    elif "nachtrag" in text or "sockelleiste" in text:
        teilfoerderbar = True
        bezug = "gemischte Leistungen – Einzelprüfung"
        begruendung = "Einzelfallabhängig – Heizungsbezug erforderlich"

    # Ergebnislogik
    if foerderbar:
        bewertung = "✅"
        begruendung = begruendung or "Energetisch relevante Maßnahme gemäß BEG-Richtlinie"
    elif teilfoerderbar:
        bewertung = "✅*"
    else:
        bewertung = "✗"
        begruendung = begruendung or "Kein Bezug zu Energieeffizienz oder investiver Maßnahme"

    return {
        "Position": positionstext,
        "Gewerk": gewerk,
        "Gebäudeart": gebaeudeart,
        "Bewertung": bewertung,
        "Technischer Bezug": bezug,
        "Begründung": begruendung
    }

# Beispiel
if __name__ == "__main__":
    beispiel = "Demontage Altleitungen, Einbau neuer Heizkörper mit Thermostatventilen"
    result = beg_foerderpruefung(beispiel, gewerk="HLS")
    for k, v in result.items():
        print(f"{k}: {v}")

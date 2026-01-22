import re

def trajet(texte):
    # Motif 1: depuis ... à ... ou depuis ... a ...
    match = re.search(r"depuis\s+([\w\s\-]+?)\s+[àa]\s+([\w\s\-]+)", texte, re.IGNORECASE)
    
    # Motif 2: de ... à ... ou de ... a ...
    if not match:
        match = re.search(r"de\s+([\w\s\-]+?)\s+[àa]\s+([\w\s\-]+)", texte, re.IGNORECASE)
    
    # Motif 3: à ... depuis ... ou a ... depuis ...
    if not match:
        match = re.search(r"[àa]\s+([\w\s\-]+?)\s+depuis\s+([\w\s\-]+)", texte, re.IGNORECASE)
        if match:
            start = match.group(2).strip()
            stop = match.group(1).strip()
            return f"start: {start} \nstop: {stop}."
    
    # Motif 4: ... à ... ou ... a ...
    if not match:
        match = re.search(r"([\w\s\-]+?)\s+[àa]\s+([\w\s\-]+)", texte, re.IGNORECASE)

    # Si un motif est trouvé, on retourne les informations de trajet
    if match:
        start = match.group(1).strip()
        stop = match.group(2).strip()
        retour = f"start: {start} \nstop: {stop}."
    else:
        retour = "N'a pas de destination."

    return retour

# Phrases de test même avec des fautes, des majuscules ou sans majuscule et avec une différente syntaxe
textes = [
    "Paris à Marseille", 
    "Je veux aller de Montpellier à Marseille",
    "Le voyage est de Lyon à Nice",
    "Espagne à Cannes",
    "Je voudrais aller à Barcelone depuis Bretagne",
    "Je voudrais aller à Orlean depuis Montargis", 
    "Je voudrais aller a Nyc depuis Paris", 
    "Je voudrais aller a nyc depuis paris", 
    "Je voudrai allé a New York depuis Paris", 
    "G voudré partir de marseil a chicago dc"
]

# Test des phrases
for t in textes:
    print(trajet(t))

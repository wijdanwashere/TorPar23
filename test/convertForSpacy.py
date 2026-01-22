import re
import json

depart_patterns = [
    re.compile(r'\bde\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE),
    re.compile(r'\bpartir\s+de\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE),
    re.compile(r'\bje\s+pars\s+de\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE),
    re.compile(r'\bDépart\s+de\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE),
    re.compile(r'\bje\s+viens\s+de\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE),
    re.compile(r'\bDépart\s+de\b\s+([\w\s\-\'é]+?)(?:\s+[à,|pour])', re.IGNORECASE),
    re.compile(r'\bje\s+veux\s+aller\s+de\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE),
    re.compile(r'\bje\s+souhaite\s+voyager\s+de\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE),
    re.compile(r'\bmon\s+trajet\s+est\s+de\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE),
    re.compile(r'\bje\s+cherche\s+un\s+itinéraire\s+de\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE),
    re.compile(r'\bje\s+dois\s+me\s+rendre\s+de\b\s+([\w\s\-\'é]+?)(?:\s+(?:à|,|pour))', re.IGNORECASE)
]

arrive_patterns = [
    re.compile(r'\bà\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\barriver\s+à\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\bje\s+vais\s+à\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\bdestination\s+à\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\barrivée\s+à\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\bje\s+me\s+rends\s+à\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\bje\s+veux\s+aller\s+à\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\bje\s+souhaite\s+voyager\s+à\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\bmon\s+itinéraire\s+est\s+vers\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\bje\s+cherche\s+un\s+itinéraire\s+vers\b\s+([\w\s\-\'é]+)', re.IGNORECASE),
    re.compile(r'\bje\s+dois\s+me\s+rendre\s+à\b\s+([\w\s\-\'é]+)', re.IGNORECASE)
]


def extract_locations(phrase):
    departure = None
    arrival = None

    # Try to find departure
    for pattern in depart_patterns:
        match = pattern.search(phrase)
        if match:
            departure = match.group(1).strip()
            break

    # Try to find arrival
    for pattern in arrive_patterns:
        match = pattern.search(phrase)
        if match:
            arrival = match.group(1).strip()
            break

    return departure, arrival


def format_for_spacy(phrases):
    spacy_data = []
    missing_departure = 0
    missing_arrival = 0

    for phrase in phrases:
        dep, arr = extract_locations(phrase)

        # Create entities list
        entities = []

        if dep:
            start = phrase.find(dep)
            end = start + len(dep)
            entities.append((start, end, "DEPARTURE"))
        else:
            missing_departure += 1

        if arr:
            start = phrase.find(arr)
            end = start + len(arr)
            entities.append((start, end, "ARRIVAL"))
        else:
            missing_arrival += 1

        # Append formatted data if both entities are found
        if len(entities) == 2:
            spacy_data.append((phrase, {"entities": entities}))

    return spacy_data, missing_departure, missing_arrival


def process_file(input_filename, output_filename):
    with open(input_filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    phrases = [line.strip() for line in lines if line.strip()]  # Skip empty lines
    spacy_data, missing_departure, missing_arrival = format_for_spacy(phrases)

    with open(output_filename, 'w', encoding='utf-8') as json_file:
        json.dump(spacy_data, json_file, ensure_ascii=False, indent=4)

    print(f"Number of entries missing departure: {missing_departure}")
    print(f"Number of entries missing arrival: {missing_arrival}")
    print(f"Number of correctly processed entries: {len(spacy_data)}")


input_file_path = '../data/combinations.txt'
output_file_path = '../output.json'

process_file(input_file_path, output_file_path)

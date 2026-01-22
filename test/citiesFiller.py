import random
import json

def read_phrases(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return [line.strip() for line in file.readlines()]


def read_locations(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return [line.strip() for line in file.readlines()]
    
def convert_to_spacy_format(sentence, depart_start, depart_end, arrivee_start, arrivee_end):
    return [
        (
            sentence,
            {
                "entities": [
                    (depart_start, depart_end, "DEPART"),
                    (arrivee_start, arrivee_end, "ARRIVEE")
                ]
            }
        )
    ]
    
def format_sentence(phrase):
    return phrase[1:-1]

def generate_combinations(phrases, locations, num_combinations=40000):
    combinations = []
    for _ in range(num_combinations):
        depart, arrivee = random.sample(locations, 2)
        phrase = random.choice(phrases)
        phrase = format_sentence(phrase)
        depart_start = phrase.find('<départ>')
        depart_end = depart_start + len(depart)
        arrivee_start = phrase.find('<arrivée>')
        arrivee_end = arrivee_start + len(arrivee)
        phrase = phrase.replace("<départ>", depart).replace("<arrivée>", arrivee)
        data = convert_to_spacy_format(phrase, depart_start, depart_end, arrivee_start, arrivee_end)
        combinations.append(data)
    return combinations

def save_to_text(combinations, output_file):
    with open(output_file, 'w', encoding='utf-8') as file:
        for combination in combinations:
            file.write(combination + '\n')

def save_to_json(combinations, output_file):
    with open(output_file, 'w', encoding='utf-8') as file:
        json.dump(combinations, file, ensure_ascii=False, indent=4)

def main():
    phrases_file = 'phrases.txt'
    locations_file = 'stop_desc.txt'
    output_file = '../data/combinations.json'

    phrases = read_phrases(phrases_file)
    locations = read_locations(locations_file)

    combinations = generate_combinations(phrases, locations)

    save_to_json(combinations, output_file)


if __name__ == "__main__":
    main()

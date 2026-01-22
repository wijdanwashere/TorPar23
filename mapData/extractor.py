#write a script to extract all the data from tge column "stop_name" in the file "stops.csv" and write it to a new file "stop_desc.txt"

import csv

with open('stops.csv', 'r') as file:
    reader = csv.DictReader(file, delimiter=';')
    print(reader.fieldnames)
    with open('stop_desc.txt', 'w') as file:
        for row in reader:
            print(row)
            file.write(row['stop_name'] + '\n')
            
            
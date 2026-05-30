import csv

def load_planets(path):
    with open(path, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)
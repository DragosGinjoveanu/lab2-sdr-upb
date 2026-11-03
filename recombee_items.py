import pandas as pd
from recombee_api_client.api_client import RecombeeClient, Region
from recombee_api_client.api_requests import SetItemValues, Batch
from recombee_api_client.exceptions import APIException

# TODO 1: Configurare credentiale Recombee (la fel ca la Lab 02)
DB_NAME = 'ginjoveanu-dragos-ionut-dev'
PRIVATE_TOKEN = 'Ph1VKe81Jl9cB0CElmbMKTOTOs3rybOv4SxhH99vqWTblyS5lafG1PGdPz0W0P1y'
REGION = Region.EU_WEST

client = RecombeeClient(DB_NAME, PRIVATE_TOKEN, region=REGION)

# TODO 2: Incarcarea aceluiasi dataset folosit la Lab 02
PATH_DATASET = 'ww2aircraft.csv'

def send_items():
    """Functie care citeste dataset-ul si trimite item-urile in Recombee"""
    df = pd.read_csv(PATH_DATASET, sep=';', on_bad_lines='skip', engine='python')
    
    df['PrimaryRole'] = df['PrimaryRole'].fillna("Unknown")
    df['Manufacturer'] = df['Manufacturer'].fillna("Unknown")
    df['Country'] = df['Country'].fillna("Unknown")
    df['State'] = df['State'].fillna("Unknown")
    df['Number'] = df['Number'].fillna(0).astype(int)
    df['ActiveSince'] = df['ActiveSince'].fillna(0).astype(int)
    df['LastBuilt'] = df['LastBuilt'].fillna(0).astype(int)
    df['Retired'] = df['Retired'].fillna(0).astype(int)
    df['Crew'] = df['Crew'].fillna(0).astype(int)
    
    print(f"Se trimit {len(df)} item-uri in Recombee...")
    
    requests = []
    
    for index, row in df.iterrows():
        # TODO 3: Extrageti ID-ul unic al produsului din coloana corespunzatoare din CSV
        item_id = str(row['Name']).replace('/', '-').replace(' ', '-')
        
        # TODO 4: Mapati proprietatile definite anterior cu valorile din randul curent
        # Exemplu:
        properties = {
            "PrimaryRole": str(row['PrimaryRole']),
            "Manufacturer": str(row['Manufacturer']),
            "Country": str(row['Country']),
            "Number": int(row['Number']),
            "ActiveSince": int(row['ActiveSince']),
            "LastBuilt": int(row['LastBuilt']),
            "Retired": int(row['Retired']),
            "State": str(row['State']),
            "Crew": int(row['Crew'])
        }
        
        # Adaugam request-ul de setare a valorilor pentru item
        # (SetItemValues creează automat item-ul dacă acesta nu există)
        requests.append(SetItemValues(item_id, properties, cascade_create=True))
        
        # Trimitem in loturi (batch) de cate 100 pentru eficienta
        if len(requests) == 100:
            client.send(Batch(requests))
            requests = []
            print("S-a trimis un lot de 100 item-uri...")
            
    # Trimitem si restul ramanase (daca numarul total nu e multiplu de 100)
    if requests:
        client.send(Batch(requests))
        print("S-a trimis ultimul lot de item-uri.")
        
    print("Toate item-urile au fost trimise cu succes!")

if __name__ == "__main__":
    send_items()
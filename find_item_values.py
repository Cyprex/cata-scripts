import json

perm_registry = dict()
temp_registry = dict()

#poor mans defines
KEY_ABSENT = -1
DOES_NOT_INHERIT = -1
ENTRY_UNDEFINED = -2

class item_entry:
    id = ENTRY_UNDEFINED
    price = ENTRY_UNDEFINED
    price_post = ENTRY_UNDEFINED
    inherits_from = ENTRY_UNDEFINED

def read_json(fileName):
    file = open(fileName)
    return json.load(file)

def parse_price(Obj):
    priceStr = 0

    if 'price_postapoc' in Obj:
        priceStr = Obj['price_postapoc']
    elif 'price' in Obj:
        priceStr = Obj['price']
    else:
        return 0
    
    price = int(priceStr.split()[0])
    
    if priceStr[-1] == 't': #Ends in "cent"
        price /= 100
    return price

def parse_file(fileName):
    file = open(fileName)
    j = json.load(file)
    for x in j:
        new_entry = dict()
        if not('id' in x):
            continue
        new_entry['id'] = x['id']
        inherits = 'copy-from' in x
        new_entry['copy-from'] = x['copy-from'] if inherits else DOES_NOT_INHERIT
        
        if inherits:
            new_entry['price'] = x['price'] if 'price' in x else KEY_ABSENT
            new_entry['price_postapoc'] = x['price_postapoc'] if 'price_postapoc' in x else KEY_ABSENT
            new_entry['count'] = x['count'] if 'count' in x else KEY_ABSENT
        else:
            new_entry['price'] = x['price'] if 'price' in x else 0
            new_entry['price_postapoc'] = x['price_postapoc'] if 'price_postapoc' in x else KEY_ABSENT
            new_entry['count'] = x['count'] if 'count' in x else 1

        if new_entry['copy-from']  == KEY_ABSENT:
            if(new_entry'price_postapoc' == KEY_ABSENT)
            perm_registry[new_entry['id']] = new_entry
        else:
            temp_registry[new_entry['id']] = new_entry

def print_temp_registry():
    print(f"Printing Item Registries, temporary registry, length: {len(temp_registry)}:")
    for x in temp_registry:
        print(x)
    print('-----------------------------------------------')

def print_perm_registry():
    print(f"Printing Item Registries, permanent registry, length: {len(perm_registry)}:")
    for x in perm_registry:
        print(x)
    print('-----------------------------------------------')

def print_registry_diagnostics():
    print("Print Registry Diagnostics:")
    print(f"Length of Temp Registry: {len(temp_registry)}")
    print(f"Length of Perm Registry: {len(perm_registry)}")

def resolve_inheritances():
    length_at_start = len(temp_registry)
    for x in temp_registry:
        parent_id = x['copy-from']
        if(parent_id in perm_registry):
            parent = perm_registry[parent_id]
            if x['price'] == KEY_ABSENT:
                x['price'] = parent['price']
            if x['price_postapoc'] == KEY_ABSENT:
                x['price'] = parent['price']
            if x['count'] == KEY_ABSENT:
                x['count'] == parent['count']
            
    processed = length_at_start - len(temp_registry)
    print(f"Removed {processed} items from temp registry")

parse_file("D:\Games\CDDA-git\data\json\items\\fuel.json")
resolve_inheritances()


#for x in perm_registry:
    #print(perm_registry[x])
    


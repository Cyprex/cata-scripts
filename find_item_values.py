import json
import os

perm_registry = dict()
temp_registry = dict()

#poor mans defines
KEY_ABSENT = -1337
DOES_NOT_INHERIT = -999
ENTRY_UNDEFINED = -250

class item_entry:
    id = ENTRY_UNDEFINED
    price = ENTRY_UNDEFINED
    price_post = ENTRY_UNDEFINED
    count = ENTRY_UNDEFINED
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
    file = open(fileName, "r", encoding="utf-8")
    j = json.load(file)
    for x in j:
        new_entry = item_entry()
        if 'id' in x:
            new_entry.id = x['id']
        elif 'abstract' in x:
            new_entry.id = x['abstract']
        else:
            continue
        
        inherits = 'copy-from' in x
        new_entry.inherits_from = x['copy-from'] if inherits else DOES_NOT_INHERIT
        
        new_entry.price = x['price'] if 'price' in x else KEY_ABSENT
        new_entry.price_post = x['price_postapoc'] if 'price_postapoc' in x else KEY_ABSENT
        new_entry.count = x['count'] if 'count' in x else KEY_ABSENT

        if new_entry.inherits_from  == DOES_NOT_INHERIT:
            if new_entry.price == KEY_ABSENT:
                new_entry.price = 0
            if new_entry.count == KEY_ABSENT:
                new_entry.count == 1
            perm_registry[new_entry.id] = new_entry
        else:
            temp_registry[new_entry.id] = new_entry

#---------------------#
#   Pretty Printing   #
#---------------------#

def print_temp_registry(detailed = False):
    print(f"Printing temporary registry, length: {len(temp_registry)}:")
    print_registry(temp_registry, detailed)
    print('-----------------------------------------------')

def print_perm_registry(detailed = False):
    print(f"Printing permanent registry, length: {len(perm_registry)}:")
    print_registry(perm_registry, detailed)
    print('-----------------------------------------------')

#Coming soon to a package manager near you
def leftpad(obj, length):
    base = str(obj)
    while len(base) < length:
        base = " " + base
    return base

def rightpad(obj, length):
    base = str(obj)
    while len(base) < length:
        base += " "
    return base

def print_registry(registry, detailed):
    print(f"{leftpad('ID', 25)}{leftpad('Inherits-From', 25)}{leftpad('Price',16)}{leftpad('Price_Post',16)}{leftpad('Count',8)}")
    for x in registry:
        inst = registry[x]
        str_inherits_from = str(inst.inherits_from) if inst.inherits_from != DOES_NOT_INHERIT else "NONE"
        print(f"{leftpad(inst.id, 25)}{leftpad(str_inherits_from, 25)}{leftpad(inst.price,16)}{leftpad(inst.price_post,16)}{leftpad(inst.count,8)}")


def print_registry_diagnostics():
    print("Printing registry diagnostics:")
    print(f"Length of temp registry: {len(temp_registry)}")
    print(f"Length of perm registry: {len(perm_registry)}")

def resolve_inheritances():
    to_be_moved = list()
    moved_last_iteration = 9999
    while(moved_last_iteration > 0):
        for id in temp_registry:
            obj = temp_registry[id]
            parent_id = obj.inherits_from
            if(parent_id in perm_registry):
                to_be_moved.append(id)
                
        moved_last_iteration = len(to_be_moved)
        print(f"Found {moved_last_iteration} items to move")
        for id in to_be_moved:
            inherit(id)
            perm_registry[id] = temp_registry.pop(id)
        to_be_moved.clear()
            
def inherit(child_id):
    child = temp_registry[child_id]
    parent_id = child.inherits_from
    parent = perm_registry[parent_id]

    if child.price == KEY_ABSENT:
        child.price = parent.price
    if child.price_post == KEY_ABSENT:
        child.price_post = parent.price_post
    if child.count == KEY_ABSENT:
        child.count = parent.count

def parse_directory(dir):
    files = list()
    for root, dirs, fileNames in os.walk(dir):
        for name in fileNames:
            if name.endswith('.json'):
                files.append(os.path.join(root, name))
    for file in files:
        parse_file(file)

root_dir = 'D:\Games\CDDA-git\data\json\items'
def parse_subdirectory(subdir):
    parse_directory(os.path.join(root_dir, subdir))

#parse_file("D:\Games\CDDA-git\data\json\items\\fuel.json")
parse_subdirectory("")
print_registry_diagnostics()
resolve_inheritances()
print("After resolving:")
print_registry_diagnostics()


#for x in perm_registry:
    #print(perm_registry[x])
    


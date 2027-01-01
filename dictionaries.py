stuff = {"food":15, "energy":100, "enemies":45}
#print(stuff.get("food"))
#print(stuff.items())
#print(stuff.keys())

#print(stuff.popitem())
#print(stuff)
"""""
print(stuff.setdefault("food"))
print(stuff)
print(stuff.setdefault("friends", 135))
print(stuff)
"""""

new_items = {"arrows":45, "rocks":34}
stuff.update(new_items)
print(stuff)
new_items = {"arrows":1, "rocks":4}
stuff.update(new_items)
print(stuff)

up_new = {"webs":12, "donte":94}
stuff.update(up_new)
print(stuff)

stuff.update(food = 90, cookies = 6)
print(stuff)
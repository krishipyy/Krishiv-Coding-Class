setx = {"green", "blue"}
sety = {"blue", "yellow"}

print("Original set elements:")
print(setx)
print(sety)
print()

print("Intersection of two said sets:")
setz = setx.intersection(sety)

print(setz)

seta = setx.difference(sety)
print("Difference of two said sets:", seta)
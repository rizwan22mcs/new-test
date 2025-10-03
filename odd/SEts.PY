set1 = {1, 2, 3}
set2 = {3, 4, 5}

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)
print("Symmetric Difference:", set1 ^ set2)
print("Is Subset:", {1,2}.issubset(set1))
print("Is Superset:", set1.issuperset({1}))
print("Is Disjoint:", set1.isdisjoint({6,7}))

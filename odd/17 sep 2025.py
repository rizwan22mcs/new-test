


fruit = ['apple', 'orange', 'mango', 'pineapple']

for i in range(len(fruit)):

    for j in range(len(fruit) - 1):
        
        if fruit[j] > fruit[j + 1]:


            fruit[j], fruit[j + 1] = fruit[j + 1], fruit[j]
print(fruit)





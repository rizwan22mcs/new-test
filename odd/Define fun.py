



def greet(name="Guest"):
    print("Hello,", name)

greet()          # uses default
greet("Rizwan")  # custom detail



def show_subjects(*subjects):
    print("Subjects:", subjects)

show_subjects("Math", "Physics")
show_subjects("English", "Urdu", "Science")


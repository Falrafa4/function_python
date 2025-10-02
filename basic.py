# Parameter -> name
def greet(name):
    print(f"Halo {name}")
# print(f"...") digunakan untuk format string atau concat string dengan suatu variabel

# Argument -> "Naufal"
greet("Naufal")

# function bisa memiliki lebih dari 1 parameter
def increment(number, by = 1):
    print(number+by)

increment(3, 8)
import turtle

# Skapa turtle
t = turtle.Turtle()
t.speed(5)

# --- Funktioner ---
def rita_kvadrat(t, sida, farg):
    t.pencolor(farg)
    for _ in range(4):
        t.forward(sida)
        t.left(90)

def rita_triangel(t, sida, farg):
    t.pencolor(farg)
    for _ in range(3):
        t.forward(sida)
        t.left(120)

def rita_cirkel(t, radie, farg):
    t.pencolor(farg)
    t.circle(radie)

def rita_blomma(t, sida, kronblad, farg):
    t.pencolor(farg)
    for _ in range(kronblad):
        rita_kvadrat(t, sida, farg)
        t.left(360 / kronblad)

# --- Meny ---
while True:
    print("\n--- TURTLE MENY ---")
    print("1. Rita kvadrat")
    print("2. Rita triangel")
    print("3. Rita cirkel")
    print("4. Rita blomma")
    print("5. Avsluta")

    val = input("Välj: ")

    if val == "1":
        sida = int(input("Ange sida: "))
        farg = input("Ange färg: ")
        rita_kvadrat(t, sida, farg)

    elif val == "2":
        sida = int(input("Ange sida: "))
        farg = input("Ange färg: ")
        rita_triangel(t, sida, farg)

    elif val == "3":
        radie = int(input("Ange radie: "))
        farg = input("Ange färg: ")
        rita_cirkel(t, radie, farg)

    elif val == "4":
        sida = int(input("Ange storlek på kronblad: "))
        kronblad = int(input("Ange antal kronblad: "))
        farg = input("Ange färg: ")
        rita_blomma(t, sida, kronblad, farg)

    elif val == "5":
        print("Avslutar...")
        break

    else:
        print("Ogiltigt val!")

turtle.done()
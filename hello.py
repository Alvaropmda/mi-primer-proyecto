from datetime import date

def greet(name: str) -> str:
    today = date.today().strftime("%d/%m/%Y")
    return f"Hola, {name}! Hoy es {today}."

if __name__ == "__main__":
    nombre = input("Como te llamas? ")
    print(greet(nombre))

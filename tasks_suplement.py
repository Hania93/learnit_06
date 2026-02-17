# Poziom 1: podstawowe funkcje z return
# Ćwiczenie S1: Pole trójkąta
# Napisz funkcję pole_trojkata(podstawa, wysokosc) zwracającą pole trójkąta (podstawa *
# wysokosc / 2). Przetestuj z różnymi wartościami.
# Wskazówka: Jeden return z wyrażeniem.
print("\n=========== Task 1 ===========")

def pole_trojkata(podstawa: float, wysokosc: float) -> float:
    return (podstawa * wysokosc / 2)

triangles = [{'a': 2.5, 'h': 3.2}, {'a': 10.6, 'h': 5.7}, {'a': 7.3, 'h': 11.2}]

for triangle in triangles:
    print(f"Pole trojkata o podstawie a={triangle['a']} i wysokości h={triangle['h']} wynosi {pole_trojkata(triangle['a'],triangle['h']):.2f}")

# Ćwiczenie S2: Zamiana temperatury
# Napisz dwie funkcje: celsius_na_fahrenheit(c) i fahrenheit_na_celsius(f). Wzory: F = C * 9/5 + 32
# i C = (F - 32) * 5/9. Przetestuj obie.
# Wskazówka: Każda funkcja to jedno obliczenie i return.
print("\n=========== Task 2 ===========")

def celsius_na_fahrenheit(c: float) -> float:
    return c * 9/5 + 32

def fahrenheit_na_celsius(f: float) -> float:
    return (f - 32) * 5/9

celsius = 25.5
print(f"{celsius} stopni Celsjusza to: {celsius_na_fahrenheit(celsius)} F")

fahrenheit = 20.6
print(f"{fahrenheit} F to: {fahrenheit_na_celsius(fahrenheit):.2f} stopni Celsjusza")

# Ćwiczenie S3: Pozdrowienie z domyślnym językiem
# Napisz funkcję pozdrow(imie, jezyk="pl"). Dla "pl" zwraca "Cześć, {imie}!", dla "en" — "Hello,
# {imie}!", dla "de" — "Hallo, {imie}!". Dla nieznanego języka: "Hi, {imie}!".
# Wskazówka: if/elif/else z return dla każdego języka.
print("\n=========== Task 3 ===========")

def pozdrow(imie: str, jezyk: str ="pl") -> None:
    if jezyk == "pl":
        print(f"Cześć, {imie}!")
    elif jezyk == "en":
        print(f"Hello, {imie}!")
    elif jezyk == "de":
        print(f"Hallo, {imie}!")
    else:
        print(f"Hi, {imie}!")

languages = ["de", "en", "pl", "fr"]

for language in languages:
    pozdrow("Imie", language)

pozdrow("Imie")

# Poziom 2: *args, **kwargs, zwracanie krotek
# Ćwiczenie S4: Statystyki listy
# Napisz funkcję statystyki(*args) zwracającą krotkę: (ilość, suma, średnia). Obsłuż przypadek
# pustych argumentów (zwróć 0, 0, 0).
# Wskazówka: len(args), sum(args), sum/len. Rozpakuj wynik: ilosc, suma, sr = statystyki(1, 2, 3).

print("\n=========== Task 4 ===========")

def statystyki(*args: float) -> tuple[int, float, float]:
    if not args:
        return (0,0,0)
    return (len(args), sum(args), sum(args)/len(args))

ilosc, suma, sr = statystyki(5,5,6,17,9,30)
print(f"Ilosc: {ilosc}, suma: {suma}, srednia: {sr}")

ilosc, suma, sr = statystyki()
print(f"Ilosc: {ilosc}, suma: {suma}, srednia: {sr}")

# Ćwiczenie S5: Budowanie zdania
# Napisz funkcję buduj_zdanie(*slowa, separator=" ") zwracającą string ze wszystkich słów
# połączonych separatorem. Np. buduj_zdanie("Ala", "ma", "kota") daje "Ala ma kota".
# Wskazówka: Użyj separator.join(slowa).

print("\n=========== Task 5 ===========")

def buduj_zdanie(*slowa: str, separator: str = " ") -> str:
    return separator.join(slowa)

print(buduj_zdanie('To', 'jest', 'proste', 'zdanie', 'do', 'zlozenia', separator='|'))

# Ćwiczenie S6: Karta ucznia
# Napisz funkcję karta_ucznia(imie, klasa, **oceny) zwracającą słownik. Klucze: "imie", "klasa",
# "oceny" (słownik ocen), "srednia" (średnia z ocen). Np. karta_ucznia("Jan", "3B", matematyka=4,
# fizyka=5).
# Wskazówka: Średnia = sum(oceny.values()) / len(oceny).

print("\n=========== Task 6 ===========")

def karta_ucznia(imie: str, klasa: str, **oceny: dict) -> dict | bool:
    if not oceny:
        return False
    return {
        "imie": imie,
        "klasa": klasa,
        "oceny": oceny,
        "srednia": round(sum(oceny.values())/len(oceny), 2)

    }

print(f"Karta ucznia: {karta_ucznia("Imie1", "1a", polski = 5, matematyka = 4, przyroda= 4)}")
print(karta_ucznia("Imie1", "1a"))

# Ćwiczenie S7: Zakres zmiennych
# Utwórz zmienną x = "globalna" na poziomie modułu. Napisz funkcję, która wewnątrz tworzy
# lokalną x = "lokalna" i wyświetla ją. Po wywołaniu funkcji wyświetl x na zewnątrz. Sprawdź, czy
# globalna x się zmieniła.
# Wskazówka: Nie zmieni się — lokalna zmienna istnieje tylko wewnątrz funkcji.

print("\n=========== Task 7 ===========")

x = "globalna"

def check_variable() -> None:
    x = "lokalna"
    print(f"x lokalna: {x}")

check_variable()
print(f"x globalna: {x}")

# Poziom 3: rekurencja, walidacja, adnotacje
# Ćwiczenie S8: Suma rekurencyjna
# Napisz funkcję suma_do(n) obliczającą sumę liczb od 1 do n rekurencyjnie. Przypadek bazowy: n
# == 1 daje 1. Krok: n + suma_do(n - 1).
# Wskazówka: Analogicznie do silni, ale zamiast mnożenia jest dodawanie.

print("\n=========== Task 8 ===========")

def suma_do(n: int) -> int:
    if n == 1:
        return 1
    return n + suma_do(n - 1)

limit = 8
print(f"Suma liczb od 1 do {limit} wynosi {suma_do(limit)}")

# Ćwiczenie S9: Walidator emaila
# Napisz funkcję sprawdz_email(email: str) -> bool, która zwraca True jeśli email zawiera
# dokładnie jeden znak "@" i co najmniej jedną kropkę po "@". Dodaj docstring.
# Wskazówka: Sprawdź email.count("@") == 1. Podziel przez "@" (split) i sprawdź czy po prawej
# jest kropka.

print("\n=========== Task 9 ===========")

def sprawdz_email(email: str) -> bool:
    if email.count('@') == 1:
        splitted_email = email.split('@')
        return splitted_email.pop().count('.') > 0
    return False

emails = ['email@', 'email@cos', 'email@cos.', 'email@cos.com', 'email@cos.com.cos']

for email in emails:
    print(f"Email: {email} jest {'poprawny' if sprawdz_email(email) else 'niepoprawny'}") 

# Ćwiczenie S10: Mini-projekt: Kalkulator z historią
# Napisz kalkulator jako zestaw funkcji:
# dodaj(a, b), odejmij(a, b), pomnoz(a, b), podziel(a, b)
# wykonaj(a, b, op) — wywołuje odpowiednią funkcję na podstawie operacji
# W pętli while True: pobieraj dane, wykonuj operacje, wyświetlaj wyniki. Dodaj adnotacje typów i
# docstringi do wszystkich funkcji.
# Wskazówka: W wykonaj() użyj if/elif/else aby wywołać właściwą funkcję.

print("\n=========== Task 10 ===========")

def dodaj(a: float, b: float) -> float:
    return a + b

def odejmij(a: float, b: float) -> float:
    return a - b

def pomnoz(a: float, b: float) -> float:
    return a * b

def podziel(a: float, b: float) -> float | str:
    if b == 0:
        return "Nie można dzielić przez 0"
    return a / b

def wykonaj(a: float, b: float, op: str) -> float | str:
    if op == '+':
        return dodaj(a, b)
    elif op == '-':
        return odejmij(a, b)
    elif op == '*':
        return pomnoz(a, b)
    elif op == '/':
        return podziel(a, b)
    else:
        return "Nieprawidłowy operator"

def calculator() -> None:
    while True:
        try:
            number_1 = round(float(input("Podaj pierwsza liczbe: ")), 2)
            number_2 = round(float(input("Podaj druga liczbe: ")), 2)
            operator = input("Wybierz operator '+', '-', '*' lub '/': ")

            print(f"{number_1} {operator} {number_2} = {wykonaj(number_1, number_2, operator)}")
        except ValueError:
            print("Wprowadziłeś nieprawidłową wartość. Wprowadź liczbę!")

calculator()        

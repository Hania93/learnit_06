# 1. Kalkulator: Napisz funkcję kalkulator(a, b, operacja) , która przyjmuje dwie liczby i
# string z operacją ( "+" , "-" , "*" lub / "). Funkcja powinna zwracać wynik
# odpowiedniego działania.

print("\n=========== Task 1 ===========")

def kalkulator(a: float, b: float, operacja: str) -> float | str :
    """
    Wykonuje podstawową operację arytmetyczną na dwóch liczbach.

    Parametry:
        a (float): Pierwsza liczba.
        b (float): Druga liczba.
        operacja (str): Operator matematyczny.
            Dozwolone wartości:
                '+' - dodawanie
                '-' - odejmowanie
                '*' - mnożenie
                '/' - dzielenie

    Zwraca:
        float: Wynik operacji.
        str: Błąd
    """
    if operacja == '+':
        return a + b    
    elif operacja == '-':
        return a - b    
    elif operacja == '*':
        return a * b    
    elif operacja == '/':
        if b != 0:
            return a / b
        return "Nie można podzielic przez 0"
    else:
        return 'Zły operator!'
           
print(kalkulator(1, 2, '+'))
print(kalkulator(5, 3, '-'))
print(kalkulator(6, 8, '*'))
print(kalkulator(10, 3, '/'))
print(kalkulator(3, 0, '/'))
    
# 2. Informacje o książce: Stwórz funkcję opis_ksiazki(tytul, autor,
# rok_wydania=2024) . Funkcja powinna zwracać sformatowany string, np. "Książka
# '[Tytuł]' została napisana przez [Autor] i wydana w roku [Rok wydania]." .
# Przetestuj ją, wywołując z argumentami pozycyjnymi i nazwanymi.

print("\n=========== Task 2 ===========")

def opis_ksiazki(tytul: str, autor: str, rok_wydania: int = 2024) -> str:
    return f"Książka '{tytul}' została napisana przez {autor} i wydana w roku {rok_wydania}."

print(opis_ksiazki('tytul1', 'autor1'))
print(opis_ksiazki('tytul2', 'autor2', 2020))
print(opis_ksiazki(tytul = 'tytul3', autor = 'autor3'))
print(opis_ksiazki(tytul = 'tytul3', autor = 'autor3', rok_wydania=2015))

# 3. Średnia ocen: Napisz funkcję oblicz_srednia(*args) , która przyjmuje dowolną liczbę
# ocen (argumentów pozycyjnych) i zwraca ich średnią arytmetyczną. Jeśli nie podano żadnej
# oceny, powinna zwrócić 0.

print("\n=========== Task 3 ===========")

def oblicz_srednia(*numbers: int) -> float:
    if not numbers:
        return 0    
    return sum(numbers)/len(numbers)

    #sum(numbers)/len(numbers) if numbers else 0  

print(oblicz_srednia())
print(oblicz_srednia(2,5,6,1,3))
print(oblicz_srednia(2,5))

# 4. Sprawdzanie zakresu: Zdefiniuj zmienną globalną POZIOM_DOSTEPU = "user" . Napisz
# funkcję, która próbuje zmienić tę zmienną na "admin" bez użycia słowa kluczowego
# global . Wewnątrz funkcji stwórz zmienną lokalną o tej samej nazwie. Wyświetl wartość
# zmiennej wewnątrz i na zewnątrz funkcji, aby zobaczyć różnicę.

print("\n=========== Task 4 ===========")

POZIOM_DOSTEPU = "user"

def change_mode(): 
    POZIOM_DOSTEPU = "admin"
    print(f"Wewnątrz: {POZIOM_DOSTEPU}")

change_mode()
print(f"Zewnątrz: {POZIOM_DOSTEPU}")

# 5. Adnotacje i docstring: Weź funkcję kalkulator z zadania 1. Dodaj do niej pełne
# adnotacje typów dla wszystkich parametrów i wartości zwracanej. Napisz również
# kompletny docstring opisujący jej działanie.

# 6. Wielokrotne powitanie: Napisz funkcję wielokrotne_powitanie(imie: str, ilosc:
# int) -> None , która wyświetla powitanie f"Cześć, {imie}!" tyle razy, ile wynosi
# ilosc . Ta funkcja nie powinna niczego zwracać.

print("\n=========== Task 6 ===========")

def wielokrotne_powitanie(imie: str, ilosc: int) -> None:
    for _ in range(ilosc):
        print(f"Cześć, {imie}!")

wielokrotne_powitanie('Imie', 5)

# 7. Zwracanie wielu wartości: Stwórz funkcję analiza_listy(lista: list[int]) , która
# przyjmuje listę liczb i zwraca krotkę zawierającą trzy wartości: minimum, maksimum i sumę
# elementów z listy.

print("\n=========== Task 7 ===========")

def analiza_listy(lista: list[int]) -> tuple[int]:
    return (min(lista), max(lista), sum(lista))

print(analiza_listy((1,4,3,25,17,-5,0,-1,2)))

# 8. Tworzenie profilu: Napisz funkcję stworz_profil(imie, **dane_dodatkowe) , która
# przyjmuje imię oraz dowolną liczbę nazwanych argumentów (np. wiek=30 ,
# miasto="Warszawa" ). Funkcja powinna zwrócić słownik z profilem użytkownika, gdzie
# klucz 'imie' jest obowiązkowy, a reszta danych jest pobierana z **dane_dodatkowe .

print("\n=========== Task 8 ===========")

def stworz_profil(imie: str, **dane_dodatkowe: dict) -> dict:
    return {'imie': imie,
              **dane_dodatkowe}

print(stworz_profil('Hania', nazwisko = 'Nawrot', wiek = 33, miejscowosc = 'Poznan'))

# 9. Silnia (rekurencja): Napisz funkcję silnia(n: int) -> int , która oblicza silnię liczby n
# w sposób rekurencyjny (czyli wywołując samą siebie). Pamiętaj o warunku bazowym: silnia
# z 0 to 1. (Wzór: n! = n * (n-1)! ).

print("\n=========== Task 9 ===========")

def silnia(n: int) -> int:
    if n == 0:
        return 1
    return n * silnia(n-1)

for i in range(11):
    print(f"{i}! = {silnia(i)}")

# 10. Mini-projekt: Walidator hasła: Stwórz funkcję sprawdz_haslo(haslo: str) -> bool .
# Funkcja powinna sprawdzać, czy hasło spełnia następujące warunki i zwracać True lub
# False :
# Ma co najmniej 8 znaków.
# Zawiera co najmniej jedną wielką literę.
# Zawiera co najmniej jedną cyfrę. Napisz do niej pełną dokumentację (docstring i
# adnotacje)

print("\n=========== Task 10 ===========")

def sprawdz_haslo(haslo: str) -> bool:
    """
    Sprawdza poprawność hasla, czy ma odpowiednia długość, co najmniej jedną wielką literę i co najmniej jedną cyfrę

    Parametry:
        haslo (str): Ciąg znaków do sprawdzenia

    Zwraca:
        bool: Zwraca True, jeśli hasło spełnia wszystkie wymagania, a w przeciwnym razie False
    """
    return (len(haslo) >= 8 and 
            any(letter.isupper() for letter in haslo) and 
            any(letter.isdigit() for letter in haslo))

test_passwords = ["cos", "haslo1K5", "haslo5Pl", "55555K898", "cosL5"]

for password in test_passwords:
    print(f"Hasło: {password} jest {'prawidlowe' if sprawdz_haslo(password) else 'nieprawidlowe'}")
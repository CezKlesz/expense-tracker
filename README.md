# Tracker wydatków

Prosty tracker wydatków działający w terminalu. Pozwala dodawać wydatki, przeglądać je, filtrować po kategorii oraz wizualizować rozkład kosztów na wykresie słupkowym.

## Funkcje

- Dodawanie wydatków (kwota, kategoria, opis)
- Wyświetlanie wszystkich wydatków w formie tabeli
- Filtrowanie po kategorii: `jedzenie`, `transport`, `rozrywka`, `inne`
- Podsumowanie z sumą łączną i zestawieniem per kategoria
- Wykres słupkowy (matplotlib)
- Dane przechowywane lokalnie w pliku CSV

## Struktura projektu

```
.
├── main.py          # punkt wejścia, menu CLI
├── expenses.py      # dodawanie, odczyt i zapis do CSV
├── reports.py       # tabele, podsumowania, wykres
├── data/
│   └── expenses.csv # plik z danymi (tworzony automatycznie)
└── assets/
    └── chart.png    # przykładowy wykres
```

## Wymagania

- Python 3.8+
- matplotlib

## Instalacja

```bash
# sklonuj lub pobierz pliki projektu, następnie:
pip install matplotlib
```

Nie są wymagane żadne inne zewnętrzne zależności — reszta kodu korzysta wyłącznie z biblioteki standardowej.

## Uruchomienie

```bash
python main.py
```

## Obsługa

```
=== Tracker wydatków ===
1. Dodaj wydatek
2. Wyświetl wszystkie wydatki
3. Filtruj po kategorii
4. Podsumowanie i suma
5. Wykres słupkowy
6. Wyjście
```

**Dodawanie wydatku** — program zapyta o kwotę (akceptuje przecinek i kropkę dziesiętną), kategorię oraz krótki opis. Nieznana kategoria zostaje zapisana jako `inne`.

**Filtrowanie** — wyświetla wydatki tylko z wybranej kategorii wraz z ich sumą.

**Podsumowanie** — pokazuje łączną kwotę wszystkich wydatków oraz ranking kategorii od najdroższej.

**Wykres** — otwiera okno z wykresem słupkowym; każdy słupek zawiera etykietę z kwotą w zł.

## Przykładowe działanie

### Terminal

```
Wybierz opcję: 4

Łączna suma: 655.50zł  (8 wydatków)

Kategoria                  Suma
--------------------------------
jedzenie                377.50zł
transport               148.00zł
rozrywka                105.00zł
inne                     25.00zł
```

### Wykres słupkowy

![Wykres wydatków per kategoria](assets/chart.png)

## Format pliku CSV

Dane są zapisywane w `data/expenses.csv`:

```
date,amount,category,description
2026-05-19,320.00,jedzenie,tygodniowe zakupy
2026-05-19,110.00,transport,bilet miesięczny
...
```

Plik jest tworzony automatycznie przy pierwszym uruchomieniu.

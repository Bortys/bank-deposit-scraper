# 🏦 Bank Deposit Scraper

**Automatyczne pobieranie danych o lokatach i kontach oszczędnościowych z polskich banków.**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📋 Spis treści

1. [O projekcie](#o-projekcie)
2. [Szybki start (5 minut)](#szybki-start-5-minut)
3. [Instrukcja instalacji](#instrukcja-instalacji)
4. [Jak używać](#jak-używać)
5. [Struktura projektu](#struktura-projektu)
6. [Konfiguracja](#konfiguracja)
7. [FAQ](#faq)

---

## 🎯 O projekcie

Program automatycznie:
- ✅ Pobiera dane o lokatach z polskich banków
- ✅ Zapisuje dane do bazy SQLite
- ✅ Śledzi historię zmian oprocentowania
- ✅ Eksportuje dane do CSV/Excel
- ✅ Może działać automatycznie co 7 dni

### Obsługiwane banki (15)

PKO BP | ING | Santander | mBank | Alior | BNP Paribas | BOŚ Bank | Millennium | Pekao | VeloBank | Nest Bank | Credit Agricole | Citi Handlowy | Bank BPS | Idea Bank

---

## 🚀 Szybki start (5 minut)

### Krok 1: Pobierz projekt

```bash
git clone https://github.com/TWOJA-NAZWA/bank-deposit-scraper.git
cd bank-deposit-scraper
```

### Krok 2: Uruchom instalację

```bash
bash quickstart.sh
```

### Krok 3: Uruchom demo

```bash
python3 demo.py
```

**Gotowe!** Sprawdź plik `deposits_demo.csv` - tam są przykładowe dane.

---

## 📥 Instrukcja instalacji

### Wymagania

| Wymaganie | Wersja | Jak sprawdzić |
|-----------|--------|---------------|
| Python | 3.8+ | `python3 --version` |
| pip | dowolna | `pip3 --version` |
| Git | dowolna | `git --version` |

### Instalacja krok po kroku

#### Na macOS

```bash
# 1. Zainstaluj Homebrew (jeśli nie masz)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 2. Zainstaluj Python
brew install python3

# 3. Pobierz projekt
git clone https://github.com/TWOJA-NAZWA/bank-deposit-scraper.git
cd bank-deposit-scraper

# 4. Uruchom instalację
bash quickstart.sh
```

#### Na Ubuntu/Linux

```bash
# 1. Zainstaluj wymagania
sudo apt update
sudo apt install python3 python3-pip python3-venv git

# 2. Pobierz projekt
git clone https://github.com/TWOJA-NAZWA/bank-deposit-scraper.git
cd bank-deposit-scraper

# 3. Uruchom instalację
bash quickstart.sh
```

#### Na Windows (przez WSL)

```bash
# 1. Zainstaluj WSL (w PowerShell jako Administrator)
wsl --install

# 2. Uruchom ponownie komputer, potem otwórz Ubuntu

# 3. W Ubuntu wykonaj kroki jak dla Linux
```

---

## 💻 Jak używać

### Opcja 1: Jednorazowe uruchomienie (demo)

```bash
# Aktywuj środowisko (raz na sesję)
source venv/bin/activate

# Uruchom demo
python3 demo.py
```

**Wynik:**
- `deposits.db` - baza danych SQLite
- `deposits_demo.csv` - dane w Excelu

### Opcja 2: Pełne scrapowanie

```bash
source venv/bin/activate
python3 scraper_manager.py
```

### Opcja 3: Automatyczne uruchamianie co tydzień

```bash
# Otwórz harmonogram
crontab -e

# Dodaj tę linię (uruchomi się co poniedziałek o 9:00)
0 9 * * 1 cd ~/bank-deposit-scraper && ./venv/bin/python3 scraper_manager.py >> logs/scraper.log 2>&1
```

---

## 📁 Struktura projektu

```
bank-deposit-scraper/
├── README.md              # ← Ten plik
├── demo.py                # Demo - uruchom to najpierw!
├── quickstart.sh          # Automatyczna instalacja
├── requirements.txt       # Zależności Python
│
├── database.py            # Obsługa bazy danych
├── base_scraper.py        # Bazowa klasa scrapera
├── scraper_manager.py     # Główny program
│
├── bank_scrapers/         # Scrapery dla banków
│   ├── __init__.py
│   ├── demo_scraper.py    # Przykładowy scraper
│   ├── pko_scraper.py
│   ├── ing_scraper.py
│   └── ...
│
├── data/                  # Dane wyjściowe
│   ├── deposits.db        # Baza SQLite
│   └── *.csv              # Eksporty
│
├── logs/                  # Logi
│   └── scraper.log
│
└── docs/                  # Dokumentacja
    └── IMPLEMENTATION.md
```

---

## ⚙️ Konfiguracja

### Zmiana harmonogramu

W pliku `scraper_manager.py`:

```python
# Co tydzień w poniedziałek o 9:00
manager.schedule_weekly_scrape(day="monday", hour=9, minute=0)

# Lub codziennie o 8:00
manager.schedule_daily_scrape(hour=8, minute=0)
```

### Dodanie nowego banku

1. Stwórz plik `bank_scrapers/nowy_bank_scraper.py`
2. Dodaj do `scraper_manager.py`:

```python
from bank_scrapers.nowy_bank_scraper import NowyBankScraper

BANKS = {
    ...
    'Nowy Bank': NowyBankScraper,
}
```

### Eksport danych

```python
from database import DepositDatabase

db = DepositDatabase()
db.export_to_csv("moje_dane.csv")
```

---

## 📊 Przeglądanie danych

### W terminalu (SQLite)

```bash
sqlite3 data/deposits.db

# Pokaż ostatnie 10 lokat
SELECT * FROM deposits ORDER BY scraped_date DESC LIMIT 10;

# Pokaż wszystkie banki
SELECT DISTINCT bank_name FROM deposits;

# Wyjdź
.quit
```

### W Excelu/Numbers

1. Otwórz plik `deposits_demo.csv`
2. Lub użyj programu [DB Browser for SQLite](https://sqlitebrowser.org/) do `deposits.db`

---

## ❓ FAQ

### P: Czy to legalne?

**O:** Projekt jest do użytku osobistego i edukacyjnego. Sprawdź regulaminy banków przed użyciem komercyjnym.

### P: Czy banki mnie zablokują?

**O:** Program ma wbudowane zabezpieczenia (opóźnienia, User-Agent). Zalecamy max 1 uruchomienie dziennie.

### P: Jak dodać nowy bank?

**O:** Zobacz plik `docs/IMPLEMENTATION.md` - instrukcja krok po kroku.

### P: Gdzie są moje dane?

**O:** W pliku `data/deposits.db` (baza) lub `data/*.csv` (eksport).

### P: Scraper nie zbiera danych

**O:** 
1. Sprawdź czy masz internet
2. Sprawdź logi: `cat logs/scraper.log`
3. Strona banku mogła się zmienić - zaktualizuj selektory CSS

---

## 🛠️ Rozwiązywanie problemów

| Problem | Rozwiązanie |
|---------|-------------|
| `python3: command not found` | Zainstaluj Python: `brew install python3` (macOS) |
| `Module not found` | Aktywuj venv: `source venv/bin/activate` |
| Brak danych w bazie | Sprawdź logi: `cat logs/scraper.log` |
| Cron nie działa | Sprawdź ścieżkę: `which python3` |

---

## 📄 Licencja

MIT License - używaj, modyfikuj, rozpowszechniaj.

---

## 👤 Autor

Stworzono z ❤️ dla polskiego rynku bankowego.

**Masz pytania?** Otwórz [Issue](../../issues) na GitHubie.

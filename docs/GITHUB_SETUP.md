# 📦 Instrukcja Wdrożenia na GitHub

Przewodnik krok po kroku jak opublikować projekt na GitHub.

---

## Spis treści

1. [Wymagania](#wymagania)
2. [Krok 1: Załóż konto na GitHub](#krok-1-załóż-konto-na-github)
3. [Krok 2: Zainstaluj Git](#krok-2-zainstaluj-git)
4. [Krok 3: Stwórz nowe repozytorium](#krok-3-stwórz-nowe-repozytorium)
5. [Krok 4: Prześlij kod](#krok-4-prześlij-kod)
6. [Krok 5: Włącz automatyzację](#krok-5-włącz-automatyzację)
7. [Gotowe!](#gotowe)

---

## Wymagania

- Komputer z macOS, Linux lub Windows
- Przeglądarka internetowa
- 15-30 minut czasu

---

## Krok 1: Załóż konto na GitHub

### Jeśli nie masz konta:

1. Otwórz https://github.com
2. Kliknij **Sign up**
3. Wprowadź email, hasło i nazwę użytkownika
4. Potwierdź email

### Jeśli masz konto:

1. Otwórz https://github.com
2. Zaloguj się

---

## Krok 2: Zainstaluj Git

### Na macOS

Otwórz Terminal i wpisz:

```bash
# Sprawdź czy Git jest zainstalowany
git --version

# Jeśli nie ma, zainstaluj przez Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install git
```

### Na Ubuntu/Linux

```bash
sudo apt update
sudo apt install git
```

### Na Windows

1. Pobierz Git ze strony: https://git-scm.com/download/win
2. Zainstaluj z domyślnymi ustawieniami
3. Użyj **Git Bash** zamiast CMD

### Konfiguracja Git (jednorazowo)

```bash
git config --global user.name "Twoje Imię"
git config --global user.email "twoj@email.com"
```

---

## Krok 3: Stwórz nowe repozytorium

### Na stronie GitHub:

1. Kliknij **+** w prawym górnym rogu
2. Wybierz **New repository**
3. Wypełnij:
   - **Repository name:** `bank-deposit-scraper`
   - **Description:** `Automatyczne pobieranie danych o lokatach`
   - **Visibility:** Public (lub Private)
   - ❌ **NIE** zaznaczaj "Add a README file"
4. Kliknij **Create repository**

### Skopiuj adres repozytorium

Na stronie nowego repo zobaczysz:
```
https://github.com/TWOJA-NAZWA/bank-deposit-scraper.git
```

Skopiuj ten adres!

---

## Krok 4: Prześlij kod

### Otwórz Terminal i przejdź do katalogu projektu

```bash
cd ~/bank-deposit-scraper
```

### Zainicjalizuj Git

```bash
# Inicjalizuj repozytorium Git
git init

# Dodaj wszystkie pliki
git add .

# Stwórz pierwszy commit
git commit -m "Initial commit: Bank Deposit Scraper"
```

### Połącz z GitHub i prześlij

```bash
# Dodaj remote (ZAMIEŃ na swój adres!)
git remote add origin https://github.com/TWOJA-NAZWA/bank-deposit-scraper.git

# Prześlij kod
git branch -M main
git push -u origin main
```

### Jeśli pojawi się okno logowania:

1. Wprowadź swoją nazwę użytkownika GitHub
2. Jako hasło użyj **Personal Access Token** (nie zwykłego hasła!)

### Jak zrobić Personal Access Token:

1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token (classic)
3. Zaznacz: `repo` (full control)
4. Skopiuj token i użyj jako hasło

---

## Krok 5: Włącz automatyzację (opcjonalne)

Projekt zawiera workflow GitHub Actions który automatycznie uruchamia scraper co poniedziałek.

### Włączenie Actions:

1. Otwórz swoje repozytorium na GitHub
2. Kliknij **Actions** w górnym menu
3. Kliknij **I understand my workflows, go ahead and enable them**

### Ręczne uruchomienie:

1. Actions → Weekly Scraping → Run workflow → Run workflow

### Sprawdzenie wyników:

1. Actions → Kliknij na workflow run
2. Pobierz artefakty (artifacts) z wynikami

---

## Gotowe! 🎉

Twój projekt jest teraz na GitHub!

### Co dalej?

1. **Sklonuj na inny komputer:**
   ```bash
   git clone https://github.com/TWOJA-NAZWA/bank-deposit-scraper.git
   cd bank-deposit-scraper
   bash quickstart.sh
   ```

2. **Aktualizuj kod:**
   ```bash
   git add .
   git commit -m "Opis zmian"
   git push
   ```

3. **Pobierz zmiany:**
   ```bash
   git pull
   ```

---

## Rozwiązywanie problemów

### Problem: "Permission denied"

**Rozwiązanie:** Użyj Personal Access Token zamiast hasła

### Problem: "remote origin already exists"

**Rozwiązanie:**
```bash
git remote remove origin
git remote add origin https://github.com/TWOJA-NAZWA/bank-deposit-scraper.git
```

### Problem: "Updates were rejected"

**Rozwiązanie:**
```bash
git pull origin main --rebase
git push
```

### Problem: Git nie rozpoznaje polskich znaków

**Rozwiązanie:**
```bash
git config --global core.quotepath false
```

---

## Przydatne komendy Git

| Komenda | Opis |
|---------|------|
| `git status` | Sprawdź status zmian |
| `git add .` | Dodaj wszystkie zmiany |
| `git commit -m "opis"` | Zapisz zmiany |
| `git push` | Wyślij na GitHub |
| `git pull` | Pobierz z GitHub |
| `git log` | Historia commitów |
| `git diff` | Pokaż zmiany |

---

## Struktura repozytorium

Po przesłaniu, na GitHub zobaczysz:

```
bank-deposit-scraper/
├── .github/workflows/    # Automatyzacja
├── bank_scrapers/        # Scrapery banków
├── data/                 # Dane (lokalne)
├── docs/                 # Dokumentacja
├── logs/                 # Logi (lokalne)
├── README.md             # Główna dokumentacja
├── demo.py               # Demo
├── quickstart.sh         # Instalacja
├── requirements.txt      # Zależności
└── scraper_manager.py    # Główny program
```

---

**Gratulacje! Twój projekt jest teraz na GitHub! 🚀**

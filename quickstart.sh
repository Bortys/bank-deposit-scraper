#!/bin/bash

# ===========================================
# Bank Deposit Scraper - Quick Start Script
# ===========================================

set -e  # Zatrzymaj przy błędzie

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║     🏦 Bank Deposit Scraper - Instalacja                   ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Kolory dla terminala
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Funkcja do wypisywania statusu
print_status() {
    echo -e "${GREEN}✓${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

# -------------------------------------------
# Krok 1: Sprawdź Python
# -------------------------------------------
echo "Krok 1/6: Sprawdzanie Python..."

if ! command -v python3 &> /dev/null; then
    print_error "Python3 nie znaleziony!"
    echo ""
    echo "Zainstaluj Python:"
    echo "  macOS:  brew install python3"
    echo "  Ubuntu: sudo apt install python3 python3-pip python3-venv"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
print_status "Python $PYTHON_VERSION"

# -------------------------------------------
# Krok 2: Stwórz wirtualne środowisko
# -------------------------------------------
echo ""
echo "Krok 2/6: Tworzenie wirtualnego środowiska..."

if [ ! -d "venv" ]; then
    python3 -m venv venv
    print_status "Środowisko wirtualne utworzone"
else
    print_warning "Środowisko już istnieje (pomijam)"
fi

# -------------------------------------------
# Krok 3: Aktywuj środowisko
# -------------------------------------------
echo ""
echo "Krok 3/6: Aktywacja środowiska..."

source venv/bin/activate
print_status "Środowisko aktywne"

# -------------------------------------------
# Krok 4: Zainstaluj zależności
# -------------------------------------------
echo ""
echo "Krok 4/6: Instalacja zależności (może potrwać 1-2 min)..."

pip install --upgrade pip -q
pip install -r requirements.txt -q
print_status "Zależności zainstalowane"

# -------------------------------------------
# Krok 5: Stwórz katalogi
# -------------------------------------------
echo ""
echo "Krok 5/6: Tworzenie katalogów..."

mkdir -p data logs
touch data/.gitkeep logs/.gitkeep
print_status "Katalogi utworzone: data/, logs/"

# -------------------------------------------
# Krok 6: Inicjalizuj bazę danych
# -------------------------------------------
echo ""
echo "Krok 6/6: Inicjalizacja bazy danych..."

python3 -c "
from database import DepositDatabase
db = DepositDatabase('data/deposits.db')
print('Baza danych gotowa!')
" 2>/dev/null || python3 -c "
from database import DepositDatabase
db = DepositDatabase('data/deposits.db')
"

print_status "Baza danych: data/deposits.db"

# -------------------------------------------
# Podsumowanie
# -------------------------------------------
echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║     ✅ INSTALACJA ZAKOŃCZONA POMYŚLNIE!                    ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Co teraz?"
echo ""
echo "  1. Uruchom demo:"
echo "     ${GREEN}python3 demo.py${NC}"
echo ""
echo "  2. Sprawdź wyniki:"
echo "     ${GREEN}cat data/deposits_demo.csv${NC}"
echo ""
echo "  3. Uruchom pełne scrapowanie:"
echo "     ${GREEN}python3 scraper_manager.py${NC}"
echo ""
echo "Dokumentacja: README.md"
echo ""

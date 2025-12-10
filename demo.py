#!/usr/bin/env python3
"""
DEMO SCRIPT - Uruchom to aby zobaczyć jak działa system!

Instrukcja:
1. python3 demo.py
2. Otwórz data/deposits.db w SQLite Browser
3. Lub otwórz data/deposits_demo.csv w Excelu
"""

import sys
import os

# Dodaj ścieżkę do modułów
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import DepositDatabase
from bank_scrapers.demo_scraper import DemoScraper


def print_header(text):
    """Wypisz nagłówek."""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60 + "\n")


def print_step(step_num, text):
    """Wypisz krok."""
    print(f"Krok {step_num}: {text}")


def main():
    """Główna funkcja demo."""
    
    print_header("🏦 DEMO - BANK DEPOSIT SCRAPER")
    
    # =====================================================
    # Krok 1: Inicjalizacja bazy danych
    # =====================================================
    print_step(1, "Inicjalizacja bazy danych...")
    
    db = DepositDatabase("data/deposits.db")
    print("✓ Baza danych gotowa: data/deposits.db\n")
    
    # =====================================================
    # Krok 2: Uruchomienie demo scrapera
    # =====================================================
    print_step(2, "Uruchomienie Demo Scrapera...")
    
    scraper = DemoScraper()
    result = scraper.run()
    
    print(f"✓ Scraper zakończył pracę: {result['status']}\n")
    
    # =====================================================
    # Krok 3: Wyświetlenie wyników
    # =====================================================
    print_step(3, "Wyniki scrapowania:")
    print(f"  - Lokat: {len(result['deposits'])}")
    print(f"  - Kont oszczędnościowych: {len(result['savings_accounts'])}\n")
    
    # =====================================================
    # Krok 4: Zapisanie danych do bazy
    # =====================================================
    print_step(4, "Zapisywanie danych do bazy...")
    
    saved_count = 0
    
    for deposit in result['deposits']:
        success = db.insert_deposit(
            bank_name="Demo Bank",
            product_type=deposit.get('product_type'),
            interest_rate=deposit.get('interest_rate'),
            period=deposit.get('period'),
            conditions=deposit.get('conditions'),
            channel=deposit.get('channel'),
            min_amount=deposit.get('min_amount'),
            max_amount=deposit.get('max_amount'),
            source_url=deposit.get('source_url')
        )
        if success:
            saved_count += 1
    
    for savings in result['savings_accounts']:
        success = db.insert_savings_account(
            bank_name="Demo Bank",
            product_type=savings.get('product_type'),
            interest_rate=savings.get('interest_rate'),
            interest_rate_50k=savings.get('interest_rate_50k'),
            interest_rate_100k=savings.get('interest_rate_100k'),
            interest_rate_200k=savings.get('interest_rate_200k'),
            period=savings.get('period'),
            conditions=savings.get('conditions'),
            channel=savings.get('channel'),
            ror=savings.get('ror'),
            max_amount=savings.get('max_amount'),
            capitalization=savings.get('capitalization'),
            source_url=savings.get('source_url')
        )
        if success:
            saved_count += 1
    
    print(f"✓ Zapisano {saved_count} rekordów do bazy\n")
    
    # =====================================================
    # Krok 5: Wyświetlenie danych z bazy
    # =====================================================
    print_step(5, "Dane z bazy danych:")
    
    deposits_from_db = db.get_latest_rates(bank_name="Demo Bank", limit=10)
    
    if deposits_from_db:
        print(f"\nOstatnie lokaty ({len(deposits_from_db)} rekordów):")
        print("-" * 60)
        
        for row in deposits_from_db[:5]:  # Pokaż max 5
            # row: (id, bank_name, product_type, interest_rate, period, ...)
            rate_percent = row[3] * 100 if row[3] else 0
            print(f"  {row[2]}: {rate_percent:.1f}% ({row[4]})")
    else:
        print("  (Brak danych w bazie)")
    
    # =====================================================
    # Krok 6: Eksport do CSV
    # =====================================================
    print_step(6, "\nEksport danych do CSV...")
    
    db.export_to_csv("data/deposits_demo.csv")
    print("✓ Dane wyeksportowane do: data/deposits_demo.csv\n")
    
    # =====================================================
    # Krok 7: Podsumowanie
    # =====================================================
    print_header("✅ DEMO ZAKOŃCZONE POMYŚLNIE!")
    
    print("Co się stało:")
    print("  1. ✓ Baza danych została zainicjalizowana")
    print("  2. ✓ Demo scraper pobrał przykładowe dane")
    print("  3. ✓ Dane zostały zapisane do bazy")
    print("  4. ✓ Dane zostały wyeksportowane do CSV")
    print()
    
    print("Pliki utworzone:")
    print("  📁 data/deposits.db      (baza danych SQLite)")
    print("  📁 data/deposits_demo.csv (dane w formacie CSV)")
    print()
    
    print("Następne kroki:")
    print("  1. Otwórz data/deposits_demo.csv w Excelu")
    print("  2. Lub użyj DB Browser for SQLite na data/deposits.db")
    print("  3. Implementuj scrapery dla rzeczywistych banków")
    print("  4. Skonfiguruj harmonogram (cron)")
    print()
    
    print("Aby uruchomić pełny system:")
    print("  python3 scraper_manager.py")
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠ Przerwano przez użytkownika")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Błąd: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

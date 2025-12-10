#!/usr/bin/env python3
"""
Main scraper manager - orchestrates all bank scrapers.
Główny program zarządzający wszystkimi scraperami bankowymi.
"""

import sys
import os
import time
import json
import logging
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

# Dodaj ścieżkę do modułów
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import DepositDatabase
from bank_scrapers import (
    DemoScraper,
    PKOScraper,
    INGScraper,
    SantanderScraper,
    AliorScraper,
    MBankScraper,
)

# Konfiguracja logowania
os.makedirs('logs', exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/scraper.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class ScraperManager:
    """
    Manages all bank scrapers.
    Zarządza wszystkimi scraperami bankowymi.
    """
    
    # Lista wszystkich banków do scrapowania
    # Dodaj True/False aby włączyć/wyłączyć scraper
    BANKS = {
        'Demo Bank': (DemoScraper, True),           # Demo - zawsze działa
        'PKO Bank Polski': (PKOScraper, False),     # Wymaga implementacji
        'ING Bank Śląski': (INGScraper, False),     # Wymaga implementacji
        'Santander Bank Polska': (SantanderScraper, False),
        'Alior Bank': (AliorScraper, False),
        'mBank': (MBankScraper, False),
    }
    
    def __init__(self, db_path: str = "data/deposits.db"):
        """Initialize scraper manager."""
        self.db = DepositDatabase(db_path)
        self.results = []
    
    def get_active_banks(self) -> dict:
        """Get only active (enabled) banks."""
        return {
            name: scraper_class 
            for name, (scraper_class, enabled) in self.BANKS.items() 
            if enabled
        }
    
    def scrape_bank(self, bank_name: str, scraper_class) -> dict:
        """
        Scrape a single bank.
        
        Args:
            bank_name: Nazwa banku
            scraper_class: Klasa scrapera
            
        Returns:
            Wyniki scrapowania
        """
        try:
            logger.info(f"Rozpoczynam scrapowanie: {bank_name}")
            start_time = time.time()
            
            # Uruchom scraper
            scraper = scraper_class()
            result = scraper.run()
            
            execution_time = time.time() - start_time
            
            # Zapisz lokaty do bazy
            deposits_saved = 0
            for deposit in result.get('deposits', []):
                success = self.db.insert_deposit(
                    bank_name=bank_name,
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
                    deposits_saved += 1
            
            # Zapisz konta oszczędnościowe do bazy
            savings_saved = 0
            for savings in result.get('savings_accounts', []):
                success = self.db.insert_savings_account(
                    bank_name=bank_name,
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
                    savings_saved += 1
            
            # Loguj wykonanie
            total_records = deposits_saved + savings_saved
            self.db.log_scraping(
                bank_name=bank_name,
                status=result.get('status', 'success'),
                message=result.get('error', ''),
                records_scraped=total_records,
                execution_time=execution_time
            )
            
            logger.info(f"✓ {bank_name}: {total_records} rekordów w {execution_time:.2f}s")
            return result
            
        except Exception as e:
            logger.error(f"✗ Błąd scrapowania {bank_name}: {e}")
            self.db.log_scraping(
                bank_name=bank_name,
                status='error',
                message=str(e),
                records_scraped=0,
                execution_time=0
            )
            return {'status': 'error', 'error': str(e), 'bank_name': bank_name}
    
    def scrape_all_banks(self, parallel: bool = True, max_workers: int = 3):
        """
        Scrape all active banks.
        
        Args:
            parallel: Czy scrapować równolegle
            max_workers: Maksymalna liczba równoległych scraperów
        """
        logger.info("=" * 60)
        logger.info(f"Rozpoczęcie scrapowania: {datetime.now()}")
        logger.info("=" * 60)
        
        active_banks = self.get_active_banks()
        logger.info(f"Aktywne banki: {list(active_banks.keys())}")
        
        self.results = []
        
        if parallel and len(active_banks) > 1:
            # Równoległe scrapowanie
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                futures = {
                    executor.submit(self.scrape_bank, bank_name, scraper_class): bank_name
                    for bank_name, scraper_class in active_banks.items()
                }
                
                for future in as_completed(futures):
                    bank_name = futures[future]
                    try:
                        result = future.result()
                        self.results.append(result)
                    except Exception as e:
                        logger.error(f"Exception dla {bank_name}: {e}")
        else:
            # Sekwencyjne scrapowanie
            for bank_name, scraper_class in active_banks.items():
                result = self.scrape_bank(bank_name, scraper_class)
                self.results.append(result)
        
        logger.info("=" * 60)
        logger.info(f"Zakończenie scrapowania: {datetime.now()}")
        logger.info("=" * 60)
        
        return self.results
    
    def export_results(self, filename: str = "data/scraping_results.json"):
        """Export scraping results to JSON."""
        os.makedirs(os.path.dirname(filename) if os.path.dirname(filename) else '.', exist_ok=True)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False, default=str)
        logger.info(f"Wyniki wyeksportowane do {filename}")
    
    def get_summary(self) -> dict:
        """Get summary of scraping results."""
        summary = {
            'timestamp': datetime.now().isoformat(),
            'total_banks': len(self.get_active_banks()),
            'results': []
        }
        
        for result in self.results:
            summary['results'].append({
                'bank': result.get('bank_name'),
                'status': result.get('status'),
                'deposits': len(result.get('deposits', [])),
                'savings_accounts': len(result.get('savings_accounts', []))
            })
        
        return summary
    
    def print_summary(self):
        """Print summary to console."""
        summary = self.get_summary()
        
        print("\n" + "=" * 60)
        print("PODSUMOWANIE SCRAPOWANIA")
        print("=" * 60)
        print(f"Czas: {summary['timestamp']}")
        print(f"Banki: {summary['total_banks']}")
        print("-" * 60)
        
        total_deposits = 0
        total_savings = 0
        
        for result in summary['results']:
            status_icon = "✓" if result['status'] == 'success' else "✗"
            print(f"{status_icon} {result['bank']}")
            print(f"    Lokaty: {result['deposits']}, Konta: {result['savings_accounts']}")
            total_deposits += result['deposits']
            total_savings += result['savings_accounts']
        
        print("-" * 60)
        print(f"RAZEM: {total_deposits} lokat, {total_savings} kont oszczędnościowych")
        print("=" * 60)


def main():
    """Main entry point."""
    print("\n🏦 Bank Deposit Scraper")
    print("=" * 40)
    
    # Inicjalizacja
    manager = ScraperManager()
    
    # Uruchom scrapowanie
    manager.scrape_all_banks()
    
    # Wyświetl podsumowanie
    manager.print_summary()
    
    # Eksportuj wyniki
    manager.export_results()
    
    # Eksportuj do CSV
    manager.db.export_to_csv("data/deposits_export.csv")
    
    print("\nPliki wyjściowe:")
    print("  📁 data/deposits.db")
    print("  📁 data/deposits_export.csv")
    print("  📁 data/scraping_results.json")
    print("  📁 logs/scraper.log")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠ Przerwano przez użytkownika")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Błąd krytyczny: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

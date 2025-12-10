"""
Demo Scraper - Przykładowe dane do demonstracji.
Pokazuje jak działają scrapery bez potrzeby rzeczywistego dostępu do internetu.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_scraper import BaseScraper


class DemoScraper(BaseScraper):
    """
    Demo scraper z przykładowymi danymi.
    Używaj tego do testowania bez połączenia z internetem.
    """
    
    def __init__(self):
        super().__init__("Demo Bank", "https://www.demo-bank.pl")
    
    def scrape_deposits(self) -> list:
        """Zwraca przykładowe dane o lokatach."""
        
        # Przykładowe dane (w rzeczywistości byłyby pobrane ze strony)
        deposits = [
            {
                'product_type': 'Lokata 1-miesięczna',
                'interest_rate': 0.035,  # 3.5%
                'period': '1M',
                'conditions': 'Brak',
                'channel': 'Dowolny',
                'min_amount': None,
                'max_amount': None,
                'source_url': 'https://www.demo-bank.pl/lokaty'
            },
            {
                'product_type': 'Lokata 3-miesięczna',
                'interest_rate': 0.038,  # 3.8%
                'period': '3M',
                'conditions': 'Nowe środki',
                'channel': 'Dowolny',
                'min_amount': 1000,
                'max_amount': 100000,
                'source_url': 'https://www.demo-bank.pl/lokaty'
            },
            {
                'product_type': 'Lokata 6-miesięczna',
                'interest_rate': 0.040,  # 4.0%
                'period': '6M',
                'conditions': 'Brak',
                'channel': 'Internet',
                'min_amount': None,
                'max_amount': None,
                'source_url': 'https://www.demo-bank.pl/lokaty'
            },
            {
                'product_type': 'Lokata 12-miesięczna',
                'interest_rate': 0.042,  # 4.2%
                'period': '12M',
                'conditions': 'Nowy klient',
                'channel': 'Dowolny',
                'min_amount': 5000,
                'max_amount': 500000,
                'source_url': 'https://www.demo-bank.pl/lokaty'
            },
            {
                'product_type': 'Lokata 24-miesięczna',
                'interest_rate': 0.041,  # 4.1%
                'period': '24M',
                'conditions': 'Brak',
                'channel': 'Dowolny',
                'min_amount': None,
                'max_amount': None,
                'source_url': 'https://www.demo-bank.pl/lokaty'
            },
        ]
        
        self.logger.info(f"Demo: Zwrócono {len(deposits)} lokat")
        return deposits
    
    def scrape_savings_accounts(self) -> list:
        """Zwraca przykładowe dane o kontach oszczędnościowych."""
        
        savings = [
            {
                'product_type': 'Konto Oszczędnościowe Standard',
                'interest_rate': 0.025,  # 2.5%
                'interest_rate_50k': 0.025,
                'interest_rate_100k': 0.030,
                'interest_rate_200k': 0.032,
                'period': None,
                'conditions': 'Standard',
                'channel': 'Online',
                'ror': 'Nie wymagany',
                'max_amount': 1000000,
                'capitalization': 'Miesięczna',
                'source_url': 'https://www.demo-bank.pl/konta'
            },
            {
                'product_type': 'Konto Promocyjne',
                'interest_rate': 0.035,  # 3.5%
                'interest_rate_50k': 0.035,
                'interest_rate_100k': 0.035,
                'interest_rate_200k': 0.035,
                'period': '3M',
                'conditions': 'Nowe środki',
                'channel': 'Online',
                'ror': 'Wymagany',
                'max_amount': 100000,
                'capitalization': 'Miesięczna',
                'source_url': 'https://www.demo-bank.pl/konta'
            },
        ]
        
        self.logger.info(f"Demo: Zwrócono {len(savings)} kont oszczędnościowych")
        return savings


# Test standalone
if __name__ == "__main__":
    scraper = DemoScraper()
    result = scraper.run()
    
    print("\n" + "=" * 50)
    print("WYNIKI DEMO SCRAPERA")
    print("=" * 50)
    
    print(f"\nBank: {result['bank_name']}")
    print(f"Status: {result['status']}")
    print(f"Timestamp: {result['timestamp']}")
    
    print(f"\nLokaty ({len(result['deposits'])}):")
    for d in result['deposits']:
        rate = d['interest_rate'] * 100
        print(f"  - {d['product_type']}: {rate:.1f}% ({d['period']})")
    
    print(f"\nKonta oszczędnościowe ({len(result['savings_accounts'])}):")
    for s in result['savings_accounts']:
        rate = s['interest_rate'] * 100
        print(f"  - {s['product_type']}: {rate:.1f}%")

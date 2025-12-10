"""
ING Bank Śląski scraper template.
UWAGA: To jest szablon - wymaga implementacji.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_scraper import BaseScraper


class INGScraper(BaseScraper):
    """Scraper for ING Bank Śląski."""
    
    def __init__(self):
        super().__init__("ING Bank Śląski", "https://www.ing.pl")
    
    def scrape_deposits(self) -> list:
        """Scrape deposit products from ING."""
        deposits = []
        
        try:
            url = "https://www.ing.pl/indywidualni/oszczednosci-i-inwestycje/lokaty"
            soup = self.fetch_page(url)
            
            if not soup:
                return deposits
            
            # TODO: Zaimplementuj parsowanie HTML
            # Użyj DevTools (F12) żeby znaleźć selektory CSS
            
            self.logger.info(f"Pobrano {len(deposits)} lokat z ING")
            
        except Exception as e:
            self.logger.error(f"Błąd scrapowania ING: {e}")
        
        return deposits
    
    def scrape_savings_accounts(self) -> list:
        """Scrape savings accounts from ING."""
        return []  # TODO: Zaimplementuj


if __name__ == "__main__":
    scraper = INGScraper()
    result = scraper.run()
    print(f"ING: {len(result['deposits'])} lokat")

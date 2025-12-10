"""
PKO Bank Polski scraper.
UWAGA: To jest szablon - wymaga implementacji na podstawie aktualnej struktury strony.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_scraper import BaseScraper


class PKOScraper(BaseScraper):
    """
    Scraper for PKO Bank Polski.
    
    Do implementacji:
    1. Otwórz https://www.pkobp.pl/lokaty w przeglądarce
    2. Naciśnij F12 aby otworzyć DevTools
    3. Znajdź selektory CSS dla danych o lokatach
    4. Zaimplementuj metody poniżej
    """
    
    def __init__(self):
        super().__init__(
            bank_name="PKO Bank Polski",
            base_url="https://www.pkobp.pl"
        )
    
    def scrape_deposits(self) -> list:
        """Scrape deposit products from PKO Bank Polski."""
        deposits = []
        
        try:
            # URL strony z lokatami
            url = "https://www.pkobp.pl/klienci-indywidualni/oszczedzaj-i-inwestuj/lokaty/"
            
            soup = self.fetch_page(url)
            if not soup:
                self.logger.warning("Nie udało się pobrać strony PKO")
                return deposits
            
            # TODO: Zaimplementuj parsowanie HTML
            # Przykład (wymaga dostosowania do aktualnej struktury strony):
            #
            # for item in soup.select('.product-card'):
            #     name = self.extract_text(item, '.product-name')
            #     rate_text = self.extract_text(item, '.interest-rate')
            #     period = self.extract_text(item, '.period')
            #     
            #     deposit = {
            #         'product_type': name,
            #         'interest_rate': self.extract_number(rate_text),
            #         'period': period,
            #         'conditions': 'Standard',
            #         'channel': 'Online',
            #         'source_url': url
            #     }
            #     deposits.append(deposit)
            
            self.logger.info(f"Pobrano {len(deposits)} lokat z PKO")
            
        except Exception as e:
            self.logger.error(f"Błąd scrapowania PKO: {e}")
        
        return deposits
    
    def scrape_savings_accounts(self) -> list:
        """Scrape savings account products from PKO Bank Polski."""
        savings = []
        
        try:
            url = "https://www.pkobp.pl/klienci-indywidualni/oszczedzaj-i-inwestuj/konta-oszczednosciowe/"
            
            soup = self.fetch_page(url)
            if not soup:
                return savings
            
            # TODO: Zaimplementuj parsowanie HTML
            
            self.logger.info(f"Pobrano {len(savings)} kont oszczędnościowych z PKO")
            
        except Exception as e:
            self.logger.error(f"Błąd scrapowania kont PKO: {e}")
        
        return savings


if __name__ == "__main__":
    scraper = PKOScraper()
    result = scraper.run()
    print(f"PKO: {len(result['deposits'])} lokat, {len(result['savings_accounts'])} kont")

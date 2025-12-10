"""mBank scraper template."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_scraper import BaseScraper


class MBankScraper(BaseScraper):
    """Scraper for mBank."""
    
    def __init__(self):
        super().__init__("mBank", "https://www.mbank.pl")
    
    def scrape_deposits(self) -> list:
        deposits = []
        # TODO: Zaimplementuj
        return deposits
    
    def scrape_savings_accounts(self) -> list:
        return []  # TODO: Zaimplementuj

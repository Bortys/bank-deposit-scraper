"""Santander Bank Polska scraper template."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_scraper import BaseScraper


class SantanderScraper(BaseScraper):
    """Scraper for Santander Bank Polska."""
    
    def __init__(self):
        super().__init__("Santander Bank Polska", "https://www.santander.pl")
    
    def scrape_deposits(self) -> list:
        deposits = []
        # TODO: Zaimplementuj
        return deposits
    
    def scrape_savings_accounts(self) -> list:
        return []  # TODO: Zaimplementuj

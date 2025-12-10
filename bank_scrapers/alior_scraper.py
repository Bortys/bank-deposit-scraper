"""Alior Bank scraper template."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_scraper import BaseScraper


class AliorScraper(BaseScraper):
    """Scraper for Alior Bank."""
    
    def __init__(self):
        super().__init__("Alior Bank", "https://www.aliorbank.pl")
    
    def scrape_deposits(self) -> list:
        deposits = []
        # TODO: Zaimplementuj
        return deposits
    
    def scrape_savings_accounts(self) -> list:
        return []  # TODO: Zaimplementuj

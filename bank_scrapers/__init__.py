"""
Bank scrapers module.
Moduł zawierający scrapery dla poszczególnych banków.
"""

from .demo_scraper import DemoScraper
from .pko_scraper import PKOScraper
from .ing_scraper import INGScraper
from .santander_scraper import SantanderScraper
from .alior_scraper import AliorScraper
from .mbank_scraper import MBankScraper

__all__ = [
    'DemoScraper',
    'PKOScraper', 
    'INGScraper',
    'SantanderScraper',
    'AliorScraper',
    'MBankScraper',
]

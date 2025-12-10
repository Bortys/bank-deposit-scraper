"""
Base scraper class with common functionality for all bank scrapers.
Bazowa klasa scrapera z wspólną funkcjonalnością dla wszystkich banków.
"""

import requests
from bs4 import BeautifulSoup
import logging
from abc import ABC, abstractmethod
from datetime import datetime
import time
import re


class BaseScraper(ABC):
    """
    Abstract base class for bank scrapers.
    
    Każdy scraper bankowy powinien dziedziczyć z tej klasy
    i zaimplementować metody scrape_deposits() i scrape_savings_accounts().
    """
    
    def __init__(self, bank_name: str, base_url: str):
        """
        Initialize scraper.
        
        Args:
            bank_name: Nazwa banku (np. "PKO Bank Polski")
            base_url: Bazowy URL strony banku (np. "https://www.pkobp.pl")
        """
        self.bank_name = bank_name
        self.base_url = base_url
        self.session = requests.Session()
        
        # Ustaw nagłówki żeby wyglądać jak przeglądarka
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'pl-PL,pl;q=0.9,en-US;q=0.8,en;q=0.7',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
        })
        
        self.setup_logging()
    
    def setup_logging(self):
        """Setup logging for scraper."""
        self.logger = logging.getLogger(self.bank_name)
        
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                f'[{self.bank_name}] %(asctime)s - %(levelname)s - %(message)s',
                datefmt='%H:%M:%S'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            self.logger.setLevel(logging.INFO)
    
    def fetch_page(self, url: str, retries: int = 3, delay: float = 1.0) -> BeautifulSoup:
        """
        Fetch and parse a web page.
        
        Args:
            url: URL strony do pobrania
            retries: Liczba prób w przypadku błędu
            delay: Opóźnienie między próbami (w sekundach)
            
        Returns:
            BeautifulSoup object lub None w przypadku błędu
        """
        for attempt in range(retries):
            try:
                # Dodaj małe opóźnienie żeby nie obciążać serwera
                if attempt > 0:
                    time.sleep(delay * (2 ** attempt))  # Exponential backoff
                
                response = self.session.get(url, timeout=15)
                response.raise_for_status()
                
                # Sprawdź encoding
                if response.encoding is None:
                    response.encoding = 'utf-8'
                
                return BeautifulSoup(response.content, 'html.parser')
                
            except requests.exceptions.Timeout:
                self.logger.warning(f"Timeout przy próbie {attempt + 1}/{retries}: {url}")
            except requests.exceptions.HTTPError as e:
                self.logger.warning(f"HTTP Error {e.response.status_code} przy próbie {attempt + 1}/{retries}")
            except requests.RequestException as e:
                self.logger.warning(f"Request error przy próbie {attempt + 1}/{retries}: {e}")
        
        self.logger.error(f"Nie udało się pobrać strony po {retries} próbach: {url}")
        return None
    
    def extract_text(self, element, selector: str) -> str:
        """
        Extract text from element using CSS selector.
        
        Args:
            element: BeautifulSoup element
            selector: CSS selector
            
        Returns:
            Tekst lub None
        """
        if element is None:
            return None
        el = element.select_one(selector)
        return el.get_text(strip=True) if el else None
    
    def extract_number(self, text: str) -> float:
        """
        Extract number from text (handles Polish format).
        
        Args:
            text: Tekst zawierający liczbę (np. "4,5%", "4.5", "4,50 %")
            
        Returns:
            Liczba jako float lub None
        """
        if not text:
            return None
        
        # Usuń znaki specjalne
        text = text.replace('%', '').replace('zł', '').replace('PLN', '')
        text = text.replace(' ', '').strip()
        
        # Zamień polską przecinek na kropkę
        text = text.replace(',', '.')
        
        # Usuń wszystko oprócz cyfr i kropki
        text = re.sub(r'[^\d.]', '', text)
        
        try:
            value = float(text)
            # Jeśli wartość > 1, zakładamy że to procent (np. 4.5 -> 0.045)
            # Jeśli <= 1, zakładamy że to już ułamek
            if value > 1:
                return value / 100
            return value
        except ValueError:
            return None
    
    def extract_all_text(self, element, selector: str) -> list:
        """
        Extract text from all matching elements.
        
        Args:
            element: BeautifulSoup element
            selector: CSS selector
            
        Returns:
            Lista tekstów
        """
        if element is None:
            return []
        elements = element.select(selector)
        return [el.get_text(strip=True) for el in elements if el.get_text(strip=True)]
    
    @abstractmethod
    def scrape_deposits(self) -> list:
        """
        Scrape deposit products. Must be implemented by subclass.
        
        Returns:
            Lista słowników z danymi o lokatach:
            [
                {
                    'product_type': str,      # Nazwa produktu
                    'interest_rate': float,   # Oprocentowanie (jako ułamek, np. 0.045)
                    'period': str,            # Okres (np. "12M", "6 miesięcy")
                    'conditions': str,        # Warunki (np. "Nowy klient")
                    'channel': str,           # Kanał (np. "Online", "Oddział")
                    'min_amount': float,      # Minimalna kwota
                    'max_amount': float,      # Maksymalna kwota
                    'source_url': str,        # URL źródła
                },
                ...
            ]
        """
        pass
    
    @abstractmethod
    def scrape_savings_accounts(self) -> list:
        """
        Scrape savings account products. Must be implemented by subclass.
        
        Returns:
            Lista słowników z danymi o kontach oszczędnościowych
        """
        pass
    
    def run(self) -> dict:
        """
        Run complete scraping for this bank.
        
        Returns:
            Słownik z wynikami:
            {
                'bank_name': str,
                'deposits': list,
                'savings_accounts': list,
                'status': 'success' | 'error',
                'timestamp': str,
                'error': str (opcjonalne)
            }
        """
        results = {
            'bank_name': self.bank_name,
            'deposits': [],
            'savings_accounts': [],
            'status': 'success',
            'timestamp': datetime.now().isoformat()
        }
        
        try:
            self.logger.info(f"Rozpoczynam scrapowanie {self.bank_name}")
            
            # Scrape deposits
            try:
                deposits = self.scrape_deposits()
                results['deposits'] = deposits
                self.logger.info(f"Pobrano {len(deposits)} lokat")
            except Exception as e:
                self.logger.error(f"Błąd przy scrapowaniu lokat: {e}")
            
            # Scrape savings accounts
            try:
                savings = self.scrape_savings_accounts()
                results['savings_accounts'] = savings
                self.logger.info(f"Pobrano {len(savings)} kont oszczędnościowych")
            except Exception as e:
                self.logger.error(f"Błąd przy scrapowaniu kont: {e}")
            
            self.logger.info(f"Zakończono scrapowanie {self.bank_name}")
            
        except Exception as e:
            self.logger.error(f"Krytyczny błąd: {e}")
            results['status'] = 'error'
            results['error'] = str(e)
        
        return results


class ScraperRegistry:
    """
    Registry for all bank scrapers.
    Rejestr wszystkich scraperów bankowych.
    """
    
    _scrapers = {}
    
    @classmethod
    def register(cls, bank_name: str, scraper_class):
        """Register a scraper class."""
        cls._scrapers[bank_name] = scraper_class
    
    @classmethod
    def get_scraper(cls, bank_name: str):
        """Get scraper for a bank."""
        return cls._scrapers.get(bank_name)
    
    @classmethod
    def get_all_scrapers(cls):
        """Get all registered scrapers."""
        return cls._scrapers
    
    @classmethod
    def list_banks(cls):
        """List all available banks."""
        return list(cls._scrapers.keys())

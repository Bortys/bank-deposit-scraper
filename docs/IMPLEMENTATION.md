# 🔧 Przewodnik Implementacji Scraperów

Instrukcja krok po kroku jak zaimplementować scraper dla nowego banku.

---

## Spis treści

1. [Przygotowanie](#przygotowanie)
2. [Analiza strony banku](#analiza-strony-banku)
3. [Implementacja scrapera](#implementacja-scrapera)
4. [Testowanie](#testowanie)
5. [Dodanie do systemu](#dodanie-do-systemu)
6. [Rozwiązywanie problemów](#rozwiązywanie-problemów)

---

## Przygotowanie

### Wymagania

- Python 3.8+
- Przeglądarka z DevTools (Chrome, Firefox, Safari)
- Podstawowa znajomość HTML i CSS

### Struktura pliku scrapera

Każdy scraper to plik Python w katalogu `bank_scrapers/` o nazwie `nazwaBanku_scraper.py`.

---

## Analiza strony banku

### Krok 1: Otwórz stronę banku

1. Otwórz stronę z lokatami (np. https://www.pkobp.pl/lokaty)
2. Naciśnij **F12** lub **Cmd+Option+I** (macOS) aby otworzyć DevTools

### Krok 2: Znajdź elementy z danymi

1. W DevTools kliknij **Elements** (lub **Inspector**)
2. Kliknij ikonę selektora (strzałka w lewym górnym rogu)
3. Kliknij na element z danymi (np. oprocentowanie)
4. Obserwuj HTML w DevTools

### Krok 3: Zidentyfikuj selektory CSS

Szukaj:

```html
<!-- Przykład HTML strony banku -->
<div class="product-card">
  <h3 class="product-name">Lokata 12M</h3>
  <span class="interest-rate">4.5%</span>
  <span class="period">12 miesięcy</span>
  <span class="conditions">Nowy klient</span>
</div>
```

Selektory CSS:
- `.product-card` - klasa głównego elementu
- `.interest-rate` - klasa dla oprocentowania
- `.period` - klasa dla okresu

---

## Implementacja scrapera

### Szablon scrapera

```python
"""
Nazwa Banku scraper.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_scraper import BaseScraper


class NazwaBankuScraper(BaseScraper):
    """Scraper for Nazwa Banku."""
    
    def __init__(self):
        super().__init__(
            bank_name="Nazwa Banku",
            base_url="https://www.nazwabanku.pl"
        )
    
    def scrape_deposits(self) -> list:
        """Scrape deposit products."""
        deposits = []
        
        try:
            # 1. Pobierz stronę
            url = "https://www.nazwabanku.pl/lokaty"
            soup = self.fetch_page(url)
            
            if not soup:
                self.logger.warning("Nie udało się pobrać strony")
                return deposits
            
            # 2. Znajdź wszystkie elementy z lokatami
            for item in soup.select('.product-card'):
                try:
                    # 3. Ekstrahuj dane
                    name = self.extract_text(item, '.product-name')
                    rate_text = self.extract_text(item, '.interest-rate')
                    period = self.extract_text(item, '.period')
                    conditions = self.extract_text(item, '.conditions')
                    
                    # 4. Konwertuj oprocentowanie na liczbę
                    rate = self.extract_number(rate_text)
                    
                    # 5. Dodaj do listy jeśli mamy dane
                    if rate is not None:
                        deposit = {
                            'product_type': name or 'Lokata',
                            'interest_rate': rate,
                            'period': period,
                            'conditions': conditions or 'Standard',
                            'channel': 'Online',
                            'min_amount': None,
                            'max_amount': None,
                            'source_url': url
                        }
                        deposits.append(deposit)
                        self.logger.info(f"Znaleziono: {name} - {rate*100:.1f}%")
                
                except Exception as e:
                    self.logger.error(f"Błąd parsowania elementu: {e}")
                    continue
            
            self.logger.info(f"Pobrano {len(deposits)} lokat")
            
        except Exception as e:
            self.logger.error(f"Błąd scrapowania: {e}")
        
        return deposits
    
    def scrape_savings_accounts(self) -> list:
        """Scrape savings accounts."""
        savings = []
        # Implementacja analogiczna do scrape_deposits()
        return savings


# Test standalone
if __name__ == "__main__":
    scraper = NazwaBankuScraper()
    result = scraper.run()
    
    print(f"Lokaty: {len(result['deposits'])}")
    for d in result['deposits']:
        print(f"  - {d['product_type']}: {d['interest_rate']*100:.1f}%")
```

### Metody pomocnicze (BaseScraper)

| Metoda | Opis | Przykład |
|--------|------|----------|
| `fetch_page(url)` | Pobiera i parsuje stronę | `soup = self.fetch_page(url)` |
| `extract_text(element, selector)` | Ekstrahuje tekst z elementu | `name = self.extract_text(item, '.name')` |
| `extract_number(text)` | Konwertuje tekst na liczbę | `rate = self.extract_number("4,5%")` → `0.045` |

---

## Testowanie

### Test 1: Uruchom scraper standalone

```bash
cd bank-deposit-scraper
source venv/bin/activate
python3 bank_scrapers/nazwa_scraper.py
```

### Test 2: Sprawdź dane

```python
# W Python
from bank_scrapers.nazwa_scraper import NazwaScraper

scraper = NazwaScraper()
result = scraper.run()

for deposit in result['deposits']:
    print(deposit)
```

### Test 3: Debugowanie HTML

```python
# Dodaj do scrapera aby zobaczyć HTML
soup = self.fetch_page(url)
print(soup.prettify())  # Wyświetl cały HTML

# Lub szukaj konkretnych elementów
print(soup.select('.product-card'))
```

---

## Dodanie do systemu

### Krok 1: Zarejestruj scraper

W pliku `bank_scrapers/__init__.py`:

```python
from .nazwa_scraper import NazwaScraper

__all__ = [
    ...
    'NazwaScraper',
]
```

### Krok 2: Dodaj do managera

W pliku `scraper_manager.py`:

```python
from bank_scrapers import NazwaScraper

class ScraperManager:
    BANKS = {
        ...
        'Nazwa Banku': (NazwaScraper, True),  # True = aktywny
    }
```

### Krok 3: Przetestuj z całym systemem

```bash
python3 scraper_manager.py
```

---

## Rozwiązywanie problemów

### Problem: Brak danych

**Przyczyna:** Selektory CSS są nieprawidłowe

**Rozwiązanie:**
```python
# Sprawdź co faktycznie jest na stronie
soup = self.fetch_page(url)
print(soup.find_all('div'))  # Wyświetl wszystkie divy
```

### Problem: Strona zwraca 403/429

**Przyczyna:** Bank blokuje scraper

**Rozwiązanie:**
```python
# Dodaj opóźnienie
import time
time.sleep(2)

# Zmień User-Agent (już jest w BaseScraper)
```

### Problem: Dane ładowane przez JavaScript

**Przyczyna:** HTML nie zawiera danych, są ładowane dynamicznie

**Rozwiązanie:** Użyj Playwright zamiast requests:

```python
from playwright.sync_api import sync_playwright

def scrape_deposits(self) -> list:
    deposits = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            page.goto("https://www.bank.pl/lokaty")
            page.wait_for_selector('.product-card', timeout=10000)
            
            html = page.content()
            soup = BeautifulSoup(html, 'html.parser')
            
            # Parsuj jak zwykle...
            
        finally:
            browser.close()
    
    return deposits
```

### Problem: Różne formaty oprocentowania

**Przyczyna:** Bank używa różnych formatów (4.5%, 4,5, 0.045)

**Rozwiązanie:** Metoda `extract_number()` obsługuje to automatycznie.

---

## Checklist przed wdrożeniem

- [ ] Scraper pobiera dane ze strony
- [ ] Dane są w prawidłowym formacie
- [ ] Obsługa błędów (try/except)
- [ ] Logowanie (self.logger)
- [ ] Test standalone działa
- [ ] Dodany do __init__.py
- [ ] Dodany do scraper_manager.py
- [ ] Test z całym systemem działa

---

## Przydatne narzędzia

- **BeautifulSoup docs:** https://www.crummy.com/software/BeautifulSoup/bs4/doc/
- **CSS Selectors:** https://www.w3schools.com/cssref/selectors_type.asp
- **Playwright docs:** https://playwright.dev/python/
- **DB Browser for SQLite:** https://sqlitebrowser.org/

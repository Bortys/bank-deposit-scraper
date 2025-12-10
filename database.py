"""
Database schema and operations for bank deposit scraping system.
Zarządzanie bazą danych SQLite dla systemu scrapowania depozytów.
"""

import sqlite3
import os
from datetime import datetime
from pathlib import Path
import logging

# Konfiguracja logowania
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DepositDatabase:
    """Manages SQLite database for deposit data."""
    
    def __init__(self, db_path: str = "data/deposits.db"):
        """
        Initialize database connection.
        
        Args:
            db_path: Ścieżka do pliku bazy danych
        """
        self.db_path = db_path
        
        # Utwórz katalog jeśli nie istnieje
        os.makedirs(os.path.dirname(db_path) if os.path.dirname(db_path) else '.', exist_ok=True)
        
        self.init_database()
    
    def init_database(self):
        """Create database tables if they don't exist."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Main deposits table - Tabela lokat
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS deposits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                bank_name TEXT NOT NULL,
                product_type TEXT,
                interest_rate REAL,
                period TEXT,
                conditions TEXT,
                channel TEXT,
                min_amount REAL,
                max_amount REAL,
                currency TEXT DEFAULT 'PLN',
                scraped_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                update_date TIMESTAMP,
                source_url TEXT,
                UNIQUE(bank_name, product_type, period, scraped_date)
            )
        ''')
        
        # Savings accounts table - Tabela kont oszczędnościowych
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS savings_accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                bank_name TEXT NOT NULL,
                product_type TEXT,
                interest_rate REAL,
                interest_rate_50k REAL,
                interest_rate_100k REAL,
                interest_rate_200k REAL,
                period TEXT,
                conditions TEXT,
                channel TEXT,
                ror TEXT,
                max_amount REAL,
                capitalization TEXT,
                currency TEXT DEFAULT 'PLN',
                scraped_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                update_date TIMESTAMP,
                source_url TEXT,
                UNIQUE(bank_name, product_type, period, scraped_date)
            )
        ''')
        
        # Change history table - Historia zmian
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS change_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                bank_name TEXT NOT NULL,
                product_type TEXT,
                field_name TEXT,
                old_value TEXT,
                new_value TEXT,
                change_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                change_type TEXT
            )
        ''')
        
        # Scraping logs table - Logi scrapowania
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scraping_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                bank_name TEXT,
                status TEXT,
                message TEXT,
                records_scraped INTEGER,
                execution_time REAL,
                log_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create indexes for faster queries
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_bank_date ON deposits(bank_name, scraped_date)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_savings_bank_date ON savings_accounts(bank_name, scraped_date)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_changes_date ON change_history(change_date)')
        
        conn.commit()
        conn.close()
        logger.info(f"✓ Baza danych zainicjalizowana: {self.db_path}")
    
    def insert_deposit(self, bank_name: str, product_type: str, interest_rate: float,
                      period: str, conditions: str = None, channel: str = None,
                      min_amount: float = None, max_amount: float = None,
                      source_url: str = None) -> bool:
        """
        Insert deposit record into database.
        
        Returns:
            True jeśli rekord został dodany, False jeśli już istnieje
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO deposits 
                (bank_name, product_type, interest_rate, period, conditions, channel, 
                 min_amount, max_amount, source_url, update_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (bank_name, product_type, interest_rate, period, conditions, channel,
                  min_amount, max_amount, source_url, datetime.now()))
            
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            # Rekord już istnieje dla dzisiejszego dnia
            return False
        finally:
            conn.close()
    
    def insert_savings_account(self, bank_name: str, product_type: str, 
                              interest_rate: float = None,
                              interest_rate_50k: float = None,
                              interest_rate_100k: float = None,
                              interest_rate_200k: float = None,
                              period: str = None, conditions: str = None,
                              channel: str = None, ror: str = None,
                              max_amount: float = None, capitalization: str = None,
                              source_url: str = None) -> bool:
        """Insert savings account record into database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO savings_accounts
                (bank_name, product_type, interest_rate, interest_rate_50k, 
                 interest_rate_100k, interest_rate_200k, period, conditions, channel,
                 ror, max_amount, capitalization, source_url, update_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (bank_name, product_type, interest_rate, interest_rate_50k,
                  interest_rate_100k, interest_rate_200k, period, conditions, channel,
                  ror, max_amount, capitalization, source_url, datetime.now()))
            
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()
    
    def log_scraping(self, bank_name: str, status: str, message: str = "",
                    records_scraped: int = 0, execution_time: float = 0):
        """Log scraping execution."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO scraping_logs 
            (bank_name, status, message, records_scraped, execution_time)
            VALUES (?, ?, ?, ?, ?)
        ''', (bank_name, status, message, records_scraped, execution_time))
        
        conn.commit()
        conn.close()
    
    def get_latest_rates(self, bank_name: str = None, limit: int = 100) -> list:
        """
        Get latest interest rates from database.
        
        Args:
            bank_name: Filtruj po nazwie banku (opcjonalne)
            limit: Maksymalna liczba rekordów
            
        Returns:
            Lista rekordów z bazy danych
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if bank_name:
            cursor.execute('''
                SELECT * FROM deposits 
                WHERE bank_name = ? 
                ORDER BY scraped_date DESC 
                LIMIT ?
            ''', (bank_name, limit))
        else:
            cursor.execute('''
                SELECT * FROM deposits 
                ORDER BY scraped_date DESC 
                LIMIT ?
            ''', (limit,))
        
        results = cursor.fetchall()
        conn.close()
        return results
    
    def get_all_banks(self) -> list:
        """Get list of all banks in database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT DISTINCT bank_name FROM deposits ORDER BY bank_name')
        results = [row[0] for row in cursor.fetchall()]
        
        conn.close()
        return results
    
    def get_rate_history(self, bank_name: str, product_type: str = None) -> list:
        """Get interest rate history for a bank/product."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if product_type:
            cursor.execute('''
                SELECT scraped_date, interest_rate, product_type 
                FROM deposits 
                WHERE bank_name = ? AND product_type = ?
                ORDER BY scraped_date ASC
            ''', (bank_name, product_type))
        else:
            cursor.execute('''
                SELECT scraped_date, interest_rate, product_type 
                FROM deposits 
                WHERE bank_name = ?
                ORDER BY scraped_date ASC
            ''', (bank_name,))
        
        results = cursor.fetchall()
        conn.close()
        return results
    
    def export_to_csv(self, output_file: str = "data/deposits_export.csv"):
        """
        Export all deposits to CSV file.
        
        Args:
            output_file: Ścieżka do pliku wyjściowego
        """
        try:
            import pandas as pd
            
            conn = sqlite3.connect(self.db_path)
            df = pd.read_sql_query("SELECT * FROM deposits ORDER BY scraped_date DESC", conn)
            conn.close()
            
            # Utwórz katalog jeśli nie istnieje
            os.makedirs(os.path.dirname(output_file) if os.path.dirname(output_file) else '.', exist_ok=True)
            
            df.to_csv(output_file, index=False, encoding='utf-8')
            logger.info(f"✓ Dane wyeksportowane do {output_file}")
            return True
        except Exception as e:
            logger.error(f"✗ Błąd eksportu: {e}")
            return False
    
    def get_statistics(self) -> dict:
        """Get database statistics."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        stats = {}
        
        # Liczba rekordów
        cursor.execute('SELECT COUNT(*) FROM deposits')
        stats['total_deposits'] = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM savings_accounts')
        stats['total_savings'] = cursor.fetchone()[0]
        
        # Liczba banków
        cursor.execute('SELECT COUNT(DISTINCT bank_name) FROM deposits')
        stats['unique_banks'] = cursor.fetchone()[0]
        
        # Ostatnia aktualizacja
        cursor.execute('SELECT MAX(scraped_date) FROM deposits')
        stats['last_update'] = cursor.fetchone()[0]
        
        conn.close()
        return stats


# Standalone test
if __name__ == "__main__":
    print("=" * 50)
    print("Test bazy danych")
    print("=" * 50)
    
    db = DepositDatabase()
    
    # Dodaj testowy rekord
    db.insert_deposit(
        bank_name="Test Bank",
        product_type="Lokata Testowa",
        interest_rate=0.05,
        period="12M",
        conditions="Nowy klient",
        channel="Online",
        source_url="https://test.pl"
    )
    
    # Pobierz statystyki
    stats = db.get_statistics()
    print(f"\nStatystyki bazy:")
    print(f"  Lokat: {stats['total_deposits']}")
    print(f"  Kont oszczędnościowych: {stats['total_savings']}")
    print(f"  Banków: {stats['unique_banks']}")
    print(f"  Ostatnia aktualizacja: {stats['last_update']}")
    
    print("\n✓ Test zakończony pomyślnie!")

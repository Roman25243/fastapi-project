import os
import psycopg2
from storage import ScriptStorage


class PostgresStorage(ScriptStorage):
    def __init__(self):
        self.db_params = {
            'host': os.getenv('DB_HOST', 'localhost'),
            'port': os.getenv('DB_PORT', '5432'),
            'database': os.getenv('DB_NAME', 'telegram_bot'),
            'user': os.getenv('DB_USER', 'postgres'),
            'password': os.getenv('DB_PASSWORD', 'postgres')
        }
    
    def _get_connection(self):
        """Створення підключення до бази даних"""
        return psycopg2.connect(**self.db_params)
    
    def get_all(self):
        """Отримання всіх назв скриптів"""
        conn = None
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute("SELECT name FROM scripts ORDER BY name")
            scripts = [row[0] for row in cursor.fetchall()]
            
            cursor.close()
            return scripts
        
        except Exception as e:
            print(f"Помилка при отриманні списку скриптів: {e}")
            return []
        finally:
            if conn:
                conn.close()
    
    def get_by_name(self, name: str):
        """Отримання тексту скрипту за назвою"""
        conn = None
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute("SELECT text FROM scripts WHERE name = %s", (name,))
            result = cursor.fetchone()
            
            cursor.close()
            return result[0] if result else None
        
        except Exception as e:
            print(f"Помилка при отриманні скрипту: {e}")
            return None
        finally:
            if conn:
                conn.close()

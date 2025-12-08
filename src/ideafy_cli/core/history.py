import sqlite3
import os
from datetime import datetime
from pathlib import Path

DB_PATH = os.path.expanduser("~/.ideafy_cli/history.db")

class HistoryManager:
    def __init__(self):
        self._ensure_db()
    
    def _ensure_db(self):
        """Create database and tables if they don't exist."""
        db_dir = os.path.dirname(DB_PATH)
        os.makedirs(db_dir, exist_ok=True)
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # History table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pattern TEXT NOT NULL,
                input_preview TEXT,
                strategy TEXT,
                model TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                success BOOLEAN DEFAULT 1
            )
        ''')
        
        # Favorites table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS favorites (
                pattern TEXT PRIMARY KEY,
                added_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_history(self, pattern, input_text="", strategy=None, model="gemini-pro-latest", success=True):
        """Add an entry to history."""
        # Truncate input_text to 100 chars for preview
        input_preview = input_text[:100] + "..." if len(input_text) > 100 else input_text
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO history (pattern, input_preview, strategy, model, success)
            VALUES (?, ?, ?, ?, ?)
        ''', (pattern, input_preview, strategy, model, success))
        conn.commit()
        conn.close()
    
    def get_history(self, limit=20):
        """Get recent history entries."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, pattern, input_preview, strategy, model, timestamp, success
            FROM history
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (limit,))
        results = cursor.fetchall()
        conn.close()
        return results
    
    def get_quick_command(self, index):
        """Get the nth most recent command (1-indexed)."""
        history = self.get_history(limit=index)
        if len(history) >= index:
            return history[index - 1]
        return None
    
    def add_favorite(self, pattern):
        """Add a pattern to favorites."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO favorites (pattern) VALUES (?)', (pattern,))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            # Already exists
            return False
        finally:
            conn.close()
    
    def remove_favorite(self, pattern):
        """Remove a pattern from favorites."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM favorites WHERE pattern = ?', (pattern,))
        deleted = cursor.rowcount > 0
        conn.commit()
        conn.close()
        return deleted
    
    def get_favorites(self):
        """Get all favorite patterns."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT pattern, added_at FROM favorites ORDER BY added_at DESC')
        results = cursor.fetchall()
        conn.close()
        return results
    
    def is_favorite(self, pattern):
        """Check if a pattern is favorited."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT 1 FROM favorites WHERE pattern = ? LIMIT 1', (pattern,))
        result = cursor.fetchone()
        conn.close()
        return result is not None
    
    def get_statistics(self):
        """Get usage statistics."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Most used patterns
        cursor.execute('''
            SELECT pattern, COUNT(*) as count
            FROM history
            WHERE success = 1
            GROUP BY pattern
            ORDER BY count DESC
            LIMIT 10
        ''')
        most_used = cursor.fetchall()
        
        # Total executions
        cursor.execute('SELECT COUNT(*) FROM history')
        total_count = cursor.fetchone()[0]
        
        # Success rate
        cursor.execute('SELECT AVG(success) * 100 FROM history')
        success_rate = cursor.fetchone()[0] or 0
        
        conn.close()
        
        return {
            'most_used': most_used,
            'total_executions': total_count,
            'success_rate': round(success_rate, 1)
        }

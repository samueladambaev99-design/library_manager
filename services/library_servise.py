from db.connection import get_connection

class Libraryservice:
    @staticmethod
    def add_book(title, genre, author):
        conn = get_connection()
        cur = conn.cursor()
        cursor.execute("INSERT INTO books (title, genre, author) VALUES (?, ?, ?)", (title, genre, author))
        conn.commit()

    @staticmethod
    def list_books():
         conn = get_connection()
         cur = conn.cursor()
         cur.execute("SELECT * FROM books")
         books = cur.fetchall()

    @staticmethod
    def borrow_book(book_id, reader_id = None):
         conn = get_connection()
         cur = conn.cursor()
         cur.execute("UPDATE books is_borrowed = 1 WHERE id = ?", (book_id, reader_id))
         conn.commit()

    @staticmethod
    def return_book(book_id, reader_id = None):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE books is_borrowed = 0 WHERE id = ?", (book_id, reader_id))
        conn.commit()

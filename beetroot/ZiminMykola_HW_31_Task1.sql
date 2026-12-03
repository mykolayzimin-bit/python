-- Task 1

-- 1. Create a new table
CREATE TABLE books_list (
  book_id INTEGER PRIMARY KEY,
  author_name TEXT,
  book_title TEXT,
  release_date TEXT,
  qty INTEGER
);

-- 2. Rename the table
ALTER TABLE books_list RENAME TO books;

-- 3. Add a new column
ALTER TABLE books ADD COLUMN rating REAL;

-- 4. Insert a couple of rows
INSERT INTO books (book_id, author_name, book_title, release_date, qty, rating) 
VALUES (1, 'George Orwell', '1984', '1949-06-08', 12, 8.8);

INSERT INTO books (book_id, author_name, book_title, release_date, qty, rating) 
VALUES (2, 'Frank Herbert', 'Dune', '1965-08-01', 7, 8.7);

-- 5. Update one of the inserted rows
UPDATE books SET rating = 9.2 WHERE book_title = '1984';

-- 6. Delete a row
DELETE FROM books WHERE book_title = 'Dune';
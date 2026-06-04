CREATE TABLE IF NOT EXISTS major (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    semester INTEGER NOT NULL,
    major TEXT NOT NULL,
    difficulty INTEGER NOT NULL,
    satisfaction INTEGER NOT NULL,
    advice TEXT
);



import sqlite3
# connect to database
conn = sqlite3.connect("mydb.db")
if conn:
    print("connected")
# create a cursor
cursor = conn.cursor()
# define an sql stmt

SQL_SEL = """SELECT * FROM books"""

mybooks = [("Way of Kings", "Brandon Sanderson"),
           ("Will of the Many", "James Islington"),
           ("Demon in White", "Christopher Ruocchio"),
           ("Jade War", "Fonda Lee")]
SQL = """INSERT INTO books values(?,?)"""
cursor.executemany(SQL, mybooks)

print(f"Inserted {cursor.rowcount} rows")


# execute the stmt
conn.commit()
# close cursor
cursor.close()
# close connection
conn.close()
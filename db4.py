import sqlite3
# connect to database
conn = sqlite3.connect("mydb.db")
if conn:
    print("connected")
# create a cursor
cursor = conn.cursor()
# define an sql stmt

SQL = """SELECT * FROM books"""


# execute the stmt
cursor.execute(SQL)
print(cursor.fetchone())
print(cursor.fetchmany(2))
print(cursor.fetchall())

for title, auth in cursor.execute(SQL):
    print(f"{title} is written by {auth}")
# close cursor
cursor.close()
# close connection
conn.close()
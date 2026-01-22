import sqlite3
# connect to database
conn = sqlite3.connect("mydb.db")
if conn:
    print("connected")
# create a cursor
cursor = conn.cursor()
# define an sql stmt

SQL = """DELETE FROM books where author = "James Islington" """
print("Deleeted")
# execute the stmt
cursor.execute(SQL)
# close cursor
conn.commit()
cursor.close()
# close connection
conn.close()
import sqlite3
# connect to database
conn = sqlite3.connect("mydb.db")
if conn:
    print("connected")
# create a cursor
cursor = conn.cursor()
# define an sql stmt

SQL = """UPDATE books set title = "Jade Legacy" 
WHERE author = "Fonda Lee" """
print("Updated")
# execute the stmt
cursor.execute(SQL)
# close cursor
conn.commit()
cursor.close()
# close connection
conn.close()
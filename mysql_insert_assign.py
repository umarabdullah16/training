import mysql.connector


config = {"user":'mongouhd_evernorth', "database":'mongouhd_evernorth', 
                              "password":'U*dgQkKRuEHe', "host":'cp-15.webhostbox.net', "port":'3306',
                              "ssl_disabled":True, "use_pure":True }

cnx = mysql.connector.MySQLConnection(**config)

if cnx:
    print("connected")
else:
    print("not Connected")


cursor = cnx.cursor()

SQL_SEL = """SELECT * FROM books"""

mybooks = [("Way of Kings", "Brandon Sanderson"),
           ("Will of the Many", "James Islington"),
           ("Demon in White", "Christopher Ruocchio"),
           ("Jade War", "Fonda Lee")]
SQL = """INSERT INTO umar_books(title, author) values(%s,%s)"""
cursor.executemany(SQL, mybooks)

print(f"Inserted {cursor.rowcount} rows")

cnx.commit()
cursor.close()
cnx.close()


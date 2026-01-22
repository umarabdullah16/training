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

SQL_SEL = """SELECT * FROM umar_books"""

mybooks = [("Way of Kings", "Brandon Sanderson"),
           ("Will of the Many", "James Islington"),
           ("Demon in White", "Christopher Ruocchio"),
           ("Jade War", "Fonda Lee")]
SQL = """INSERT INTO umar_books(title, author) values(%s,%s)"""

cursor.execute(SQL_SEL)
rows = cursor.fetchall()

for title, auth in rows:
    print(f"{title} by {auth}")




cursor.close()
cnx.close()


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

SQL = "CREATE TABLE umar_books(title VARCHAR(50), author VARCHAR(50))"
cursor.execute(SQL)

cnx.commit()
cursor.close()
cnx.close()


import mysql.connector
print("shubham")

 
dataBase = mysql.connector.connect(
  host ="localhost",
  user ="root",
  passwd ="Mysql@123"
 
)

db_courser=dataBase.courser()
db_courser.execute("create database shubham")
print("database created")
print(dataBase)
 
from mysql.connector import MySQLConnection

mysql = MySQLConnection(user='test',password='pass', host='localhost', port=8001)

cursor = mysql.cursor()

def 

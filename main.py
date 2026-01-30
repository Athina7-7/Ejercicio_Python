import mysql.connector


conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="ejercicio_Python"
)

""" puente para python y sql """
cursor = conexion.cursor()

nombre = input("Ingrese su nombre ")

sql = "INSERT INTO usuarios (nombre) VALUES (%s)"

cursor.execute(sql, (nombre,))

""" Guarda cambios """
conexion.commit()

print("El nombre fue guardaddo correctamnete")

cursor.close()
conexion.close()
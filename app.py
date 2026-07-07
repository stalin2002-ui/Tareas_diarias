from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)
app.json.ensure_ascii = False

# Conexión a PostgreSQL
def obtener_conexion():
    return psycopg2.connect(
        host="localhost",
        database="Tareas_diarias",
        user="postgres",
        password="12345"
    )

# Ruta principal
@app.route("/")
def inicio():
    return jsonify({
        "mensaje": "Bienvenidos a la API de tareas diarias. Visita /lunes, /martes, /miercoles o /jueves."
    })

# Ruta Lunes
@app.route("/lunes")
def lunes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM lunes")
    datos = cursor.fetchall()
    cursor.close()
    conexion.close()

    return jsonify([
        {"id": fila[0], "actividad": fila[1]}
        for fila in datos
    ])

# Ruta Martes
@app.route("/martes")
def martes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM martes")
    datos = cursor.fetchall()
    cursor.close()
    conexion.close()

    return jsonify([
        {"id": fila[0], "actividad": fila[1]}
        for fila in datos
    ])

# Ruta Miércoles
@app.route("/miercoles")
def miercoles():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM miercoles")
    datos = cursor.fetchall()
    cursor.close()
    conexion.close()

    return jsonify([
        {"id": fila[0], "actividad": fila[1]}
        for fila in datos
    ])

# Ruta Jueves
@app.route("/jueves")
def jueves():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM jueves")
    datos = cursor.fetchall()
    cursor.close()
    conexion.close()

    return jsonify([
        {
            "id": fila[0],
            "actividad": fila[1],
            "observacion": fila[2]
        }
        for fila in datos
    ])

# Ejecutar aplicación
if __name__ == "__main__":
    app.run(debug=True)

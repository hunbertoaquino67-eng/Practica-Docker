from flask import Flask, render_template
import mysql.connector
import time

app = Flask(__name__)

def conectar():
    while True:
        try:
            conexion = mysql.connector.connect(
                host="db",
                user="root",
                password="123456",
                database="dockerdb"
            )
            return conexion
        except:
            print("Esperando MySQL...")
            time.sleep(5)

@app.route("/")
def home():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS visitas (
            id INT AUTO_INCREMENT PRIMARY KEY
        )
    """)

    cursor.execute("INSERT INTO visitas VALUES (NULL)")
    conexion.commit()

    cursor.execute("SELECT COUNT(*) FROM visitas")
    total = cursor.fetchone()[0]

    cursor.close()
    conexion.close()

    return render_template("index.html", total=total)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
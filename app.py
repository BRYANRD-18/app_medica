from flask import Flask
from flask_mysqldb import MySQL
from flask import render_template
from flask import request
from flask import flash
import re
from flask import redirect
from flask import url_for

app = Flask(__name__)
app.secret_key = "dummy_key"
mysql = MySQL(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route("/agregar_paciente", methods=["GET", "POST"])
def agregar_paciente():
     
     if request.method == "POST":
        nombre = request.form['nombre'].strip()
        numero = request.form['numero'].strip()
        correo = request.form['correo'].strip()
        direccion = request.form['direccion'].strip()
        sangre = request.form['sangre'].strip()
        cedula = request.form['cedula'].strip()
        fecha_registro = request.form['fecha_registro'].strip()

        if not re.fullmatch(r"\d{11,13}", cedula):
            flash("La cédula debe tener solo números (11–13 dígitos).", "danger")
            return redirect(url_for("agregar_cliente"))
        if numero and not re.fullmatch(r"\d{10,12}", numero):
            flash("El teléfono debe tener solo números (10–12 dígitos).", "danger")
            return redirect(url_for("agregar_paciente"))
        
        try:
            cur = mysql.connection.cursor()
            cur.execute("""
                INSERT INTO pacientes (nombre, numero, correo, direccion, sangre, cedula, fecha_registro)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (nombre, numero, correo, direccion, sangre, cedula, fecha_registro))
            mysql.connection.commit()
            cur.close()

            flash("Paciente agregado exitosamente ✅", "success")
            return redirect(url_for("index"))
        except Exception as e:
            if "Duplicate entry" in str(e):
                flash("Ya existe un paciente con esa cédula ❌", "danger")
            else:
                flash("Ocurrió un error al paciente el cliente.", "danger")
            return redirect(url_for("agregar_paciente"))

     return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
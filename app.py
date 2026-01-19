# -------------------------------------------------------------------------
# Evaluación Unidad 3 - Programación Web
# -------------------------------------------------------------------------
# Nombre del Alumno: Sebastián Barra Vergara
# Asignatura: Programación Web
# Carrera: Técnico en Informática
# --- Iplacex ---
# Fecha: 19 de Enero del 2026
# -------------------------------------------------------------------------
# Descripción del Archivo:
# Este archivo 'app.py' actúa como el controlador principal de la aplicación.
# Su función es recibir las solicitudes desde el navegador (GET/POST),
# y procesar la lógica matemática (cálculo de promedios y longitud de texto)
# y devolver las plantillas HTML correspondientes con los resultados.
# ------------------------------------------------------------------------

from flask import Flask, render_template, request

# Creamos el objeto de la aplicación Flask
app = Flask(__name__)

# --- PAGINA DE INICIO ---
# la ruta principal del sitio
@app.route('/')
def inicio():
    # Retornamos la plantilla visual del menú
    return render_template('index.html')

# EJERCICIO 1: NOTAS Y ASISTENCIA
# Creamos la función para el cálculo de notas
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    
    # Definimos variables para guardar datos temporales (inicialización)
    mensaje = None    # Guarda el estado final (Aprobado/Reprobado)
    promedio = 0.0    # Guarda el promedio calculado
    
    # Verificamos si el método de envío es POST (cuando presionan el botón)
    if request.method == 'POST':
        
        # Iniciamos la captura de datos del formulario
        try:
            nota1 = float(request.form['nota1']) # Recibe la nota 1 del formulario
            nota2 = float(request.form['nota2']) # Recibe la nota 2 del formulario
            nota3 = float(request.form['nota3']) # Recibe la nota 3 del formulario
            asistencia = float(request.form['asistencia']) # Recibe el porcentaje de asistencia

            # Calculamos el promedio de las tres notas
            promedio = (nota1 + nota2 + nota3) / 3 

            # Regla: Promedio >= 40 Y Asistencia >= 75
            if promedio >= 40 and asistencia >= 75:
                mensaje = "APROBADO" # Si cumple ambas, aprueba
            else:
                mensaje = "REPROBADO" # Si no, reprueba
            
            # Retornamos la vista con los datos calculados
            return render_template('ejercicio1.html', 
                                   resultado=mensaje, 
                                   promedio=promedio, 
                                   calculado=True)

        except ValueError:
            # En caso de error en los datos, manejamos la excepción
            return render_template('ejercicio1.html', calculado=False)
    
    # Si es GET (primera carga), mostramos el formulario vacío
    return render_template('ejercicio1.html', calculado=False)

# --- EJERCICIO 2: NOMBRES ---
# Creamos la función para comparar nombres
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    
    # Verificamos si el usuario envió datos (POST)
    if request.method == 'POST':
        
        # Definimos las variables para guardar los nombres ingresados
        nombre1 = request.form['nombre1'] # Recibe el primer nombre
        nombre2 = request.form['nombre2'] # Recibe el segundo nombre
        nombre3 = request.form['nombre3'] # Recibe el tercer nombre
        
        # Guardamos los nombres en una lista para procesarlos
        lista_nombres = [nombre1, nombre2, nombre3] 
        
        # Buscamos el nombre con mayor longitud (MAX)
        nombre_mas_largo = max(lista_nombres, key=len) 
        
        # Calculamos la cantidad de caracteres de ese nombre
        cantidad_letras = len(nombre_mas_largo) 
        
        # Retornamos los resultados a la vista
        return render_template('ejercicio2.html', 
                               nombre=nombre_mas_largo, 
                               longitud=cantidad_letras, 
                               calculado=True)
        
    # Cargamos la vista por defecto
    return render_template('ejercicio2.html', calculado=False)

# Iniciamos la ejecución de la app
if __name__ == '__main__':
    app.run(debug=True)
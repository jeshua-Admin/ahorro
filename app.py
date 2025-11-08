from flask import Flask, render_template  # Importa la clase Flask y la función render_template desde el paquete flask

app = Flask(__name__)  # Crea la aplicación Flask; __name__ ayuda a localizar recursos y plantillas

# Datos de ejemplo para las películas:
# Diccionario donde cada clave es una categoría y su valor es una lista de diccionarios (películas)
peliculas = {
    'gastos': [
        {'titulo': 'Control de gastos',
         'sinopsis': 'El control de gastos consiste en registrar y analizar como usamos nuestro dinero.Nos ayuda a saber en lo estamos gastando y c omo podemos ahorra mas. Ah'},
        {'titulo':'importancia',
         'sipnosis':'Ahorrar es fundamental para alcanzar metas,enferntar emergencias y tener estabilidad financiera en el futuro.'},
        {'titulo': 'Habitos de ahorro',
         'sinopsis': '-has un presupuesto mensual -Anota todos tus gastos diarios -evita compras impulsivas -Ahorra una partre fija de tus ingresos -Establece metas de ahorro a corto y largo plazo'},
    ],
}

@app.route('/')  # Define la ruta raíz (http://localhost:5000/)
def index():
    return render_template('index.html')  # Renderiza la plantilla templates/index.html para la página principal

@app.route('/gastos')  # Define la ruta /infantil
def infantil():
    # Pasa la lista de películas de la categoría 'infantil' a la plantilla infantil.html
    return render_template('gastos.html', peliculas=peliculas['gastos'])

if __name__ == '__main__':  # Comprueba si se ejecuta este archivo directamente (no importado)
    app.run(debug=True)  # Inicia el servidor de desarrollo con recarga automática y modo debug activado
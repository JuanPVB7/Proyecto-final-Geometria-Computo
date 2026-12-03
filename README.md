# Atlas de cónicas del equipo 1

Héctor Damian Cuesta Lora, Juan Pablo Baldovinos, Jose Marti Sanchez Jimenez y Gael Alejandro Bonifacio Moran · Taller de Cómputo y Geometría Analítica.

El sitio estudia la elipse $7x^2-6\sqrt{3}\,xy+13y^2-16=0$. Incluye los cálculos simbólicos, las funciones y sus pruebas, las comprobaciones geométricas, un modelo interactivo en tres dimensiones y la simulación del área.

## Abrir en RStudio

Abre `Conicas_Equipo1.Rproj` y usa el entorno de Python configurado para Quarto en tu computadora. Requiere Jupyter, NumPy, SymPy, Matplotlib y Plotly. Con todos los archivos fuente en la misma carpeta, selecciona **Build → Render Website**. Desde la terminal del proyecto también puedes ejecutar `quarto render`. Abre `docs/index.html`.

El orden de ejecución está en `_quarto.yml`. Visualización genera las figuras antes de que Inicio las muestre. Monte Carlo guarda sus resultados antes de que Conclusiones los lea.

## Archivos

- `funciones.py` y `datos.py` contienen las operaciones y los datos comunes.
- `analisis.qmd` presenta las pruebas, la rotación y los elementos de la cónica.
- `visualizacion.qmd` contiene las comprobaciones en el plano y la intersección en 3D.
- `simulacion.qmd` genera la estimación de área y la gráfica de convergencia.
- `index.qmd` y `conclusiones.qmd` reúnen los resultados, las referencias y la declaración sobre IA.
- `docs/` contiene el sitio para GitHub Pages. Las gráficas y los resultados se generan al ejecutar el proyecto.


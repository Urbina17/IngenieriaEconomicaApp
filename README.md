# IngEconomicaApp

Aplicación de Ingeniería Económica - Python (CustomTkinter)
Versión: prototipo

## Descripción
Aplicación de escritorio en Python que permite calcular múltiples conceptos de ingeniería económica:
- Interés simple
- Interés compuesto
- Valor presente
- Valor futuro
- Anualidades
- Conversión tasa nominal/efectiva
- Gradientes aritméticos y geométricos (funciones)
- Flujos de efectivo y TIR (IRR)
- (Plantilla para añadir más módulos)

La aplicación es **una sola ventana** con un panel lateral para seleccionar el tema; el contenido cambia según la selección.

## Requisitos
- Python 3.8+
- customtkinter
- pandas
- numpy
- matplotlib (opcional)
Puedes instalarlos con:
```
pip install customtkinter pandas numpy matplotlib
```

## Estructura
- main.py -> app principal (interfaz)
- calculations/ -> módulos de cálculo por tema
- ui_components/ -> widgets reutilizables
- requirements.txt
- README.md

## Uso
Ejecutar:
```
python main.py
```

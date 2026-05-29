# MiModuloBiofisica

Biblioteca en Python para análisis matemático aplicado a biofísica y cinética enzimática.
El módulo integra herramientas de cálculo simbólico y ajuste no lineal para facilitar el procesamiento y análisis de modelos matemáticos utilizados en ciencias biomédicas, bioingeniería y biofísica.

---

## Descripción General

`MiModuloBiofisica.py` proporciona dos funcionalidades principales:

1. **Derivación simbólica de ecuaciones matemáticas** mediante álgebra computacional.
2. **Ajuste de curvas de Michaelis-Menten** a datos experimentales utilizando regresión no lineal por mínimos cuadrados.

El diseño del módulo prioriza:

* Reproducibilidad computacional
* Interpretabilidad matemática
* Compatibilidad con flujos de trabajo científicos
* Facilidad de integración en proyectos académicos y de investigación

---

## Dependencias

El módulo requiere las siguientes bibliotecas:

* `sympy`
* `numpy`
* `scipy`

Instalación:

```bash
pip install sympy numpy scipy
```

---

## Instalación e Importación

Clone o copie el archivo `MiModuloBiofisica.py` dentro de su proyecto y utilice:

```python
from MiModuloBiofisica import derivar, ajustar_michaelis
```

---

# Arquitectura del Módulo

```text
MiModuloBiofisica.py
│
├── derivar()
│
├── _michaelis_menten()
│
└── ajustar_michaelis()
```

---

# API Reference

## 1. Derivación Simbólica

### Función

```python
derivar(ecuacion: str, variable: str = "x", orden: int = 1)
```

### Descripción

Calcula derivadas simbólicas de ecuaciones matemáticas utilizando operaciones de álgebra computacional.

### Parámetros

| Parámetro  | Tipo  | Descripción                           |
| ---------- | ----- | ------------------------------------- |
| `ecuacion` | `str` | Expresión matemática en formato texto |
| `variable` | `str` | Variable respecto a la cual se deriva |
| `orden`    | `int` | Orden de derivación                   |

### Operadores soportados

```text
+   -   *   /   **
sin   cos   exp   log   sqrt
```

### Retorno

La función retorna un diccionario con:

| Clave       | Descripción            |
| ----------- | ---------------------- |
| `original`  | Expresión original     |
| `derivada`  | Objeto simbólico SymPy |
| `expresion` | Representación textual |
| `latex`     | Formato LaTeX          |

### Ejemplo

```python
resultado = derivar(
    ecuacion="x**3 + 2*x - 1",
    variable="x",
    orden=1
)

print(resultado["expresion"])
```

Salida:

```text
3*x**2 + 2
```

---

## 2. Ajuste de Michaelis-Menten

### Modelo Matemático

La ecuación utilizada corresponde al modelo clásico de cinética enzimática:

[
v=\frac{V_{max}[S]}{K_m+[S]}
]

Donde:

* (V_{max}): velocidad máxima
* (K_m): constante de Michaelis
* ([S]): concentración de sustrato

### Función

```python
ajustar_michaelis(concentraciones, velocidades)
```

### Parámetros

| Parámetro         | Tipo       | Descripción                    |
| ----------------- | ---------- | ------------------------------ |
| `concentraciones` | array-like | Concentraciones experimentales |
| `velocidades`     | array-like | Velocidades observadas         |

### Valores Retornados

| Variable     | Significado                  |
| ------------ | ---------------------------- |
| `Vmax`       | Velocidad máxima ajustada    |
| `Km`         | Constante de Michaelis       |
| `Vmax_error` | Error estándar de Vmax       |
| `Km_error`   | Error estándar de Km         |
| `R2`         | Bondad de ajuste             |
| `S_curva`    | Valores X para visualización |
| `v_curva`    | Valores Y para visualización |

---

## Ejemplo de Uso

```python
S = [1,2,4,6,8,10]
v = [0.5,1.2,2.0,2.5,2.8,3.0]

resultado = ajustar_michaelis(S, v)

print("Vmax:", resultado["Vmax"])
print("Km:", resultado["Km"])
print("R²:", resultado["R2"])
```

---

## Visualización Recomendada

```python
import matplotlib.pyplot as plt

plt.scatter(S, v)

plt.plot(
    resultado["S_curva"],
    resultado["v_curva"]
)

plt.xlabel("Concentración de sustrato")
plt.ylabel("Velocidad de reacción")

plt.show()
```

---

# Aplicaciones Científicas

Este módulo puede emplearse en:

* Biofísica cuantitativa
* Cinética enzimática
* Bioingeniería
* Ingeniería biomédica
* Procesamiento de datos experimentales
* Modelado matemático aplicado

---

# Consideraciones Metodológicas

* El ajuste utiliza optimización no lineal mediante mínimos cuadrados.
* Los errores reportados corresponden a errores estándar derivados de la matriz de covarianza.
* El coeficiente (R^2) se utiliza como métrica básica de calidad del ajuste.

---

# Licencia

Proyecto orientado a fines académicos, educativos y de investigación.
Se permite modificación y reutilización manteniendo la atribución correspondiente.

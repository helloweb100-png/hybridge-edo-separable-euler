# Hybridge · Ecuación diferencial separable y método de Euler

**Alumno:** Alonso Irazoqui Placencia  
**Escuela:** Hybridge  
**Lenguaje:** Python 3

---

## 1. El problema

Se eligió la siguiente **ecuación diferencial separable** con condición inicial:

$$
\frac{dy}{dt} = t\,y, \qquad y(0) = 1
$$

La tarea tiene tres partes:

1. Resolverla **analíticamente** con el método de **separación de variables** para obtener la solución exacta.
2. Aproximar la solución con el **método de Euler** en el intervalo $t \in [0, 1]$ con un paso $h = 0.2$.
3. Comparar ambos resultados.

Es separable porque el lado derecho es el producto de una función de $t$ por una función de $y$:
$f(t, y) = g(t)\,h(y)$ con $g(t) = t$ y $h(y) = y$.

---

## 2. Solución analítica (separación de variables)

Se pasan todas las $y$ de un lado y todas las $t$ del otro:

$$
\frac{dy}{y} = t\,dt
$$

Se integran ambos lados:

$$
\int \frac{dy}{y} = \int t\,dt \quad\Longrightarrow\quad \ln|y| = \frac{t^2}{2} + C
$$

Se despeja $y$ aplicando la exponencial:

$$
y(t) = K\,e^{t^2/2}, \qquad K = \pm e^{C}
$$

Con la condición inicial $y(0) = 1$: $\;1 = K\,e^{0} \Rightarrow K = 1$.

**Solución exacta:**

$$
\boxed{\,y(t) = e^{t^2/2}\,}
$$

---

## 3. Método de Euler

El método de Euler avanza a partir de la condición inicial usando la pendiente de la recta tangente en cada punto:

$$
y_{n+1} = y_n + h\,f(t_n, y_n), \qquad t_{n+1} = t_n + h
$$

Para este problema $f(t, y) = t\,y$ y $h = 0.2$, así que en $[0, 1]$ se dan $5$ pasos:

| Paso | Cálculo | Resultado |
|:---:|:---|:---:|
| $y_1$ | $1 + 0.2\,(0.0 \cdot 1)$ | $1.000000$ |
| $y_2$ | $1 + 0.2\,(0.2 \cdot 1)$ | $1.040000$ |
| $y_3$ | $1.04 + 0.2\,(0.4 \cdot 1.04)$ | $1.123200$ |
| $y_4$ | $1.1232 + 0.2\,(0.6 \cdot 1.1232)$ | $1.257984$ |
| $y_5$ | $1.257984 + 0.2\,(0.8 \cdot 1.257984)$ | $1.459261$ |

---

## 4. Resultados: Euler vs. solución exacta

| $n$ | $t_n$ | Euler $y_n$ | Exacta $y(t_n)$ | Error absoluto | Error relativo |
|:---:|:---:|---:|---:|---:|---:|
| 0 | 0.0 | 1.000000 | 1.000000 | 0.000000 | 0.0000 % |
| 1 | 0.2 | 1.000000 | 1.020201 | 0.020201 | 1.9801 % |
| 2 | 0.4 | 1.040000 | 1.083287 | 0.043287 | 3.9959 % |
| 3 | 0.6 | 1.123200 | 1.197217 | 0.074017 | 6.1824 % |
| 4 | 0.8 | 1.257984 | 1.377128 | 0.119144 | 8.6516 % |
| 5 | 1.0 | 1.459261 | 1.648721 | 0.189460 | 11.4913 % |

![Gráfica: solución exacta vs. método de Euler](grafica_euler_vs_exacta.png)

### Conclusiones

- En $t = 1$ el método de Euler da $1.459261$ y el valor exacto es $e^{0.5} \approx 1.648721$: un error de $0.189460$ (≈ 11.5 %).
- El error **crece en cada paso** porque Euler arrastra el error de los pasos anteriores.
- Euler **se queda por debajo** de la curva real: la solución $e^{t^2/2}$ es convexa (curva hacia arriba), y la recta tangente que usa Euler siempre queda debajo de ella.
- Euler es un método de primer orden: si se reduce el paso $h$, el error disminuye aproximadamente en la misma proporción.

---

## 5. Cómo ejecutar el código

```bash
python ecuacion_separable_euler.py
```

El programa solo necesita Python 3 (usa la biblioteca estándar `math`). Imprime en consola:

1. El desarrollo de la solución analítica.
2. Cada paso del método de Euler.
3. La tabla comparativa con los errores.

Si además tienes **matplotlib**, guarda la gráfica `grafica_euler_vs_exacta.png`:

```bash
pip install -r requirements.txt
python ecuacion_separable_euler.py
```

## 6. Archivos del repositorio

| Archivo | Contenido |
|:---|:---|
| `ecuacion_separable_euler.py` | Código: solución exacta, método de Euler, tabla y gráfica |
| `grafica_euler_vs_exacta.png` | Gráfica generada por el programa |
| `requirements.txt` | Dependencia opcional (matplotlib) para la gráfica |

---

*Trabajo realizado por **Alonso Irazoqui Placencia** para **Hybridge**.*

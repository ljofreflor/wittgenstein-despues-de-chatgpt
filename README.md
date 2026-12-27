# Wittgenstein después de LLM

[Leer la serie en GitHub Pages](https://ljofreflor.github.io/wittgenstein-despues-de-chatgpt/) · [Ir al día 5](https://ljofreflor.github.io/wittgenstein-despues-de-chatgpt/dia-05/)

Lectura del Tractatus, proposición por proposición. Ensayos, Bertrand Russell, estudios sobre modelos de lenguaje y formalizaciones en Lean 4.

**Para empezar** · [La geometría de la verdad](entradas/05.md) plantea una pregunta con una boleta de supermercado. ¿Qué podemos averiguar acerca de lo que queda en el refrigerador si solo nos dejan leer lo que se compró?

Cada entrega se puede leer de corrido hasta las referencias. Después vienen las fuentes enlazadas y un taller con el código completo, sus supuestos y el límite de la demostración.

| Día | § | Entrada | Qué comprueba Lean |
|---:|---|---|---|
| 1 | 1 | [El mundo y el acta](entradas/01.md) | [Igualdad por coincidencia punto a punto](Tractatus/Dia01.lean) |
| 2 | 1.1 | [El inventario](entradas/02.md) | [Dos escenas con los mismos objetos](Tractatus/Dia02.lean) |
| 3 | 1.11 | [Los presentes](entradas/03.md) | [Registro total y dato omitido](Tractatus/Dia03.lean) |
| 4 | 1.12 | [La ausencia](entradas/04.md) | [Desconocido y falso](Tractatus/Dia04.lean) |
| 5 | 1.13 | [La geometría de la verdad](entradas/05.md) | [Identificabilidad y contraejemplo de la boleta](Tractatus/Dia05.lean) |
| 6 | 1.2 | [El pésame](entradas/06.md) | [Descomposición de una conjunción](Tractatus/Dia06.lean) |
| 7 | 1.21 | [¿Y Francia?](entradas/07.md) | [Cambio local y restricción](Tractatus/Dia07.lean) |
| 8 | 2 | [El pronóstico](entradas/08.md) | [Existencia y negación](Tractatus/Dia08.lean) |
| 9 | 2.01 | [El libro de los deudores](entradas/09.md) | [Relación inversa y simetría](Tractatus/Dia09.lean) |
| 10 | 2.011 | [Alicia y el Rey Blanco](entradas/10.md) | [Posibilidad y alcance de la negación](Tractatus/Dia10.lean) |

**Procedencia.** El día 5 conserva el último borrador de la conversación en texto plano. Los demás ensayos son reconstrucciones editoriales a partir de los temas y ejemplos de las entregas anteriores. Las traducciones son de trabajo. Las escenas humorísticas son literarias. Ningún estado del repositorio acredita que un texto haya aparecido en LinkedIn.

## Qué quiere decir «comprobado»

En el [día 1](entradas/01.md) elegimos representar un mundo por sus respuestas a todas las preguntas elementales. En el [día 5](entradas/05.md) estudiamos qué ocurre si solo podemos ver parte de ese registro. Una igualdad de observaciones y una igualdad de mundos tienen requisitos distintos. La segunda implica la primera para cualquier función de observación. La recíproca exige que esa función distinga los mundos.

Lean comprueba consecuencias de las definiciones escritas. La lectura de Wittgenstein, la elección de un modelo y la fidelidad a los artículos citados requieren revisión humana. Una prueba sobre un ejemplo tampoco certifica el rendimiento de un LLM.

## Publicación

Cada entrada tiene un enlace estable como `dia-05/`. Al integrar cambios en `main`, GitHub Actions comprueba las entradas, ejecuta las pruebas y audita los teoremas. Si todo pasa, genera y publica el sitio en GitHub Pages. Las demás ramas y las propuestas de cambio se verifican sin publicar.

El índice y las páginas se construyen desde `serie.json`, `entradas/` y `Tractatus/`. Todas las entradas del catálogo se publican, incluidas las que llevan la etiqueta de reconstrucción. Para preparar una entrega sin actualizar el sitio, trabaja en una rama y revisa los cambios antes de integrarlos. El repositorio es público.

Para previsualizar el sitio desde la raíz del proyecto, ejecuta estos comandos y abre [la portada local](http://localhost:8000/).

```sh
python3 -m scripts.sitio
python3 -m http.server --bind 127.0.0.1 --directory _site 8000
```

El generador sustituye el directorio `_site/` en cada ejecución. Los estilos y recursos están en `web/`. La fuente de Pages debe ser **GitHub Actions**. Si cambia el dominio o el nombre del repositorio, ajusta `BASE` y `REPO` en `scripts/sitio.py`.

## Reproducir

Se necesitan Python 3.10 o posterior y [Lean mediante elan](https://lean-lang.org/install/). El archivo `lean-toolchain` fija Lean 4.36.0. Lake usa solo la distribución de Lean. Este repositorio es autónomo.

```sh
python3 scripts/verificar.py                 # blog, lake build y auditoría de axiomas
python3 -m unittest discover -s tests -v    # pruebas de los controles
python3 scripts/verificar.py --editorial    # únicamente el cotejo editorial, sin instalar Lean
python3 scripts/verificar.py --texto 5      # exporta título, cuerpo y bibliografía
lake build Tractatus.Dia05                  # un módulo y sus dependencias
```

El verificador exige la correspondencia entre día, aforismo, traducción, estudio y módulo. Compara el código del taller con el archivo fuente y cuenta los caracteres del post (incluye título, referencias y saltos de línea, sin el salto final del terminal). La disponibilidad de las páginas externas no forma parte de la prueba local. El catálogo es una transcripción revisable de la [edición alemana](https://www.wittgensteinproject.org/w/index.php/Logisch-philosophische_Abhandlung).

Para modificar una demostración, edita el archivo en `Tractatus/`, ejecuta `python3 scripts/verificar.py --sincronizar` y revisa el diff. La sincronización reemplaza solo los bloques Lean. El control examina las dependencias transitivas de cada teorema con `#print axioms`. Se admiten `propext` y `Quot.sound`, ambos del núcleo lógico de Lean. No se admiten pruebas aplazadas ni axiomas propios.

[Guía para la siguiente entrega](AGENTS.md) · [Catálogo](serie.json) · [Ejecuciones de GitHub Actions](https://github.com/ljofreflor/wittgenstein-despues-de-chatgpt/actions)

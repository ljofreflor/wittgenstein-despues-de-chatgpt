# Taller de la serie

Esta serie contiene aquí sus propios módulos Lean, pruebas, ensayos y bibliografía. No importar otro repositorio de investigación. No publicar en redes ni modificar la visibilidad del proyecto.

## Flujo de cada entrega

1. Leer las dos entregas previas y localizar la siguiente proposición en la edición alemana del Tractatus. Los identificadores son cadenas, no decimales. Después de 2.011 viene 2.012. Extender ORDEN en scripts/verificar.py al llegar al final de la secuencia registrada.
2. Verificar fuentes primarias. Anotar el antecedente literario o histórico y su procedencia. Distinguir citas, traducciones propias, analogías, diálogos ficticios y resultados experimentales. No inventar anécdotas autobiográficas para reemplazar originales ausentes.
3. Registrar el día, aforismo, traducción, origen y enlace al estudio en serie.json. Mantener la etiqueta de reconstrucción hasta cotejar con un original. Preservar una copia en la historia de Git al sustituir una versión.
4. Usar entradas/10.md como plantilla para entradas/NN.md. Variar las escenas. Conservar el hilo con Russell, el estudio sobre modelos, la pregunta o cierre y las referencias. Texto plano entre los dos comentarios HTML. Preferir 1.000 a 1.500 caracteres cuando la idea lo permita. Máximo de 3.000 incluyendo título y referencias. Ante «control de daños», proteger escenas, hallazgos y remates aceptados.
5. Después del texto, explicar qué formalizamos, qué se asume y qué queda fuera. Distinguir definición, hipótesis, teorema, contraejemplo y conjetura. Si una lectura carece de una traducción formal razonable, dejarla en discusión y formalizar una consecuencia auxiliar rotulada como tal. Nunca introducir como axioma la frase que se desea demostrar.
6. Añadir Tractatus/DiaNN.lean en su propio namespace, importarlo desde Tractatus.lean y enlazarlo en README.md. Usar la forma simple «theorem nombre» al inicio de línea, con nombres ASCII y sin subespacios de nombres. El verificador limita intencionalmente la sintaxis auditada. Evitar declaraciones generadas por metaprogramación.
7. Ejecutar `python3 scripts/verificar.py --sincronizar`, `python3 -m unittest discover -s tests -v` y `python3 scripts/verificar.py`. Revisar `python3 scripts/verificar.py --texto NN`. Distinguir siempre la ejecución local del estado remoto de CI. No calificar la interpretación filosófica de demostrada.
8. Ejecutar `python3 -m scripts.sitio` y revisar la página nueva, su procedencia y los enlaces a entradas contiguas. Cada cambio integrado en `main` que supere las verificaciones actualiza GitHub Pages con el catálogo completo. Las ramas de trabajo también son públicas. No editar ni versionar `_site/`.

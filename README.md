# bst\_signatures

Detector ligero de firmas binarios/texto usando un Binary Search Tree (BST).

Proyecto de ejemplo pensado para laboratorios de ciberseguridad y aprendizaje: guarda firmas en un BST y escanea un flujo de bytes con ventanas deslizantes buscando coincidencias exactas.

---

## Características

* Estructura simple en Python (sin dependencias externas).
* Inserción y búsqueda de firmas en un BST (ordenamiento lexicográfico de `bytes`).
* Escaneo por ventana deslizante con tamaños configurables.
* Metadatos asociados a cada firma (nombre, severidad, tags, etc.).

---

## Estructura del repositorio

```
bst_signatures/
├─ bst_signatures.py   # Código principal (BST + scanner)
├─ README.md           # Este archivo
├─ examples/           # (opcional) ejemplos y muestras de datos
└─ LICENSE             # Licencia (MIT por defecto)
```

---

## Requisitos

* Python 3.8+ (funciona con 3.7 en adelante, pero se recomienda 3.8+).
* No se requieren librerías externas.

---

## Instalación

Cloná el repo y ejecutá directamente con Python:

```bash
git clone <tu-repo-url>
cd bst_signatures
python bst_signatures.py
```

(Opcional) Crear un virtualenv:

```bash
python -m venv .venv
source .venv/bin/activate
python bst_signatures.py
```

---

## Uso básico

El ejemplo incluido en `bst_signatures.py` muestra cómo insertar firmas y escanear un `sample`:

```python
# crear BST
b = BST()
# insertar firmas
b.insert(b'\x90\x90\x90', {"name":"nopsled", "severity":3})
# ...
# escanear
found = scan_bytes_with_bst(sample, b, min_len=3, max_len=12)
for start, end, chunk, meta in found:
    print(f"[MATCH] {meta['name']} at {start}:{end} -> {chunk!r} severity={meta['severity']}")
```

### Parámetros del escaneo

* `min_len`: longitud mínima de ventana (default 3).
* `max_len`: longitud máxima de ventana (default 64).

Ajustá `min_len` y `max_len` según el patrón esperado y el rendimiento deseado.

---

## Ejemplos de uso realistas

* Prototipado de IDS/IPS muy simple para detectar firmas conocidas en tráfico o archivos.
* Laboratorio de aprendizaje: ver cómo afectan las firmas y el orden al rendimiento.
* Herramienta didáctica para entender estructuras de datos y escaneo de patrones binarios.

---

## Limitaciones y advertencias

* **Búsqueda exacta**: el scanner sólo detecta coincidencias exactas de bytes; no busca patrones parciales, máscaras, expresiones regulares ni aproximaciones (fuzzy).
* **Complejidad**: el algoritmo actual realiza ventanas deslizantes para todas las longitudes y busca en el BST por cada chunk — esto puede ser lento para data grande (O(n \* L \* log m) en el peor caso, donde `n` = longitud de data, `L` rango de longitudes, `m` número de firmas).
* **No ideal para producción**: para grandes sets de firmas o alto rendimiento, usar estructuras como Aho-Corasick, tries compactos, o librerías optimizadas.
* **Orden de bytes**: el BST ordena por comparación de `bytes` tal cual; firmas con prefijos comunes requieren atención para evitar muchos saltos.

---

## Posibles mejoras

* Reemplazar el BST por un Trie o Aho–Corasick para detección multi-patrón eficiente.
* Añadir soporte para máscaras (wildcards) y expresiones regulares sobre bytes.
* Indexado por longitudes para evitar generar ventanas irrelevantes.
* Paralelizar escaneo o usar mmap para leer archivos grandes sin cargar todo en memoria.
* Añadir CLI con opciones (cargar firmas desde JSON/CSV, reportes en JSON, niveles de verbosidad).

---

## Tests / Ejemplos

Podés agregar un directorio `examples/` con casos de prueba (archivos binarios y scripts) para reproducir detecciones y benchmarks.

---

## Contribuir

1. Hacé fork del repositorio.
2. Creá una branch con tu feature.
3. Mandá un pull request describiendo los cambios y benchmarks si agregás optimizaciones.




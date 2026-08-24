# Patio de Contenedores Portuarios – Sistema de Gestión con Pila (Stack)

## Descripción del proyecto

Aplicación de consola desarrollada en Python que simula la gestión de una torre de contenedores en un patio portuario, utilizando la estructura de datos **Pila (Stack)** y **Programación Orientada a Objetos (POO)**.

## Problema de la vida real

En un puerto marítimo, los contenedores se apilan uno sobre otro debido al espacio limitado del patio (yard). Físicamente, **solo se puede acceder al contenedor que está en la parte superior de la torre**: para retirar uno del fondo, primero hay que retirar todos los que están encima. Esta restricción física es exactamente el comportamiento de una pila.

## ¿Cómo se usa la Pila (Stack)?

- **push** → se apila un nuevo contenedor cuando llega al patio.
- **pop** → se retira el contenedor que está en la cima de la torre.
- **peek / top** → se consulta cuál es el contenedor superior sin retirarlo.
- **is_empty** → se verifica si la torre no tiene contenedores.
- El comportamiento es **LIFO (Last In, First Out)**: el último contenedor en llegar es siempre el primero en salir, tal como ocurre físicamente en un patio real.

Internamente, la pila se implementa utilizando una lista de Python (`list`) como almacenamiento, pero la clase `ContainerStack` **solo expone operaciones propias de una pila** (push, pop, peek, is_empty, size, display), respetando el concepto conceptual de Stack y el principio de encapsulación.

## Características principales

- Registro de contenedores mediante objetos (`Container`).
- Apilamiento y retiro respetando el orden LIFO.
- Visualización de la torre completa, de arriba (cima) hacia abajo (base).
- Manejo controlado de casos límite (pila vacía, datos inválidos).
- Interfaz de consola simple e interactiva mediante un menú.

## Tecnologías utilizadas

- **Python 3** (sin librerías externas, solo funciones y módulos estándar del lenguaje).
- Programación Orientada a Objetos (clases `Container` y `ContainerStack`).

## Cómo ejecutar el programa

1. Clonar o descargar este repositorio.
2. Abrir la carpeta en Visual Studio Code.
3. Ejecutar el archivo desde la terminal:

```bash
python container_yard.py
```

4. Interactuar con el menú que aparece en la consola.

## Ejemplo de uso

```
==================================================
   PORT CONTAINER YARD - STACK MANAGEMENT SYSTEM
==================================================
1. Add container (push)
2. Remove top container (pop)
3. Check top container (peek)
4. Show full stack (display)
5. Check if stack is empty
6. Exit
==================================================
Select an option: 1

--- ADD NEW CONTAINER ---
Container code: MSKU4521780
Weight (tons): 24.5
Destination: Rotterdam

>> Container MSKU4521780 has been placed on top of the stack.
```

Al mostrar la pila con varios contenedores agregados:

```
--- CONTAINER YARD STACK (top to bottom) ---
   [TOP]  C333 | 10.0 tons | Bremen
          B222 | 15.0 tons | Antwerp
   [BASE] A111 | 20.0 tons | Valparaiso
Total containers: 3
```

## Complejidad de las operaciones

| Operación | Complejidad |
|---|---|
| push | O(1) |
| pop | O(1) |
| peek | O(1) |
| is_empty | O(1) |

Todas las operaciones son de tiempo constante porque el acceso siempre ocurre en un único extremo de la estructura (la cima de la pila).

## Autor

Proyecto académico desarrollado para la materia **Estructura de Datos** — Tema: Pilas (Stacks).

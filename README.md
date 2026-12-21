# [Web Page](https://albertocanod.github.io/DIT/)

## Abstract

### English(:uk:)

This project was born from a work of a subject in 3rd year of Computer Engineering. The main idea of the project is to show in a simple way how digital images can be treated. The original idea consisted of small programs in Python that allowed to perform small but very important operations for this field of computer science. In addition to the original programs, the next step to take is to make examples explained with Notebooks and in the long term to make a graphical interface that unifies all the programs.

### Spanish(:es:)

Este proyecto nace a partir de un trabajo de una asignatura en 3º de Ingeniería Informática. La idea principal del proyecto es mostrar de una forma simple como se puede realizar un tratamiento sobre las imágenes digitales. La idea original consistía en pequeños programas en Python que permitían realizar pequeñas operaciones pero muy importantes para este campo de la informática. Además de los programas originales, el siguiente paso a dar es realizar ejemplos explicado con Notebooks y a largo plazo realizar una interfaz gráfica que unifique todos los programas.

## Quick start · Primeros pasos

Run these commands from the repository root in a Python 3 virtual environment.
Ejecuta estos comandos desde la raíz del proyecto en un entorno virtual de Python 3.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

## Otsu · Compare two exposures / Compara dos exposiciones

Take two photos of the same scene under different lighting. Replace the sample
filenames below with your own. Otsu chooses a threshold for each photo from
its grayscale histogram. Pixels above that threshold appear white in the mask.
Compare the two thresholds and check whether shadows merge with the subject.

Fotografía la misma escena con dos iluminaciones distintas y sustituye los
nombres del ejemplo por los de tus fotos. Otsu calcula un umbral para cada
histograma de grises. Los píxeles que superan el umbral aparecen en blanco.
Compara los umbrales y observa si las sombras se confunden con el objeto.

```bash
python src/thresholding/otsu.py -i1 light.jpg -i2 shade.jpg -o comparison.png
```

Use a new PNG filename for each run. Omit `-o` for the interactive view.
Usa un nombre de PNG nuevo en cada ejecución. Omite `-o` para la vista interactiva.

## Notebooks

- [Grayscale histogram](notebooks/GrayHist.ipynb)
- [Color histogram](notebooks/ColourHist.ipynb)

## Future work

- AIO: Unified apps in one.
- GUI

## For finish

Feel free to request a pull or open an issue.

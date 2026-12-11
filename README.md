Asi es como he practicado yo el examen.

En el examen real, me di cuenta de que SIEMPRE hay que incluir:

  try:
  
  *solucion del ejercicio*
    
  except Exception as error:
  
  print(error)

  ------

  Yo abria todos estos archivos en VSCode cambiando en la ultima linea de choose_exercise el nivel que quisiera practicar,
  por ejemplo aqui al ejecutar *python3 choose_exercise.py* en la terminal apareceria un ejercicio aleatorio del nivel 3:

  print(next_exercise(level_three))

---
Una vez obtenia el enunciado de un ejercicio, copiaba el enunciado y sus tests (casi todos estan listados en tests.py) en el archivo practice.py, resolvia ahi el ejercicio y comprobaba si pasaba los tests.

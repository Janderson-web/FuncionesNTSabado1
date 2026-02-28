#crear una funcion en python para crear una lista de n estudiantes que son diccionarios


#crear una lista de 20 notas asociadas a la eficiencia
#crear una lista de 20 notas asociadas al parecido
#crear una lista de 20 notas asociadas a la estabilidad
#crear una rutina para obtener el promedio de esas notas
#crear una rutina para calcular el ganador
from funcionUno import crear_lista_estudiantes
from funcionDos import crear_lista_notas
from funcionTres import calcular_promedio_notas
from funcionCuatro import evaluar_bicicleta




#paso 1 creo equipo:
equipoUno=crear_lista_estudiantes(4)


#Paso 2 evaluar los componentes EF, ES, P de la bucicleta 
notaEficiencia=crear_lista_notas(50)
notaEstabilidad=crear_lista_notas(50)
notaParecido=crear_lista_notas(50)


#Calcular la nota de cada componente
eficiencia=calcular_promedio_notas(notaEficiencia)
estabilidad=calcular_promedio_notas(notaEstabilidad)
parecido=calcular_promedio_notas(notaParecido)

#Pas 4 evaluo la bicicleta
evaluacionFina=evaluar_bicicleta(eficiencia,estabilidad,parecido)

#paso 5 muestra el resultado
print(f"resultado del equipo 1 fue: {evaluacionFina}")
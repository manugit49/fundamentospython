#ejercicios CONSULTAS DE SELECCIÓN III
use hospital;
#1.- Mostrar los distintos oficios de los empleados
select distinct oficio from emp;
#2.- Mostrar los distintos nombres de sala.
select distinct nombre from sala;
#3.- Mostrar que personal “No Interino” existe en cada sala de cada hospital, ordenado por hospital y sala
select hospital_cod, sala_cod, apellido, funcion 
from plantilla 
where funcion <> 'INTERINO'
order by hospital_cod, sala_cod;
#4.- Seleccionar los distintos valores del sexo que tienen los enfermos
select distinct sexo from enfermo;
#5.- Seleccionar las distintas especialidades que ejercen los médicos, ordenados por especialidad y apellido
select distinct especialidad, apellido
from doctor
order by especialidad, apellido;

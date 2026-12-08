use hospital;
#CONSULTAS DE AGRUPACION
#1.- Encontrar el salario medio de los analistas, mostrando el número de los empleados con oficio analista.
select count(*) as NUMERO, avg(salario) as SALARIOMEDIO, oficio
from emp
where oficio='ANALISTA'
group by oficio;
#having oficio='ANALISTA';

#2.- Encontrar el salario más alto, más bajo y la diferencia entre ambos de todos los empleados con oficio EMPLEADO
select max(salario) as SALARIOMAXIMO, min(salario) as SALARIOMINIMO, 
	   max(salario)-min(salario) as DIFERENCIA, oficio
from emp
group by oficio
having oficio = 'EMPLEADO';
#3.- Visualizar los salarios mayores para cada oficio
select max(salario) as SALARIOMAXIMO, oficio
from emp
group by oficio;
#4.- Visualizar el número de personas que realizan cada oficio en cada departamento
select count(*) as PERSONAS, oficio, dept_no as DEPARTAMENTO
from emp
group by oficio, DEPARTAMENTO;
#5.- Buscar aquellos departamentos con cuatro o más personas trabajando
select count(*) as PERSONAS, dept_no as DEPARTAMENTO
from emp
group by departamento
having count(*) >= 4;
#6.- Mostrar el número de directores que existen por departamento
select * from emp where oficio='DIRECTOR';
select count(*) as NUMDIRECTORES, dept_no as DEPARTAMENTO
from emp
where oficio='DIRECTOR'
group by DEPARTAMENTO;
#7.- Visualizar el número de enfermeros, enfermeras e interinos que hay en la plantilla, ordenados por la función
select count(*) as NUMERO, funcion
from plantilla
where funcion in('ENFERMERO','ENFERMERA','INTERINO')
group by funcion
order by funcion;
#8.- Visualizar departamentos, oficios y número de personas, para aquellos departamentos que tengan dos o más personas trabajando 
#en el mismo oficio
select count(*) as PERSONAS, oficio, dept_no as DEPARTAMENTO
from emp

#9.- Calcular el salario medio, Diferencia, Máximo y Mínimo de cada oficio. Indicando el oficio y el número de empleados de cada oficio
SELECT count(*) AS NUMEMPLEADOS, avg(salario) AS SALARIOMEDIO, max(salario) AS SALARIOMAXIMO, min(salario) AS SALARIOMINIMO, max(salario)-min(salario) AS DIFERENCIA,
oficio
FROM emp
GROUP BY oficio;
#10.- Calcular el valor medio de las camas que existen para cada nombre de sala. Indicar el nombre de cada sala y el número de cada una de ellas
select * from sala
select round(avg(num_cama), 1) as MEDIACAMAS, count(num_cama) as NUMCAMA, nombre
from sala
group by nombre;
#11.- Calcular el salario medio de la plantilla de la sala 6, según la función que realizan. Indicar la función y el número de empleados
select round(avg(salario), 2) as SALARIOMEDIO, count(*) as EMPLEADOS, funcion
from plantilla
where sala_cod = 6
group by funcion;

#12.- Averiguar los últimos empleados que se dieron de alta en la empresa en cada uno de los oficios, ordenados por la fecha
select max(fecha_alt), oficio
from emp
group by oficio 
order by 1;

#13.- Mostrar el número de hombres y el número de mujeres que hay entre los enfermos
select count(*) as NUMERO, sexo
from enfermo
group by sexo;
#14.- Mostrar la suma total del salario que cobran los empleados de la plantilla para cada función y turno
select sum(salario) as SALARIOTOTAL, funcion, t as TURNO
from plantilla
group by funcion, TURNO;
#15.- Calcular el número de salas que existen en cada hospital
select count(*) as NUMEROSALAS, hospital_cod
from sala
group by hospital_cod;
#16.- Mostrar el número de enfermeras que existan por cada sala
select count(*) as NUMENFERMERAS, sala_cod as SALA, funcion
from plantilla
where funcion = 'ENFERMERA'
group by sala_cod, funcion;


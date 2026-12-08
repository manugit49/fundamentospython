#ejercicios CONSULTAS DE SELECCIÓN I
#1.- Mostrar todos los datos de los empleados de nuestra tabla EMP
use hospital;
select * from emp;
#2.- Mostrar el apellido, oficio, salario anual para todos los empleados.
select apellido, oficio, salario
from emp;
#3.- Mostrar todos los datos de empleados ordenados por departamento y dentro 
#de este por oficio para tener una visión jerárquica
select * from emp
order by dept_no, oficio;
#4.- Mostrar todas las salas para el hospital 45
select * from sala
where hospital_cod = 45;
#5.- Mostrar todos los enfermos nacidos antes de 1970
select * from enfermo
where fecha_nac < '1970-01-01';
#6.- Igual que el anterior, para los nacidos antes de 1970 ordenados por número de inscripción descendente
select * from enfermo
where fecha_nac < '1970-01-01'
order by nss desc;
#7.- Listar todos los datos de la plantilla del hospital del turno de mañana
select * from plantilla
where t = 'M';
#8.- Visualizar los empleados de la plantilla del turno de mañana que tengan un salario entre 200.000 y 225.000 Ptas.
select * from plantilla
where t = 'M'
and salario between 200000 and 225000;
#9.- Visualizar los empleados de la tabla EMP que no se dieron de alta entre el 01/01/1990 y el 12/12/1996
select * from emp
where fecha_alt < '1990-01-01' or 
fecha_alt > '1996-12-12';
#10.- Mostrar los departamentos situados en Madrid o en Barcelona
select * from dept
where loc in('MADRID','BARCELONA');
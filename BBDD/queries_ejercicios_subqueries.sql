use hospital;
#####SUBCONSULTAS#####
#1.- Mostrar el número de empleado, el apellido y la fecha de alta del empleado más antiguo de la empresa.
select DEPT_NO, APELLIDO, FECHA_ALT
from emp
where FECHA_ALT = (select min(fecha_alt) from emp);
#2.- Mostrar el número de empleado, el apellido y la fecha de alta del empleado más moderno de la empresa.
select DEPT_NO, APELLIDO, FECHA_ALT
from emp
where FECHA_ALT = (select max(fecha_alt) from emp);
#3.- Visualizar el apellido y el salario de los empleados con el mismo oficio que Jiménez
select * from emp;
select apellido, salario
from emp
where oficio = (select oficio from emp where apellido = 'jimenez MYSQL');
#4.- Queremos saber el apellido, oficio, salario y número de departamento de los empleados con salario mayor 
#que el mejor salario del departamento 30
select APELLIDO, OFICIO, SALARIO, DEPT_NO
from emp
where salario > (select max(salario) as SALARIO from emp where dept_no = 30);
#5.- Mostrar el apellido, la función u oficio, sala o departamento de todos los empleados que trabajen en Empresa o Plantilla
#select * from emp;
#select * from plantilla;
select e.apellido, e.oficio, d.dnombre as DEPARTAMENTO 
from emp e
inner join dept d
on e.dept_no = d.dept_no
union
select apellido, funcion, s.nombre as SALA 
from plantilla p
inner join sala s
on p.hospital_cod = s.hospital_cod
and p.sala_cod = s.sala_cod;
#6.- Mostrar apellidos y oficio de los empleados del departamento 20 cuyo trabajo sea el mismo que el de cualquier empleado de ventas
select APELLIDO, OFICIO
from EMP
where DEPT_NO = 20
and OFICIO in
(select oficio
from emp e
inner join dept d
on e.dept_no = d.dept_no
and d.dnombre = 'VENTAS MYSQL');
#7.- Mostrar el apellido, función, salario y código de hospital de los empleados de la plantilla que siendo enfermeros o enfermeras pertenecen al hospital SAN CARLOS
select apellido, funcion, salario, hospital_cod
from plantilla
where funcion in ('ENFERMERO','ENFERMERA')
and HOSPITAL_COD = (select hospital_cod from hospital where nombre = 'san carlos mysql');

select p.apellido, p.funcion, p.salario, p.hospital_cod, h.nombre
from plantilla p
inner join hospital h
on p.hospital_cod = h.hospital_cod 
and h.nombre = 'san carlos mysql'
and p.funcion in('ENFERMERO','ENFERMERA');
#8.- Averiguar el salario de TODAS las personas de la bbdd, de forma que se aprecien las diferencias salariales entre ellos

#9.- Visualizar los datos de los hospitales que tienen personal (Doctores) de cardiología
#10.- Mostrar el apellido de los enfermos que nacieron antes que el Señor Miller
#11.- Necesitamos un informe para evaluar cómo van las cuentas generales de la empresa.  
#Para ello, necesitamos saber lo que cobra cada persona por cada oficio de manera detallada.  
#Necesitamos el máximo salario y el mínimo más la media salarial, el total de sueldos y el número de trabajadores 
#que hay en cada puesto de toda la base de datos
use hospital;
#1.- Seleccionar el apellido, oficio, salario, numero de departamento 
#y su nombre de todos los empleados cuyo salario sea mayor de 300000
select apellido, oficio, salario, e.dept_no, d.dnombre
from emp e
inner join dept d
on e.dept_no = d.dept_no
where salario >= 300000;

#2.- Mostrar todos los nombres de Hospital con sus nombres de salas 
#correspondientes
select h.nombre, s.nombre
from hospital h
inner join sala s
on h.hospital_cod = s.hospital_cod;

#3.- Calcular cuántos trabajadores de la empresa hay en cada ciudad
select count(*) as "NUMERO TRABAJADORES", d.loc
from emp e
inner join dept d
on e.dept_no = d.dept_no
group by d.loc;
#4.- Visualizar cuantas personas realizan cada oficio en cada departamento 
#mostrando el nombre del departamento
select count(*) as PERSONAS, oficio, dnombre as "NOMBRE DEPARTAMENTO"
from emp e
inner join dept d
on e.dept_no = d.dept_no
group by e.oficio, d.dnombre;
#5.- Contar cuantas salas hay en cada hospital, mostrando el nombre de las 
#salas y el nombre del hospital
select count(*) as "NUMERO SALAS", h.nombre as HOSPITAL, s.nombre as SALA
from hospital h
inner join sala s
on h.hospital_cod = s.hospital_cod
group by h.nombre, s.nombre;


#6.- Queremos saber cuántos trabajadores se dieron de alta entre el año 1997 y 1998 
#y en qué departamento
select count(*) as TRABAJADORES, d.dnombre as DEPARTAMENTO
from emp e
inner join dept d
on e.dept_no = d.dept_no
where e.fecha_alt between '1997-01-01' and '1998-12-31'
group by d.dnombre;
#7.- Buscar aquellas ciudades con cuatro o más personas trabajando
select count(e.apellido) as PERSONAS, d.LOC as LOCALIDAD
from emp e
inner join dept d
on d.dept_no = e.dept_no
group by d.loc
having count(e.apellido) >= 4;
#8.- Calcular la media salarial por ciudad.  Mostrar solamente la media para Madrid y Elche
select ceil(avg(e.salario)) as SALARIOMEDIO, d.loc as CIUDAD
from emp e
inner join dept d
on e.dept_no = d.dept_no
group by d.loc
having d.loc in('MADRID','ELCHE');

#9.- Mostrar los doctores junto con el nombre de hospital en el que ejercen, la dirección y el teléfono del mismo
select d.apellido, h.direccion, h.telefono
from doctor d
inner join hospital h
on d.hospital_cod = h.hospital_cod;
#10.- Mostrar los nombres de los hospitales junto con el mejor salario de los empleados de la plantilla de cada hospital
select h.nombre, max(p.salario) as "MEJOR SALARIO"
from plantilla p
inner join hospital h
on h.hospital_cod = p.hospital_cod
group by h.nombre;
#11.- Visualizar el Apellido, función y turno de los empleados de la plantilla junto con el nombre de la sala 
#y el nombre del hospital con el teléfono
select * from plantilla;
select p.apellido, p.funcion, p.t as TURNO, s.nombre as SALA, h.nombre as HOSPITAL, h.telefono as TELEFONO
from plantilla p
inner join sala s
on p.sala_cod = s.sala_cod
inner join hospital h
on p.hospital_cod = h.hospital_cod
and s.hospital_cod = h.hospital_cod;
#12.- Visualizar el máximo salario, mínimo salario de los Directores dependiendo de la ciudad 
#en la que trabajen. Indicar el número total de directores por ciudad
#select * from plantilla;
#select * from emp;
select min(e.salario) as SALARIOMINIMO, max(e.salario) as SALARIOMAXIMO, count(e.oficio) as DIRECTORES, d.LOC as CIUDAD
from emp e
inner join dept d
on e.dept_no = d.dept_no
where e.oficio = 'DIRECTOR'
group by d.LOC;
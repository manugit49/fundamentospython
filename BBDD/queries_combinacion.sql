use hospital;

##CONSULTAS DE COMBINACION
select TABLA1.CAMPO1, TABLA1.CAMPO2
, TABLA2.CAMPO1, TABLA2.CAMPO2
from TABLA1
inner join TABLA2
on TABLA1.CAMPO_RELACION = TABLA2.CAMPO_RELACION

#MOSTRAR APELLIDO, OFICIO Y NOMBRE DE DEPARTAMENTO
#DE TODOS LOS EMPLEADOS
select emp.APELLIDO, emp.OFICIO
, dept.DNOMBRE
from emp
inner join dept
on emp.DEPT_NO = dept.DEPT_NO;

#existen una serie de normas que podemos saltarnos...
#pero no se recomienda
#ej: quitar el nombre de la tabla al indicar los campos en el select
#no recomendable porque debemos pensar 
select emp.APELLIDO, emp.OFICIO
, dept.DNOMBRE, emp.DEPT_NO
from emp
inner join dept
on emp.DEPT_NO = dept.DEPT_NO;

#Tambien podemos indicar un alias para los nombres de las tablas en la consulta
#Imaginemos que el nombre es muy largo y tendríamos que estar repitiendo
#el nombre por cada campo
select e.APELLIDO, e.OFICIO
, d.DNOMBRE, e.DEPT_NO
from emp e
inner join dept d
on e.DEPT_NO = d.DEPT_NO;

#Por supuesto, podemos utilizar funciones de agrupación
#con estas consultas
#Por ej: mostrar el nombre de departamento y el máximo salario de cada uno
select d.DNOMBRE, max(e.salario) as SALARIOMAXIMO
from emp e
inner join dept d
on e.DEPT_NO = d.DEPT_NO
group by d.dnombre;

#Por supuesto, podemos utilizar filtros where para estas consultas
#Ej: mostrar el apellido, localidad y salario 
#de los empleados con oficio ANALISTA
select e.APELLIDO, d.LOC, e.SALARIO
from emp e
inner join dept d
on e.DEPT_NO = d.DEPT_NO
where e.OFICIO = 'ANALISTA';

####MULTIPLES TIPOS DE JOIN####

#INNER JOIN: muestran los resultados que combinan entre las dos tablas
#LEFT JOIN: muestra los resultados que combinen

select * from dept;#muestra todos los departamentos
select distinct DEPT_NO from emp;#muestra donde trabajan empleados
#Segun el resultado, vemos que hay un departamento de produccion en murcia, sin empleados
select emp.APELLIDO, emp.OFICIO
, dept.DNOMBRE
from emp
inner join dept
on emp.DEPT_NO = dept.DEPT_NO
order by dept.DNOMBRE;
#Segun esta consulta, dónde esta PRODUCCION??
#Con inner join, vemos que recupera los datos que combinan entre las dos tablas (dept_no 10,20 y 30)

#Para probar resultados, vamos a incluir un Empleado que no tenga departamento
#El empleado lo llamamos naufrago y el departamento 50
#El resto de datos inventado

#
#Mostrar apellido, oficio y localidad de todos los empleados
select emp.apellido, emp.oficio, dept.loc
from emp
inner join dept
on emp.DEPT_NO = dept.DEPT_NO;

#Mostrar apellido, oficio y localidad de todos los empleados aunque no tengan departamento
select emp.apellido, emp.oficio, dept.loc
from emp
left join dept
on emp.DEPT_NO = dept.DEPT_NO;

#Mostrar apellido, oficio y localidad de todos los departamentos aunque no tengan empleado
select emp.apellido, emp.oficio, dept.loc
from emp
right join dept
on emp.DEPT_NO = dept.DEPT_NO;

#FULL JOIN
#no tiene sentido, muestra los campos de las dos tablas
#no se suele utilizar prácticamente nunca
select emp.apellido, emp.oficio, dept.loc
from emp
full join dept
on emp.DEPT_NO = dept.DEPT_NO;

#EL JOIN DE PRODUCTO CARTESIANO (SACA TODOS LOS EMPLEADO EN QUE DEPARTAMENTO 'PODRIAN' ESTAR)
#no se suele utilizar prácticamente nunca
#NO LLEVA LA CLAUSULA ON
select emp.apellido, emp.oficio, dept.loc
from emp
cross join dept;

############ EJERCICIOS DE 'ENTRENAMIENTO' ############

#1.- mostrar apellido, especialidad, el nombre del hospital de todos los doctores
#que cobren más de 250000
select * from doctor;
select d.apellido, d.especialidad, h.nombre
from doctor d
inner join hospital h
on h.hospital_cod = d.hospital_cod
where d.salario >= 250000;
#2.- mostrar cuantas personas están trabajando en cada departamento y en cada localidad
#select * from dept;
#select * from dept;
#select * from emp;

#solo usar count(*) si quiero contar nulos. si no, utilizar 'count(campo)'
select count(e.APELLIDO) as PERSONAS, d.dnombre as DEPARTAMENTO, d.loc as LOCALIDAD
from emp e
right join dept d
on e.dept_no = d.dept_no
group by d.dnombre, d.loc;

#podemos combinar campos de mas de una tabla
#Simplemente debemos incluir un join y un on por cada tabla
#extra que tengamos

#mostrar el apellido, funcion, nombre del hospital
#nombre de sala de todos los empleados de la plantilla
select * from plantilla;
select * from hospital;
select * from sala;
select pl.apellido, pl.funcion, h.nombre as "NOMBRE HOSPITAL", s.nombre as "NOMBRE SALA"
from plantilla pl
inner join hospital h
on pl.hospital_cod = h.hospital_cod
inner join sala s
on s.hospital_cod = h.hospital_cod
and s.sala_cod = pl. sala_cod;#esta ultima linea para que saque la sala donde trabaja el empleado que figura en la tabla plantilla
#salen resultados repetidos en una consulta
#la razon esta en que no hemos quitado todos los campos que combinan entre las tablas






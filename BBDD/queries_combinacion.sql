use hospital;

##CONSULTAS DE COMBINACION
#select TABLA1.CAMPO1, TABLA1.CAMPO2
#, TABLA2.CAMPO1, TABLA2.CAMPO2
#from TABLA1
#inner join TABLA2
#on TABLA1.CAMPO_RELACION = TABLA2.CAMPO_RELACION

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
select pl.apellido, pl.funcion, h.nombre as NOMBREHOSPITAL, s.nombre as NOMBRESALA
from plantilla pl
inner join hospital h
on pl.hospital_cod = h.hospital_cod
inner join sala s
on s.hospital_cod = h.hospital_cod
and s.sala_cod = pl. sala_cod;#esta ultima linea para que saque la sala donde trabaja el empleado que figura en la tabla plantilla
#salen resultados repetidos en una consulta
#la razon esta en que no hemos quitado todos los campos que combinan entre las tablas

#CONSULTAS DE UNIÓN
#consultas que permiten mostrar datos de dos tablas en un mismo conjunto de resultados (cursor)
#Solamente debemos tener en cuenta una serie de caracteristicas

#Mostrar el apellido, trabajo y salario de todas las personas
#que están en la bbdd
select apellido, oficio, salario from emp
union
select apellido, funcion, salario from plantilla
union
select apellido, especialidad, salario from doctor;
#nos devuelve un CURSOR con el resultado de todas las consultas

#union elimina resultados repetidos, es decir, si existen registros iguales en la consulta
#solamente muestra uno de ellos

#select apellido, oficio, salario from emp
#si queremos que muestre repetidos, ponemos UNION ALL en lugar de UNION
#select apellido, oficio, salario from emp
#union all
#select apellido, oficio, salario from emp

#Tambien podemos realizar filtros sobre las consultas
#Quiero mostrar estos datos pero solo de aquellas personas que
#cobren mas de 300000
select apellido, oficio, salario from emp
union
select apellido, funcion, salario from plantilla
union
select apellido, especialidad, salario from doctor
where salario > 300000;
#El resultado da datos que no son ciertos...
#cada consulta es idividual, luego, si  necesitamos hacer filtros
#debemos filtrar con WHERE cada consulta
select apellido, oficio, salario from emp
where salario > 300000
union
select apellido, funcion, salario from plantilla
where salario > 300000
union
select apellido, especialidad, salario from doctor
where salario > 300000;
#Deciamos que la primera consulta es la 'jefa' porque los nombres de los campos,
#aunque varie lo que quiera en las otras consultas, se mantienen los de la primera
#APELLIDO | OFICIO | SALARIO

#CONSULTAS A NIVEL DE FILA
#Este tipo de consultas permiten modificar lo que vamos a representar en la salida de los datos
#Nunca se modificarán los registros, solamente cambian los datos que se muestran como resultado en el cursor

#sintaxis:

#select campo1, campo2,
	#case campo_a_evaluar
		#when valor then resultado1
		#when valor then resultado2
		#when valor then resultado3
		#else resultadoelse
	#end
#from tabla
#Si no da resultado, contendrá NULL
#Ejemplo
#En una tabla determinada
select apellido, direccion
	, case sexo
		when 'M' then 'MASCULINO'
		when 'F' then 'FEMENINO'
		else 'Otro'
	  end as GENERO
from enfermo;
#Se utiliza para FORMATEAR los datos
#todo campo calculado debe tener un alias, en este caso hemos puesto sexo porque queda "feo" que se muestre el titulo de case... alk usuario porque no lo entendería
#Tabla plantilla
select * from plantilla;
select APELLIDO, FUNCION, SALARIO
	, case t
		when 'M' then 'MAÑANA'
		when 'N' then 'NOCHE'
		else 'TARDE'
	  end as TURNO
from plantilla;
#LOS NULOS NO SE PUEDEN TRATAR (DA FALLO EL NULO EN CUALQUIER LENGUAJE). 
#SINO REPRESENTO TODOS LOS VALORES DEVUELVE NULO

#TENEMOS UNA SEGUNDA FORMA DE CAMBIAR LOS RESULTADOS, CASI LA MISMA SINTAXIS
#CUANDO NECESITAMOS EVALUAR VALORES QUE NO SEAN DE IGUALDAD, PARA REPRESENTAR DATOS
#USAMOS LA SIGUIENTE SINTAXIS
#select campo1, campo2,
	#case 
		#when campo3 > valor then resultado1
		#when campo3 < valor then resultado2
		#else resultado3
	#end as alias
#from tabla

#Por ejemplo, evaluamos el salario de los empleados
#Si cobran más de 300000 escribimos mucho
#si cobran entre 150000 y 300000 escribimos medio
#En caso contrario, escribimos poco
#Es muy útil porque ya en la consulta te devuelve los datos calculados y no hace falta hacerlo en el programa (según las necesidades)
select APELLIDO, SALARIO
	, case
		when SALARIO > 300000 then 'MUCHO'
		when SALARIO between 150000 and 300000 then 'MEDIO'
	    else 'POCO'
	end as EVALUACION
from emp;
#representa datos al programa que vaya a consumirlo/recuperarlo

#SELECT TO SELECT (para paginar) Revisar por oracle, mysql para ver diff
#Consultas que se realizan sobre otras consultas
#Parecen suconsultas, pro nolo son, son eficientes
#Se utilizan en multitud de escenarios, por ejemplo,
#cuando deseamos filtrar sobre algun campo/s calculados de
#las consultas
#Tambien nos puede servir para lo realizado

#Sintaxis

#SELECT * FROM
#(SELECT CAMPO1, CAMPO2, CAMPO, CAMPO4 FROM TABLA) 
#QUERY
#where QUERY.CAMPO2 = VALOR

#REALIZAMOS UN SELECT TO SELECT
select * from 
(select apellido, oficio, salario as SUELDO from emp
union
select apellido, funcion, salario from plantilla
union
select apellido, especialidad, salario from doctor) consulta
where consulta.sueldo > 300000;
#Sirve para poder filtrar elementos en consultas complejas

#Ejemplo para ver porque es útil
#Esto no es un estandar. Funciona distinto en cada base de datos

#Mostramos numero de fila, apellido y oficio de todos los empleados
select row_number() over (order by apellido) #en otras bbdd puede tener otra sintaxis pero viene a representar lo mismo
as POSICION, APELLIDO, OFICIO
from emp;
#Genera un numero de fila. row_number() es campo CALCULADO
#Si hago...
select APELLIDO, OFICIO, SALARIO,
SALARIO + COMISION as TOTAL
from emp
#where SALARIO + COMISION, vale poner TOTAL
where row_number() over (order by apellido) = 5;#no vale para nada,

#Para poder realizar filtros sobre la consulta de la PAGINACIÓN debemos realizar un select to select obligatoriamente
select * from
(select row_number() over (order by apellido)
as POSICION, APELLIDO, OFICIO
from emp) query
where query.posicion = 5; #En angular como mostrar la paginacion con esta consula a bd
#siempre se hace la paginación con SELECT TO SELECT
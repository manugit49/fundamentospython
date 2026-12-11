use hospital;

# CONSULTAS DE ACCIÓN

#1.- Dar de alta con fecha actual al empleado José Escriche Barrera como programador perteneciente al departamento de producción. Tendrá un salario base de 70000 pts/mes y no cobrará comisión.
insert into emp values (7940, 'José Escriche Barrera', 'PROGRAMADOR', 7839, NOW(), 70000, 0, (select dept_no from dept where dnombre = 'PRODUCCION MYSQL'));
#2.- Se quiere dar de alta un departamento de informática situado en Fuenlabrada (Madrid).
select * from dept;
#FUNCIONA EN ORACLE
insert into dept values ((select max(DEPT_NO) + 10 from dept), 'INFORMATICA MYSQL', 'FUENLABRADA');
#EN MYSQL
insert into dept values ((select max(DEPT_NO) + 10 from dept), 'INFORMATICA MYSQL', 'FUENLABRADA');
#3.- El departamento de ventas, por motivos peseteros, se traslada a Teruel, realizar dicha modificación.
update dept set loc = 'TERUEL' where dnombre = 'VENTAS MYSQL';
select min(salario) from emp where oficio = 'EMPLEADO';
select min(salario) * 0.15 from emp where oficio = 'EMPLEADO';
#4.- En el departamento anterior (ventas), se dan de alta dos empleados: Julián Romeral y Luis Alonso. Su salario base es el menor que cobre un empleado, y cobrarán una comisión del 15% de dicho salario.
select * from emp;
describe emp;
insert into emp values (7941, 'Julián Romeral', 'EMPLEADO', 7839, NOW(), (select min(salario) from emp where oficio = 'EMPLEADO'), (select min(salario) * 0.15 from emp where oficio = 'EMPLEADO'), (select dept_no from dept where dnombre = 'VENTAS MYSQL'));
insert into emp values (7942, 'Luis Alonso', 'EMPLEADO', 7839, CURRENT_DATE(), (select min(salario) from emp where oficio = 'EMPLEADO'), (select min(salario) * 0.15 from emp where oficio = 'EMPLEADO'), (select dept_no from dept where dnombre = 'VENTAS MYSQL'));
#5.- Modificar la comisión de los empleados de la empresa, de forma que todos tengan un incremento del 10% del salario.
update emp
set comision = salario * 0.1 
WHERE emp_no > 0;

#6.- Incrementar un 5% el salario de los interinos de la plantilla que trabajen en el turno de noche.
update plantilla set salario = salario * 0.05
where funcion = 'INTERINO' and t = 'N'; 
#7.- Incrementar en 5000 Pts. el salario de los empleados del departamento de ventas y del presidente, tomando en cuenta los que se dieron de alta antes que el presidente de la empresa.
update emp set salario = salario + 5000
where oficio = 'PRESIDENTE'
or (dept_no = (select dept_no from dept where dnombre = 'VENTAS MYSQL')
and fecha_alt < (select fecha_alt from emp where oficio = 'PRESIDENTE'));

update emp set salario = salario + 5000


#8.- El empleado Sanchez ha pasado por la derecha a un compañero. Debe cobrar de comisión 12.000 ptas más que el empleado Arroyo y su sueldo se ha incrementado un 10% respecto a su compañero.
update emp set 
comision = (select ifnull(comision, 0) + 12000 
			from emp where upper(apellido) = 'arroyo'),
			and salario = (select salario * 1.10 from emp where apellido like 'arroyo%') + 12000

#9.- Se tienen que desplazar cien camas del Hospital SAN CARLOS para un Hospital de Venezuela. Actualizar el número de camas del Hospital SAN CARLOS.
update hospital set num_cama = num_cama - 100
where nombre like 'san carlos%';
#10.- Subir el salario y la comisión en 100000 pesetas y veinticinco mil pesetas respectivamente a los empleados que se dieron de alta en este año.
update emp set salario = salario + 100000
				comision = 
where nombre like 'san carlos%';
#11.- Ha llegado un nuevo doctor a la Paz. Su apellido es House y su especialidad es Diagnostico. Introducir el siguiente número de doctor disponible.
#12.- Borrar todos los empleados dados de alta entre las fechas 01/01/80 y 31/12/82.
#13.- Modificar el salario de los empleados trabajen en la paz y estén destinados a Psiquiatría. Subirles el sueldo 20000 Ptas. más que al señor Amigo R.
#14.- Insertar un empleado con valores null (por ejemplo la comisión o el oficio), y después borrarlo buscando como valor dicho valor null creado.
#15.- Borrar los empleados cuyo nombre de departamento sea producción.
#16.- Borrar todos los registros de la tabla Emp sin delete.
#17.- Volver a ejecutar los SCRIPTS de BBDD para dejar la base de datos intacta para el siguiente módulo.

insert into dept values 
((select max(DEPT_NO) + 1 from dept), 'RRHH', 'GIJON');


SHOW COLUMNS FROM emp;

describe dept;

create view emp_view as select * from emp;
select * from emp_view;
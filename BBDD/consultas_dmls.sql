##INSERT, UPDATE y DELETE##

#INSERT
#Crea nuevos registro dentro de la tabla
use hospital;
#Por cada insert, un nuevo registro
#Si queremos insertar 5 registro, 5 inserts
#Dentro de insert 2 posibilidades:
#1.- insertar todos los datos de la tabla. Ponemos los valores en el mismo orden en que esté dentro de la tabla
insert into TABLA values (valor1, valor2, valor3, valor4)
#2.- Insertar solo algunos campos de la tabla. Aqui no importa el orden de los campos. solo que el valo insertado este en consonancia con el campo
insert into TABLA (columna1, columna2)
values (valor1, valor2)
#Por ejemplo, probar a insertar un par de departamentos
#insrtar un departamento de informática
select * from dept;
insert into dept values (50, 'INFORMATICA', 'ALCOBENDAS');
#crear nuevo ddpto con id 60 en toledo
#consulta con solo 2 columnas
insert into dept (DEPT_NO, LOC)
values (60, 'TOLEDO');
select * from dept;


#Crear tabla a partir de un select
create table deptnuevos
select * from dept;#esta instruccion no es estandar. en cada bbdd es distinta
select * from deptnuevos;

insert into deptnuevos
select * from dept; 

##SUBSELECTS en el insert

#queremos ine
select max(DEPT_NO) + 1 from dept;
insert into dept values
((select max(DEPT_NO) + 1 from dept), 'RRHH', 'GIJON'); ##No deja en mysql por una restriccion y tal...

#DELETE

delete from dept where dept_no in(50, 60);

#eliminar con subconsultas
delete from emp where dept_no = 
(select dept_no from dept where loc = 'MURCIA');

#EVITAR UNA SUBCONSULTA MEJOR NO HACER UN SELECT DE UN SELECT PORQUE RALENTIZA

##UPDATE##
#Modifica una o varias filas con una sola instruccion
#podemos modificar varias columnas con una sola instucción

#sintaxis

#update TABLA set campo1=valor1, campo2=valor2
#where condicion

update emp set salario = salario + 1
where dept_no = 10;

select * from emp;

update emp set salario =
(select SALARIO from emp where apellido = 'sala MYSQL')
where apellido = 'arroyo MYSQL';

update emp set salario = salario + 1
where dept_no (select dept_no from dept where loc='MURCIA');
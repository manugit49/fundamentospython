use hospital;
#1.- Mostrar aquellos empleados con fecha de alta posterior al 1 de Julio de 1985
select * from emp
where fecha_alt > '1985-07-01';
#2.- Lo mismo que en el ejercicio 1 pero con salario entre 150000 y 400000
select * from emp
where fecha_alt > '1985-07-01'
and salario between 150000 and 400000;
#3.- Igual que en el ejercicio 2, pero también incluimos  aquellos que no siendo analistas 
#pertenecen al departamento 20
select * from emp
where fecha_alt > '1985-07-01'
and salario between 150000 and 400000
and oficio <> 'ANALISTA'
and dept_no = 20;
#4.- Mostrar aquellos empleados cuyo apellido termine en ‘Z’ ordenados por departamento, y dentro de este por antigüedad
select * from emp
where apellido like '%z MYSQL'
order by dept_no, fecha_alt;
#5.- De los empleados del ejercicio 4 quitar aquellos que superen las 200000 Ptas. mensuales
select * from emp
where apellido like '%z MYSQL'
and salario <= 200000;
#6.- Mostrar todos los empleados cuyo oficio no sea analista
select * from emp
where oficio <> 'ANALISTA';
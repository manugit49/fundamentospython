#Comentario de base de datos(linea a linea)
select * from dept;
select DEPT_NO, DNOMBRE, LOC from dept;

#ORDENAR LOS DATOS DE LA TABLA MEDIANTE ORDER BY
select * from emp order by APELLIDO;

#ORDENAR DESCENDENTE
select * from emp order by APELLIDO DESC;

#ORDENAR POR MAS DE UN CAMPO
select * from EMP ORDER by OFICIO, APELLIDO;

#QQUIERO TODOS LOS EMPLEADOS DEL DEPARTAMENTO 10
select * from emp where DEPT_NO = 10;

#quiero los empleados ocn oficio director
select * from emp where oficio = 'DIRECTOR';

#mostrar los empleados dados de alta despues de 1995
select * from emp where fecha_alt > '1995/12/31';

#mostrar los empleados que no son del departamento 10. <> al ser ansi sql funciona en cualquier bbdd
select * from emp where DEPT_NO <> 10;
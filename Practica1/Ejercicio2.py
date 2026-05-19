import numpy as np
def tamanio():
	n=int(input("Ingrese Tamanio"))
	return n
def carga_elementos():
	x=int(input("Ingrese Elemento"))
	return x
def vector(n):
	datos=[]
	for i in range(n):
		x=carga_elementos()
		datos.append(x)
	return datos
def suma(n):
	v=np.sum(n)
	return v
def promedio(n):
	a=np.array(n)
	p=np.mean(a)
	return p
def maximo(n):
	a=np.array(n)
	m=np.max(a)
	return m
def minima(n):
	a=np.array(n)
	m=np.min(a)
	return m
def muestra(n):
	a=np.array(n)
	print(a)
def menu():
	print("####################")
	print("1:Ingrese Tamanio")
	print("2:Armando el Vector")
	print("3:Muestra el Vector")
	print("4:Muestra la suma de los elementos del Vector")
	print("5:Muestra el promedio de los elementos del Vector")
	print("6:Muestra el mayor de los elementos del Vector")
	print("7:Muestra el menor de los elementos del Vector")
	print("0:Salir")
	opt=int(input("Ingrese Opcion"))
	return opt
def main():
	n=0
	v=[]
	while True:
		opt=menu()
		match opt:
			case 1:
				n=tamanio()
				print("El tamanio es",n)
			case 2:
				if n:
					v=vector(n)
					muestra(v)
				else:
					n=tamanio()
					v=vector(n)
					muestra(v)
			case 3:
				if n and v:
					muestra(v)
				else:
					n=tamanio()
					v=vector(n)
					muestra(v)
			case 4:
				if n:
					s=suma(v)
					print("La suma es",s)
				else:
					n=tamanio()
					v=vector(n)
					s=suma(v)
					print("La suma es",s)
			case 5:
				if n:
					p=promedio(v)
					print("Su promedio es",p)
				else:
					n=tamanio()
					v=vector(n)
					p=promedio(v)
					print("Su promedio es",p)
			case 6:
				if n:
					max=maximo(n)
					print("El mayor es",max)
				else:
					n=tamanio()
					v=vector(n)
					max=maximo(n)
					print("El mayor es",max)
			case 0:
					print("Saliendo")
					break
main()

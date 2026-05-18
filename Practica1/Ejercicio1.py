#creando un np.array numpy con datos estaticos
import numpy as np
n=int(input("Ingrese cant de elementos a ingresar"))
x=[]
for i in range(n):
	x.append(int(input("Ingrese elemento")))
a=np.array(x)
print(a)

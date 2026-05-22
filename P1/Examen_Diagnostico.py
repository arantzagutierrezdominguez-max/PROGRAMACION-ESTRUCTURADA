#EXAMEN DIAGNOSTICO

def borrarPantalla():
    print("\033c")
def ventaAutos(opc,autos,acum_pv):
    borrarPantalla()
    while opc=="si":
        #ENTRADA
        marca=input('Marca:').strip().upper()
        origen=input('Origen:').strip().upper()
        costo=float(input('Costo:'))

        #PROCESO
        impuesto=0
        if origen=="ALEMANIA":
            impuesto=0.20
        elif origen=="JAPON":
            impuesto:0.30
        elif origen=="ITALIA":
            impuesto=0.15
        elif origen=="USA":
            impuesto=0.08
        #else:
            #impuesto=0

        impuesto_pesos=costo*impuesto
        pv=impuesto_pesos+costo

        #SALIDA
        print(f"El impuesto a pagar es: $ {impuesto_pesos}")
        print(f"El precio de venta a pagar es: $ {pv}") 

        autos+=1
        acum_pv+=pv

        opc=input("Deseas realizar otra vez el proceso? (si/no)").lower()
    return autos,acum_pv 

opc="si"
autos=0
acum_pv=0 
autos,acum_pv=ventaAutos(opc,autos,acum_pv) 
print(f"El total de los vehiculos ingresados es: {autos} \n Y el monto total de los precios de venta es : ${acum_pv}")

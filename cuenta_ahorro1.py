
#Se debe modificar la clase CuentaBancaria para que sea abstracta , 
#ademas los metodos extraer y depositar deben volverse abstractos, tambien se debe crear una 
#clase CuentaAhorro que herede de CuentaBancaria y se le agregue un atributo privado tasa de
#interes, el cual tendra valor establecido de 0.001 y un metodo que nos calcule el interes.


from cuenta_bancaria1 import CuentaBancaria

class CuentaAhorro(CuentaBancaria):
    def __init__(self, nombre_titular, dni_titular, fecha_nacimiento, saldo=0):
        super().__init__(nombre_titular, dni_titular, fecha_nacimiento, saldo)
        self._tasa_interes = 0.001
        
    def obtener_tasa(self): #se hace público la tasa de interes
        return self._tasa_interes
    
    def aplicar_interes(self):
        interes = self._saldo * self._tasa_interes
        
        saldo_con_intereses = self._saldo + interes
        
        self._saldo = saldo_con_intereses
        print(f"Se aplicó un interés del {self.obtener_tasa()}. Su saldo actual es de {self.obtener_saldo():.2f}")
    
    def depositar(self,monto):
        if monto > 0:
            super().depositar(monto)
            self.aplicar_interes()
        else:
            print("El monto a depositar debeser mayor a 0")
    
    def extraer(self,monto):
        if monto <= self.obtener_saldo():
            super().extraer(monto)
            self.aplicar_interes()
        else:
            print("No posee saldo suficiente para esta operación")



class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo_inicial):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial

    def depositar(self, monto):
        if monto <= 0:
            print("El monto del deposito debe ser mayor que cero.")
            return

        self.saldo += monto
        print(f"Deposito realizado. Nuevo saldo: ${self.saldo:.2f}")

    def retirar(self, monto):
        if monto <= 0:
            print("El monto del retiro debe ser mayor que cero.")
        elif monto > self.saldo:
            print("Saldo insuficiente para realizar el retiro.")
        else:
            self.saldo -= monto
            print(f"Retiro realizado. Nuevo saldo: ${self.saldo:.2f}")

    def mostrar_informacion(self):
        print(f"Titular: {self.titular}")
        print(f"Numero de cuenta: {self.numero_cuenta}")
        print(f"Saldo: ${self.saldo:.2f}")


cuenta_ana = CuentaBancaria("Ana Perez", "001234", 500.0)
cuenta_carlos = CuentaBancaria("Carlos Gomez", "005678", 1200.0)

print("Cuenta de Ana:")
cuenta_ana.mostrar_informacion()
cuenta_ana.depositar(250.0)
cuenta_ana.retirar(100.0)

print("\nCuenta de Carlos:")
cuenta_carlos.mostrar_informacion()
cuenta_carlos.retirar(1300.0)
cuenta_carlos.depositar(300.0)

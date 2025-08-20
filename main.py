class ContaBancaria:
    def __init__(self, titular, saldo = 0):
        self._titular = titular
        self._saldo = saldo
    
    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            return True
        return False
    
    def sacar(self, valor):
        if 0 < valor <= self._saldo:
            self._saldo -= valor
            return True
        return False
    
    def get_saldo(self):
        return self._saldo
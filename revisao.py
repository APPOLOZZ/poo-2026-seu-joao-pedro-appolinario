#abtração e encapsulamento(superclasse)
class Veículo:
    def __init__(self, marca, modelo, valor_diaria):
        self.marca = marca
        self.modelo = modelo
        # TODO: torne o atributo valor_diaria privado
        self.__valor_diaria = valor_diaria

        def get_valor_diaria(self):
            return self.__valor_diaria

        def calcular_valor_aluguel(self, dias):
            return self.__valor_diaria * dias


#herança e reuso de código(subclasse 1)

class Carro(Veículo):
    def __init__(self, marca, modelo, valor_diaria, portas):
        super().__annotations__init__(marca, modelo, valor_diaria)
        self.portas = portas


        def calcular_valor_aluguel(self, dias):
            valor_base = super().calcular_valor_aluguel(dias)
            taxa_limpeza = 50.0
            return valor_base + taxa_limpeza


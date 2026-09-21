class Veiculo:
    def __init__(self, modelo, placa, valor_diaria):
        self.set_modelo(modelo)
        self.set_placa(placa)
        self.set_valor_diaria(valor_diaria)

    def get_modelo(self):
        return self.__modelo

    def get_placa(self):
        return self.__placa

    def get_valor_diaria(self):
        return self.__valor_diaria

    def set_modelo(self, modelo):
        if not isinstance(modelo, str) or not modelo.strip():
            raise ValueError("O modelo não pode ser vazio.")
        self.__modelo = modelo.strip()

    def set_placa(self, placa):
        if not isinstance(placa, str) or not placa.strip():
            raise ValueError("A placa não pode ser vazia.")
        self.__placa = placa.strip().upper()

    def set_valor_diaria(self, valor_diaria):
        try:
            valor = float(valor_diaria)
        except (TypeError, ValueError):
            raise ValueError("O valor da diária deve ser numérico.")
        if valor <= 0:
            raise ValueError("O valor da diária deve ser maior que zero.")
        self.__valor_diaria = valor

    def calcular_aluguel(self, dias):
        if not isinstance(dias, int) or dias <= 0:
            raise ValueError("A quantidade de dias deve ser um inteiro maior que zero.")
        return self.__valor_diaria * dias

    def __str__(self):
        return (f"{self.__class__.__name__:<6} | Modelo: {self.__modelo:<15} "
                f"| Placa: {self.__placa:<8} | Diária: R$ {self.__valor_diaria:.2f}")


class Carro(Veiculo):
    TAXA_LIMPEZA = 50.00

    def __init__(self, modelo, placa, valor_diaria, portas):
        super().__init__(modelo, placa, valor_diaria)
        self.set_portas(portas)

    def get_portas(self):
        return self.__portas

    def set_portas(self, portas):
        try:
            portas = int(portas)
        except (TypeError, ValueError):
            raise ValueError("O número de portas deve ser um número inteiro.")
        if portas <= 0:
            raise ValueError("O número de portas deve ser maior que zero.")
        self.__portas = portas

    def calcular_aluguel(self, dias):
        return super().calcular_aluguel(dias) + Carro.TAXA_LIMPEZA

    def __str__(self):
        return super().__str__() + f" | Portas: {self.__portas}"


class Moto(Veiculo):
    DESCONTO = 0.10

    def __init__(self, modelo, placa, valor_diaria, cilindradas):
        super().__init__(modelo, placa, valor_diaria)
        self.set_cilindradas(cilindradas)

    def get_cilindradas(self):
        return self.__cilindradas

    def set_cilindradas(self, cilindradas):
        try:
            cilindradas = float(cilindradas)
        except (TypeError, ValueError):
            raise ValueError("As cilindradas devem ser um valor numérico.")
        if cilindradas <= 0:
            raise ValueError("As cilindradas devem ser maiores que zero.")
        self.__cilindradas = cilindradas

    def calcular_aluguel(self, dias):
        return super().calcular_aluguel(dias) * (1 - Moto.DESCONTO)

    def __str__(self):
        return super().__str__() + f" | Cilindradas: {self.__cilindradas:.0f}cc"


def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("  [Erro] Este campo não pode ficar em branco.")


def ler_inteiro(mensagem, minimo=None):
    while True:
        try:
            valor = int(input(mensagem))
            if minimo is not None and valor <= minimo:
                raise ValueError(f"O valor deve ser maior que {minimo}.")
            return valor
        except ValueError as e:
            msg = "Digite um número inteiro válido." if "invalid literal" in str(e) else str(e)
            print(f"  [Erro] {msg}")


def ler_float(mensagem, minimo=None):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if minimo is not None and valor <= minimo:
                raise ValueError(f"O valor deve ser maior que {minimo}.")
            return valor
        except ValueError as e:
            msg = "Digite um número válido." if "could not convert" in str(e) else str(e)
            print(f"  [Erro] {msg}")


def cadastrar_carro(frota):
    print("\n--- Cadastro de Carro ---")
    try:
        modelo = ler_texto("Modelo: ")
        placa = ler_texto("Placa: ")
        valor_diaria = ler_float("Valor da diária (R$): ", minimo=0)
        portas = ler_inteiro("Número de portas: ", minimo=0)
        carro = Carro(modelo, placa, valor_diaria, portas)
        frota.append(carro)
        print(f"Carro cadastrado com sucesso!\n{carro}")
    except ValueError as e:
        print(f"  [Erro] Não foi possível cadastrar o carro: {e}")


def cadastrar_moto(frota):
    print("\n--- Cadastro de Moto ---")
    try:
        modelo = ler_texto("Modelo: ")
        placa = ler_texto("Placa: ")
        valor_diaria = ler_float("Valor da diária (R$): ", minimo=0)
        cilindradas = ler_float("Cilindradas (cc): ", minimo=0)
        moto = Moto(modelo, placa, valor_diaria, cilindradas)
        frota.append(moto)
        print(f"Moto cadastrada com sucesso!\n{moto}")
    except ValueError as e:
        print(f"  [Erro] Não foi possível cadastrar a moto: {e}")


def listar_veiculos(frota):
    print("\n--- Frota Cadastrada ---")
    if not frota:
        print("Nenhum veículo cadastrado ainda.")
        return
    for i, veiculo in enumerate(frota, start=1):
        print(f"{i}. {veiculo}")


def calcular_alugueis(frota):
    print("\n--- Cálculo de Aluguel ---")
    if not frota:
        print("Nenhum veículo cadastrado ainda.")
        return

    dias = ler_inteiro("Quantidade de dias de aluguel: ", minimo=0)
    total_geral = 0.0
    print(f"\nResultado para {dias} dia(s):")
    for veiculo in frota:
        try:
            valor = veiculo.calcular_aluguel(dias)
            total_geral += valor
            print(f"  {veiculo} -> Total: R$ {valor:.2f}")
        except ValueError as e:
            print(f"  [Erro] Não foi possível calcular para {veiculo.get_placa()}: {e}")

    print(f"\nValor total da frota para {dias} dia(s): R$ {total_geral:.2f}")


def buscar_veiculo(frota):
    print("\n--- Busca de Veículo por Placa ---")
    if not frota:
        print("Nenhum veículo cadastrado ainda.")
        return
    placa = ler_texto("Digite a placa a buscar: ").strip().upper()
    encontrados = [v for v in frota if v.get_placa() == placa]
    if not encontrados:
        print(f"  [Aviso] Nenhum veículo encontrado com a placa '{placa}'.")
        return
    for v in encontrados:
        print(f"Encontrado: {v}")


def exibir_menu():
    print("\n" + "=" * 40)
    print("   SISTEMA DE ALUGUEL DE VEÍCULOS")
    print("=" * 40)
    print("1. Cadastrar Carro")
    print("2. Cadastrar Moto")
    print("3. Listar veículos")
    print("4. Calcular aluguel de toda a frota")
    print("5. Buscar veículo por placa")
    print("6. Sair")
    print("=" * 40)


def main():
    frota = []

    while True:
        exibir_menu()
        try:
            opcao = int(input("Escolha uma opção: ").strip())

            if opcao == 1:
                cadastrar_carro(frota)
            elif opcao == 2:
                cadastrar_moto(frota)
            elif opcao == 3:
                listar_veiculos(frota)
            elif opcao == 4:
                calcular_alugueis(frota)
            elif opcao == 5:
                buscar_veiculo(frota)
            elif opcao == 6:
                print("\nEncerrando o sistema. Até logo!")
                break
            else:
                raise IndexError("Opção fora do intervalo permitido (1 a 6).")

        except ValueError:
            print("  [Erro] Digite apenas números para escolher uma opção do menu.")
        except IndexError as e:
            print(f"  [Erro] {e}")
        except KeyboardInterrupt:
            print("\n\nOperação interrompida pelo usuário. Encerrando com segurança...")
            break
        except Exception as e:
            print(f"  [Erro inesperado] {e}")
        finally:
            input("\nPressione ENTER para continuar...")


if __name__ == "__main__":
    main()
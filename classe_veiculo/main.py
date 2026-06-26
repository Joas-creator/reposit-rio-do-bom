class Veiculo:
    def __init__(self, id_veiculo, fabricante, modelo, cor, ano, placa):
        self.id_veiculo = id_veiculo
        self.fabricante = fabricante
        self.modelo = modelo
        self.cor = cor
        self.ano = ano
        self.placa = placa

    def cartao_visita(self):
         print(f"\n{'-'*20} DADOS DO CARRO {'-' *20}\n")
         print(f"Fabricante: {self.fabricante}") 
         print(f"Modelo: {self.modelo}")
         print(f"Cor: {self.cor}")
         print(f"Ano: {self.ano}")
         print(f"Placa: {self.placa}")

    def exibir_dados(self):
        print(f"fabricante {self.fabricante}")   
        print(f"Modelo {self.modelo}")   
        print(f"Cor {self.cor}")   
        print(f"Ano {self.ano}")   
        print(f"Placa {self.placa}")   

def main():
    carro = Veiculo(fabricante= "", modelo= "", cor= "", ano= "", placa= "",)

    carro.fabricante = input("informe a fabricante: ").strip().capitalize()
    carro.modelo = input("Informe o modelo do veículo: ").strip().title()
    carro.cor = input("Informe a cor do veiculo: ").title()
    carro.ano = input("inform o ano de fsbricação: ").strip
    carro.placa = input("informe a placa do veículo: ").strip.upper()
    
if __name__=="__main__":
    main()
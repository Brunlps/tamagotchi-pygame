# Tamagotchi é um brinquedo virtual que simula um animal de estimação. 
# Ele tem atributos como nome, espécie, vida e energia. O usuário pode interagir 
# com o Tamagotchi realizando ações como brincar, dormir, acordar, lutar e comer. 
# Cada ação tem efeitos específicos na vida e energia do Tamagotchi.



class Tamagotchi:
    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie
        self.vida_max = 100
        self.vida_atual = self.vida_max
        self.energia_max = 200
        self.energia_atual = self.energia_max
        self.acordado = True

    def status(self):
        print(f"Nome: {self.nome}")
        print(f"Espécie: {self.especie}")
        print(f"Vida: {self.vida_atual}/{self.vida_max}")
        print(f"Energia: {self.energia_atual}/{self.energia_max}")
        print(f"Acordado: {'Sim' if self.acordado else 'Não'}")


    def brincar(self):
        # BRINCAR ( ) - GASTA ENERGIA (20) 
        if self.acordado and self.energia_atual >= 20:
            self.energia_atual -= 20
            print(f"{self.nome} está brincando! Energia atual: {self.energia_atual}")
        else:
            print(f"{self.nome} não pode brincar agora!")
            
    def dormir(self):
        # DORMIR ( ) - REGENERA ENERGIA (50)
        if self.acordado:
            self.energia_atual = min(self.energia_atual + 50, self.energia_max)
            print(f"{self.nome} está dormindo! Energia atual: {self.energia_atual}")
        else:
            print(f"{self.nome} já está dormindo!")



    # ACORDAR() - APENAS ACORDA
    def acordar(self):
        if not self.acordado:
            self.acordado = True
            print(f"{self.nome} acordou!")
        else:
            print(f"{self.nome} já está acordado!")



    def lutar(self):
    # LUTAR ( ) - GASTA ENERGIA (30) E GASTA VIDA (25)
        if self.acordado and self.energia_atual >= 30 and self.vida_atual > 25:
            self.energia_atual -= 30
            self.vida_atual -= 25
            print(f"{self.nome} está lutando! Energia atual: {self.energia_atual}, Vida atual: {self.vida_atual}")
        else:
            print(f"{self.nome} não pode lutar agora!")



    def comer(self):
    # COMER ( ) - REGENERA VIDA (20)
        if self.acordado:
            self.vida_atual = min(self.vida_atual + 20, self.vida_max)
            print(f"{self.nome} está comendo! Vida atual: {self.vida_atual}")
        else:
            print(f"{self.nome} não pode comer agora!")
        

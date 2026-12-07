import json
import os


class Pokemon:
    def __init__(self, nome: str, nivel: int, tipo: str = "Normal", hp: int = 100, brilhante: bool = False):
        self.nome = nome
        self.nivel = nivel
        self.tipo = tipo
        self.hp = hp
        self.brilhante = brilhante

    def subir_nivel(self, niveis: int = 1):
        """Aumenta o nível do Pokémon e incrementa seu HP."""
        if niveis > 0:
            self.nivel += niveis
            self.hp += niveis * 5

    def to_dict(self) -> dict:
        """Converte os atributos do objeto para um dicionário (para salvar em JSON)."""
        return {
            "nome": self.nome,
            "nivel": self.nivel,
            "tipo": self.tipo,
            "hp": self.hp,
            "brilhante": self.brilhante
        }

    @classmethod
    def from_dict(cls, dados: dict):
        """Cria uma instância de Pokemon a partir de um dicionário lido do JSON."""
        return cls(
            nome=dados["nome"],
            nivel=dados["nivel"],
            tipo=dados.get("tipo", "Normal"),
            hp=dados.get("hp", 100),
            brilhante=dados.get("brilhante", False)
        )

    def __str__(self) -> str:
        estrela = " ✨" if self.brilhante else ""
        return f"Nome: {self.nome}{estrela} | Nível: {self.nivel} | Tipo: {self.tipo} | HP: {self.hp}"


class GerenciadorEquipe:
    def __init__(self, arquivo_json: str = "equipe_pokemon.json"):
        self.arquivo_json = arquivo_json
        self.equipe: list[Pokemon] = []
        self.carregar_dados()

    def salvar_dados(self):
        """Salva a lista de Pokémons no arquivo JSON."""
        dados = [pokemon.to_dict() for pokemon in self.equipe]
        with open(self.arquivo_json, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)

    def carregar_dados(self):
        """Carrega os Pokémons do arquivo JSON ao iniciar o sistema."""
        if os.path.exists(self.arquivo_json):
            try:
                with open(self.arquivo_json, "r", encoding="utf-8") as arquivo:
                    dados = json.load(arquivo)
                    self.equipe = [Pokemon.from_dict(item) for item in dados]
            except (json.JSONDecodeError, KeyError):
                print("⚠️ Erro ao ler o arquivo JSON. Iniciando com equipe vazia.")
                self.equipe = []

    def cadastrar(self, pokemon: Pokemon):
        """CREATE: Adiciona um novo Pokémon à equipe."""
        self.equipe.append(pokemon)
        self.salvar_dados()
        print(f"✅ {pokemon.nome} foi adicionado à equipe!")

    def listar(self):
        """READ: Exibe todos os Pokémons cadastrados."""
        if not self.equipe:
            print("📭 A equipe está vazia no momento.")
            return
        print("\n--- 📋 EQUIPE POKÉMON ---")
        for i, p in enumerate(self.equipe, start=1):
            print(f"{i}. {p}")
        print("-------------------------\n")

    def atualizar(self, indice: int, novo_nome: str, novo_nivel: int):
        """UPDATE: Atualiza o nome e o nível de um Pokémon pelo índice."""
        if 0 <= indice < len(self.equipe):
            pokemon = self.equipe[indice]
            pokemon.nome = novo_nome
            pokemon.nivel = novo_nivel
            self.salvar_dados()
            print("🔄 Pokémon atualizado com sucesso!")
        else:
            print("❌ Pokémon não encontrado.")

    def excluir(self, indice: int):
        """DELETE: Remove um Pokémon da equipe pelo índice."""
        if 0 <= indice < len(self.equipe):
            removido = self.equipe.pop(indice)
            self.salvar_dados()
            print(f"🗑️ {removido.nome} foi removido da equipe.")
        else:
            print("❌ Pokémon não encontrado.")

    def maior_nivel(self):
        """Identifica e exibe o Pokémon com o maior nível."""
        if not self.equipe:
            print("📭 Nenhum Pokémon cadastrado para comparar.")
            return
        mais_forte = max(self.equipe, key=lambda p: p.nivel)
        print(f"\n🏆 Pokémon de maior nível: {mais_forte}\n")


def menu():
    sistema = GerenciadorEquipe()

    while True:
        print("=== GERENCIADOR DE EQUIPE POKÉMON ===")
        print("1. Cadastrar novo Pokémon")
        print("2. Listar todos os Pokémons")
        print("3. Atualizar nome e nível de um Pokémon")
        print("4. Excluir um Pokémon")
        print("5. Exibir Pokémon de maior nível")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            nome = input("Nome do Pokémon: ").strip()
            try:
                nivel = int(input("Nível atual: "))
                tipo = input("Tipo (ex: Fogo, Água, Elétrico): ").strip() or "Normal"
                hp = int(input("HP máximo (padrão 100): ") or 100)
                shiny_input = input("É Shiny/Brilhante? (s/n): ").strip().lower()
                brilhante = shiny_input == "s"

                novo_pokemon = Pokemon(nome, nivel, tipo, hp, brilhante)
                sistema.cadastrar(novo_pokemon)
            except ValueError:
                print("❌ Erro: Nível e HP devem ser números inteiros.")

        elif opcao == "2":
            sistema.listar()

        elif opcao == "3":
            sistema.listar()
            if sistema.equipe:
                try:
                    idx = int(input("Digite o número do Pokémon que deseja atualizar: ")) - 1
                    novo_nome = input("Novo nome: ").strip()
                    novo_nivel = int(input("Novo nível: "))
                    sistema.atualizar(idx, novo_nome, novo_nivel)
                except ValueError:
                    print("❌ Erro: Digite apenas números válidos.")

        elif opcao == "4":
            sistema.listar()
            if sistema.equipe:
                try:
                    idx = int(input("Digite o número do Pokémon que deseja excluir: ")) - 1
                    sistema.excluir(idx)
                except ValueError:
                    print("❌ Erro: Digite um número válido.")

        elif opcao == "5":
            sistema.maior_nivel()

        elif opcao == "0":
            print("👋 Encerrando o sistema. Dados salvos com segurança!")
            break

        else:
            print("⚠️ Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()

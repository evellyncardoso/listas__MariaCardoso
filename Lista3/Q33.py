class Pokemon:

    def __init__(self, numero, nome, tipo, nivel, hp):
        self.numero = numero
        self.nome = nome
        self.tipo = tipo
        self.nivel = nivel
        self.hp = hp

    def exibir_dados(self):
        return (
            f'#{self.numero:03d} | Nome: {self.nome} | Tipo: {self.tipo} | '
            f'Nível: {self.nivel} | HP: {self.hp}'
        )


class Pokedex:

    def __init__(self):
        # Dicionário usando o número da Pokédex como chave para evitar duplicatas
        self.pokemons = {}

    def cadastrar(self):
        print('\n--- CADASTRAR POKÉMON ---')
        try:
            numero = int(input('Número da Pokédex: '))
            if numero in self.pokemons:
                print('Erro: Já existe um Pokémon cadastrado com esse número!')
                return

            nome = input('Nome: ').strip()
            tipo = input('Tipo: ').strip()
            nivel = int(input('Nível: '))
            hp = int(input('Pontos de Vida (HP): '))

            novo_pokemon = Pokemon(numero, nome, tipo, nivel, hp)
            self.pokemons[numero] = novo_pokemon
            print(f'Sucesso: {nome} foi cadastrado na Pokédex!')
        except ValueError:
            print(
                'Erro: Número, Nível e HP devem ser valores numéricos inteiros.'
            )

    def consultar(self):
        print('\n--- CONSULTAR POKÉMON ---')
        try:
            numero = int(input('Digite o número da Pokédex para buscar: '))
            pokemon = self.pokemons.get(numero)

            if pokemon:
                print('Pokémon encontrado:')
                print(pokemon.exibir_dados())
            else:
                print('Pokémon não encontrado na Pokédex.')
        except ValueError:
            print('Erro: Digite um número válido.')

    def atualizar(self):
        print('\n--- ATUALIZAR POKÉMON ---')
        try:
            numero = int(input('Digite o número da Pokédex para atualizar: '))
            pokemon = self.pokemons.get(numero)

            if not pokemon:
                print('Pokémon não encontrado.')
                return

            print(f'Dados atuais: {pokemon.exibir_dados()}')
            print('Deixe em branco para manter o valor atual.')

            novo_nome = input(f'Novo nome ({pokemon.nome}): ').strip()
            novo_tipo = input(f'Novo tipo ({pokemon.tipo}): ').strip()
            novo_nivel = input(f'Novo nível ({pokemon.nivel}): ').strip()
            novo_hp = input(f'Novo HP ({pokemon.hp}): ').strip()

            if novo_nome:
                pokemon.nome = novo_nome
            if novo_tipo:
                pokemon.tipo = novo_tipo
            if novo_nivel:
                pokemon.nivel = int(novo_nivel)
            if novo_hp:
                pokemon.hp = int(novo_hp)

            print('Sucesso: Dados do Pokémon atualizados!')
        except ValueError:
            print('Erro: Nível e HP devem ser números inteiros.')

    def excluir(self):
        print('\n--- EXCLUIR POKÉMON ---')
        try:
            numero = int(input('Digite o número da Pokédex para excluir: '))
            if numero in self.pokemons:
                removido = self.pokemons.pop(numero)
                print(
                    f'Sucesso: {removido.nome} (#{numero:03d}) foi removido da'
                    ' Pokédex.'
                )
            else:
                print('Pokémon não encontrado.')
        except ValueError:
            print('Erro: Digite um número válido.')

    def listar(self):
        print('\n--- LISTA DE POKÉMON NA POKÉDEX ---')
        if not self.pokemons:
            print('A Pokédex está vazia.')
            return

        # Ordena os Pokémon pelo número da Pokédex antes de exibir
        for numero in sorted(self.pokemons.keys()):
            print(self.pokemons[numero].exibir_dados())


def main():
    pokedex = Pokedex()

    while True:
        print('\n====================')
        print('      POKÉDEX       ')
        print('====================')
        print('0 - Sair')
        print('1 - Cadastrar Pokémon')
        print('2 - Consultar Pokémon')
        print('3 - Atualizar Pokémon')
        print('4 - Excluir Pokémon')
        print('5 - Listar Pokémon')
        print('====================')

        opcao = input('Escolha uma opção: ').strip()

        if opcao == '0':
            print('Encerrando a Pokédex. Até logo!')
            break
        elif opcao == '1':
            pokedex.cadastrar()
        elif opcao == '2':
            pokedex.consultar()
        elif opcao == '3':
            pokedex.atualizar()
        elif opcao == '4':
            pokedex.excluir()
        elif opcao == '5':
            pokedex.listar()
        else:
            print('Opção inválida! Tente novamente.')


if __name__ == '__main__':
    main()

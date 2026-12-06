while True:
    print("\n--- CONVERSOR DE TEMPERATURAS ---")
    print("1 - Celsius para Fahrenheit")
    print("2 - Celsius para Kelvin")
    print("3 - Fahrenheit para Celsius")
    print("4 - Fahrenheit para Kelvin") 
    print("5 - Kelvin para Celsius")
    print("6 - Kelvin para Fahrenheit")

    opcao = input("\nEscolha o número da conversão desejada: ")

    if opcao in ["1", "2", "3", "4", "5", "6"]:
        temp = float(input("Digite a temperatura a ser convertida: "))

        if opcao == "1":
            resultado = (temp * 9/5) + 32
            print(f"Resultado: {temp}°C equivalem a {resultado:.2f}°F")
        elif opcao == "2":
            resultado = temp + 273.15
            print(f"Resultado: {temp}°C equivalem a {resultado:.2f} K")
        elif opcao == "3":
           resultado = (temp - 32) * 5/9
           print(f"Resultado: {temp}°F equivalem a {resultado:.2f}°C")
        elif opcao == "4":
           resultado = (temp - 32) * 5/9 + 273.15
           print(f"Resultado: {temp}°F equivalem a {resultado:.2f} K")
        elif opcao == "5":
           resultado = temp - 273.15
           print(f"Resultado: {temp} K equivalem a {resultado:.2f}°C")
        elif opcao == "6":
           resultado = (temp - 273.15) * 9/5 + 32
           print(f"Resultado: {temp} K equivalem a {resultado:.2f}°F")
        else:
           print("Opção inválida! Tente novamente.")

                                                                                                                                                                                                                                                               # Pergunta de controle do laço
        continuar = input("\nDeseja realizar uma nova conversão? (S/N): ").strip().upper()
        if continuar != "S":
            print("Programa encerrado.")
            break

if _name_  == "_main_":
   converter_temperatura()

lista_compras = []

while True:
    print("\nLista atual:", lista_compras)

    if len(lista_compras) == 0:
        add = input("Adicione os itens (separe por vírgula): ").title().strip()
        itens = [item.strip() for item in add.split(",")]

        for item in itens:
            if item not in lista_compras:
                lista_compras.append(item)

    else:
        add_rem = input("Deseja adicionar ou remover? (add/rem): ").lower()

        if add_rem == "add":
            add = input("Adicione os itens (separe por vírgula): ").title().strip()
            itens = [item.strip() for item in add.split(",")]

            for item in itens:
                if item in lista_compras:
                    print(f"{item} já existe")
                else:
                    lista_compras.append(item)

        elif add_rem == "rem":
            rem = input("Remova os itens (separe por vírgula): ").title().strip()
            itens = [item.strip() for item in rem.split(",")]

            for item in itens:
                if item in lista_compras:
                    lista_compras.remove(item)
                else:
                    print(f"{item} não existe")

        else:
            print("Comando inválido!")

    final = input("Deseja finalizar? (s/n): ").lower()
    if final == "s":
        print("\nLista final:", lista_compras)
        break
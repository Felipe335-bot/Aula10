lst_vendas = []
resposta = 's'
venda = 1
tentativa = 1

while resposta != 'n':
    try:
        valor = float(input(f'Informe a {venda} venda: '))
    except ValueError:
        print('informe apenas numeros!')
    except KeyboardInterrupt:
        print('\nUsuario encerrou!')
        break
    else:
        lst_vendas.append(valor)
        resposta = input('Quer continuar [S/N] ?')[0].lower()
        venda += 1
    finally:
        print(f'tentativa {tentativa}')
        tentativa += 1

print(f'vendas registradas {lst_vendas}')
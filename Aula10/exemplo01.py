def calcula_atingimento(v, m):
    r = v / m
    return r * 100


for num in range(1, 4):
    try:
        venda = float(input('informe o valor da venda: '))
        meta = float(input('informe a meta: '))
        resultado = calcula_atingimento(venda, meta)
        
    except ValueError:
        print('\n ERRO!! DIGITE APENAS NUMEROS!')
    except ZeroDivisionError:
        print('\n ERRO!! A META NAO PODE SER 0!')
        exit()
    except KeyboardInterrupt:
        print('Operação finalizada pelo usuario!')
    else:
        print(f'resultado: {resultado}%')
    finally:
        print('operação finalizada')



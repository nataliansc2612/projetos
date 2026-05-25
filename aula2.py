# Condicionais
# if, elif e else
'''
Vamos sair hoje?
Se eu terminar meu trabalho aqui, eu consigo.
'''
trabalho_terminado = True
if trabalho_terminado == True:
    print('Vamos sair.')
else: print('Não posso sair.')

'''
Você consegue me ajudar a mover essas caixas lá para fora hoje a tarde?
Se eu estiver livre, sim. Mas, se não der pede para meu irmão te ajudar.
'''
estou_livre = False
if estou_livre == True:
    print('Ok, posso ajudar hoje sim!')
else:
    print('Peça para meu irmão te ajudar.')

'''
Eu cheguei atrasado na aula, ainda posso entrar?
Se essa não for sua terceira vez chegando atrasado, então pode sim, caso contrário irá levar uma suspensão.
'''
numero_de_atrasos = 2
if numero_de_atrasos >= 3:
    print('Você está suspenso')
elif numero_de_atrasos == 1:
    print('Pode entrar, porém caso sed atrase mais 2 vezes, será suspenso.')
elif numero_de_atrasos == 2:
    print('Pode entrar, porém caso se atrase mais 1 vez, serásuspenso.')
else:
    print('Pode entrar.')

# Encontre o maior entre 2 números
primeiro_valor = input('Digite o 1º valor:')
segundo_valor = input('Digite o 2º valor:')

if int(primeiro_valor) > int(segundo_valor):
    print('O primeiro valor é maior!')
else:
    print('O segundo valor é maior!')

    
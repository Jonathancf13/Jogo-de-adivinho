from random import randint

#começo do jogo: 
lista_de_sorteio = randint(0,5)
user= int(input("Vamos jogar um jogo, tente advinhar qual o numero sorteado: "))

#definindo as regras: 
if user > 5: 
    print("Esse valor está acima dos valores do jogo.")

elif lista_de_sorteio != user: 
   print(f"Que azar, tente advinhar novamente, o numero era {lista_de_sorteio}")

else:
    print("Parabéns, você acertou o valor exato")
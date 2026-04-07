    #Defina a função 
def calculate():
    operation = input("""
Digite a operação matemática que deseja realizar: 
+ for adição  
- for subtração
* for multiplicação
/ for divisão
** for potência
% for módulo      
""")
    #Não se esqueça de adicionar mais instruções condicionais para resolver problemas de potência e módulo.
    number_1 = int(input("Enter your first number: "))
    number_2 = int(input("Enter your second number: "))

    if operation == "+":
        print("{} + {} = ".format(number_1, number_2))
        print(number_1 + number_2)

    elif operation == "-":
        print("{} - {} = ".format(number_1, number_2))
        print(number_1 - number_2)

    elif operation == "*":
        print("{} * {} = ".format(number_1, number_2))
        print(number_1 * number_2)

    elif operation == "/":
        print("{} / {} = ".format(number_1, number_2))
        print(number_1 / number_2)

    elif operation == "**":
        print("{} ** {} = ".format(number_1, number_2))
        print(number_1 ** number_2)

    elif operation == "%":
        print("{} % {} = ".format(number_1, number_2))
        print(number_1 % number_2)

    else:
        print("Voce não digitou um operador válido. Por favor, execute o programa novamente.")
   
   #Defina a função again() para perguntar ao usuário se ele deseja usar a calculadora novamente.
    again()

def again():
    #Receba a opiniao do usuário
    calc_again = input("""
Deseja usar a calculadora novamente? 
Please Y or N.
""")
    #Se o usuário digitar Sim, execute a função calcule()
    if calc_again.upper() == "Y":
        calculate()
    #Se o usuário digitar Não, despeça-se dele e encerre o programa.
    elif calc_again.upper() == "N":
        print("Até mais tarde.")
    #Se o usuãrio digitar outra tecla, execute a função novamente.
    else:
        again()
   #Chame calcule() fora da função
calculate()
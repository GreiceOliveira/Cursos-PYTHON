password_file = open("SecretPasswordfile.txt")
secret_password = password_file.read()
print("Enter your password.")
typed_password = input()
if typed_password == secret_password:
    print("Access granted")
    if secret_password == "12345":
        print("That password is one that an idiot puts on their luggage.")
else:
    print("Access denied")



#1 O arquivo SecretPasswordFile.txt é aberto 
#2 A senha secreta nele contida é lida 
#3 o usuario é solicitado a inserir uma senha (pelo teclado)
#4 Essas duas senhas ão comparadas
#5 Se forem iguais, o programa  imprime "Acesso concedido" na tela
#6 Depois, o programa verifica se a senha é 12345
#7 E sugere que escolha pode não swe a melhor para uma senha 
#8 Se as senhas forem diferentes, o programa imprime "Acesso negado" na tela
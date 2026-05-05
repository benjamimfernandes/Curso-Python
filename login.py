login_usuario = input("Digite o usuário:")
    
senha_digitada = input("Digite a senha do usuário:")

if login_usuario == "admin":
    print("Login aceito!")
else:
    print("Login Incorreto!")
if login_usuario == "admin":
        if senha_digitada == "1234":
            print("Acesso ao sistema liberado.") 
        else:
            print("Usuáruio ou senha incorreto.")
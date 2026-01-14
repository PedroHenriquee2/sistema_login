import hashlib
from getpass import getpass
import os

def gerar_hash(senha):
    return hashlib.sha256(senha.encode()).hexdigest()

def carregar_usuarios():
    usuarios = {}
    if os.path.exists("usuarios.txt"):
        with open("usuarios.txt", "r") as arquivo:
            for linha in arquivo:
                usuario, hash_senha = linha.strip().split(";")
                usuarios[usuario] = hash_senha
    return usuarios

def salvar_usuarios(usuarios):
    with open("usuarios.txt", "w") as arquivo:
        for usuario, hash_senha in usuarios.items():
            arquivo.write(f"{usuario};{hash_senha}\n")

usuarios = carregar_usuarios()

print("=== SISTEMA DE LOGIN ===")

while True:
    print("\n1 - Registrar nova conta")
    print("2 - Fazer login")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\n--- REGISTRAR NOVA CONTA ---")
        usuario = input("Novo usuário: ")
        senha = getpass("Nova senha: ")

        if usuario in usuarios:
            print("Usuário já existe.")
        else:
            usuarios[usuario] = gerar_hash(senha)
            salvar_usuarios(usuarios)
            print("Conta criada com sucesso!")

    elif opcao == "2":
        print("\n--- LOGIN ---")
        usuario = input("Usuário: ")
        senha = getpass("Senha: ")

        senha_hash = gerar_hash(senha)

        if usuario in usuarios and usuarios[usuario] == senha_hash:
            print("Login realizado com sucesso!")
        else:
            print("Credenciais inválidas.")

    elif opcao == "3":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida. Tente novamente.")

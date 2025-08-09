import paramiko  #
import sys       
import getpass   
import time     

HOST = input("Host >>  ")
USER = input("User >>  ")     
PASSWD = getpass.getpass("Senha SSH >>  ")

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())  # Aceita automaticamente chaves de hosts desconhecidos

try:
    client.connect(HOST, username=USER, password=PASSWD)          
    channel = client.invoke_shell() # Inicia um shell interativo na sessão SSH
    channel.settimeout(0)  # Define o timeout do canal 

    print('Shell iniciada...')

   
    while True:
        command = input("$ ")  
        if command.lower() in ("exit", "sair"): 
            break
        channel.send(command + "\n")
        while True:
            if channel.recv_ready():  # Verifica se há dados para receber
                output = channel.recv(4096).decode("utf-8") 
                sys.stdout.write(output) # Escreve a saída no terminal local
            else:
                time.sleep(0.05)  
                break
except Exception as e:
    print(f"Erro: {e}")
finally:
    try:
        if 'channel' in locals():
            channel.close()
        client.close()
    except Exception:
        pass

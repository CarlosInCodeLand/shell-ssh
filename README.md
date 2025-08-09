# SSH Client Shell

Este projeto é um cliente SSH interativo em Python, que permite conectar-se a um servidor remoto via SSH, enviar comandos e visualizar as respostas diretamente pelo terminal.

## Funcionalidades
- Conexão a qualquer host SSH informando IP, usuário e senha.
- Shell interativo: envie comandos e veja as respostas em tempo real.
- Fechamento seguro da conexão.
- Tratamento básico de erros.

## Requisitos
- Python 3.7+
- Biblioteca `paramiko`

## Instalação
1. **Clone o repositório ou copie os arquivos para sua máquina.**
2. **(Opcional) Crie um ambiente virtual:**
   ```bash
   python3 -m venv env
   source env/bin/activate
   ```
3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

## Uso
Execute o script principal:
```bash
python shell-ssh.py
```
Você será solicitado a informar:
- Host (IP ou domínio do servidor SSH)
- Usuário
- Senha (entrada oculta)

Após a conexão, digite comandos normalmente. Para sair, use `exit` ou `sair`.

## Exemplo
```
Host >> 127.0.0.1
User >> admin
Senha SSH >> *******
Shell iniciada...
$ ls
$ whoami
$ exit
```

## Observações de Segurança
- **Nunca compartilhe sua senha SSH.**
- O script aceita qualquer chave de host automaticamente (AutoAddPolicy), o que é prático para testes, mas não recomendado para produção.
- Para maior segurança, utilize autenticação por chave SSH ao invés de senha.

## Licença
Este projeto é apenas para fins educacionais.

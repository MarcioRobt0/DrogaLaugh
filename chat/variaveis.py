import os

# Endereço do servidor de chat. Padrão: a própria máquina.
# Para usar em rede, defina CHAT_HOST (ex.: export CHAT_HOST=192.168.0.10).
HOST = os.environ.get('CHAT_HOST', '127.0.0.1')
PORT = int(os.environ.get('CHAT_PORT', 7001))
ADDR = (HOST, PORT)
NOME_ADMIN = "funcionario"
NOME_CLIENTE = "usuario"
TOTAL_USUARIOS = 5
MENSAGEM_ATENDIMENTO_INDISPONIVEL = "Atendimento indisponível no momento. Por favor, tente mais tarde."
BUFFER_SIZE = 1024

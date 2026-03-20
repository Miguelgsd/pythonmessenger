import socket
import sys
import pyfiglet

titulo = pyfiglet.figlet_format("Messenger", font="slant")
print(titulo)
print("-"*50)
print("AVISO: lembre-se de externalizar a porta para criar conexoes publicas")
print("\nO que deseja fazer?\n[1] Abrir uma porta   [2] Conectar a uma porta")
entrada = int(input(">"))

if entrada == 1:
	server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

	try:
	        porta_server = int(input("Qual porta deseja abrir? "))
	        server.bind(("0.0.0.0", porta_server))
	        server.listen(5)
	        print("listening...")

	        client_socket, address = server.accept()
	        print("Received from:" + address[0])

	        while True:
	                data = client_socket.recv(1024).decode()
	                print("Mensagem: ", data)
	                mensagem_server = input("Digite uma mensagem: ")
	                mensagem_server = mensagem_server.encode()
	                client_socket.send(mensagem_server)
	                if str(mensagem_server) == "sair" or str(data) == "sair":
	                        break
	                        server.close


	except Exception as error:
	        print("Erro: ", error)
	        server.close()

elif entrada == 2:
	client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

	try:
		ip_connect = str(input("Em qual IP deseja se conectar? "))
		porta_connect = int(input("Em qual porta deseja se conectar? "))
		client.connect((ip_connect, porta_connect))
		while True:
			
			mensagem_client = input("Digite uma mensagem: ")
			mensagem_client = mensagem_client.encode()
			client.send(mensagem_client)
			pacotes_recebidos = client.recv(1024).decode()
			print(pacotes_recebidos)

	except Exception as error:
		print("Um erro ocorreu: ", error)

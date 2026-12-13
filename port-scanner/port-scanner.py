import threading
import socket
from concurrent.futures import ThreadPoolExecutor

kilit = threading.Lock()
havuz = ThreadPoolExecutor(max_workers=100)

def port_tara(ip,port):
    sock = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
    sock.settimeout(1)
    baglanti = sock.connect_ex((ip, port))

    try:
        servis = socket.getservbyport(port)
    except OSError:
        servis = "Servis Bulunamadı"

    if(baglanti == 0):
        with kilit:
            print("Port Açık",port, "Servis = ",servis)
    else:
        with kilit:
            print("Port Kapalı",port,servis)
    sock.close()

def main():

    while True:
        ip = input("IP giriniz: ")
        try:
            socket.gethostbyname(ip)
            break
        except socket.gaierror:
            print(ip, "adresi geçersiz")
            
    
    bas_port = int(input("Başlangıç Portu Giriniz : "))
    bit_port = int(input("Bitiş Portu Giriniz : "))
    print("-------Tarama Başladı-------")

    with havuz:
        for i in range(bas_port,bit_port+1):
            havuz.submit(port_tara, ip, i)

    print("-------Tarama Bitti-------")

if __name__ == '__main__':
    main()
import socket
import struct
from dnslib import DNSRecord

HOST = "0.0.0.0"
PORT = 53


# DNS_TYPES = {1:'A', 2:'NS', 5:'CNAME', 6:'SOA', 10:'NULL', 12:'PTR', 13:'HINFO',
#                     15:'MX', 16:'TXT', 17:'RP', 18:'AFSDB', 24:'SIG', 25:'KEY',
#                     28:'AAAA', 29:'LOC', 33:'SRV', 35:'NAPTR', 36:'KX',
#                     37:'CERT', 38:'A6', 39:'DNAME', 41:'OPT', 42:'APL',
#                     43:'DS', 44:'SSHFP', 45:'IPSECKEY', 46:'RRSIG', 47:'NSEC',
#                     48:'DNSKEY', 49:'DHCID', 50:'NSEC3', 51:'NSEC3PARAM',
#                     52:'TLSA', 53:'HIP', 55:'HIP', 59:'CDS', 60:'CDNSKEY',
#                     61:'OPENPGPKEY', 62:'CSYNC', 63:'ZONEMD', 64:'SVCB',
#                     65:'HTTPS', 99:'SPF', 108:'EUI48', 109:'EUI64', 249:'TKEY',
#                     250:'TSIG', 251:'IXFR', 252:'AXFR', 255:'ANY', 256:'URI',
#                     257:'CAA', 32768:'TA', 32769:'DLV'}


#Helpers
def recv_complete(sock: socket.socket, n: int) -> bytes:
    buf = bytearray()
    print(n)
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise EOFError(f"Connection Closed!")
        buf.extend(chunk)

    return bytes(buf)
    

def read_dns_tcp_message(sock: socket.socket) -> bytes:
    (msg_len,) = struct.unpack("!H", recv_complete(sock, 2))
    print(msg_len)
    if msg_len == "0":
        raise ValueError("Empty TCP Message!")

    return recv_complete(sock, msg_len)
    

def send_dns_tcp_message(sock: socket.socket, msg):
    try:
        sock.sendall(struct.pack("!H", len(msg)) + msg)
        return True

    except Exception as e:
        raise ValueError(f"Communication Error: {e}")
        return False
    
    

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)

print(f"Listening to the port {PORT}...")

while True:
    try:
        client_sock, client_address = server.accept()
        print(f"{client_address} Connected!")
        client_sock.settimeout(10)

        client_data = read_dns_tcp_message(client_sock)
        print(client_data)

        request = DNSRecord.parse(client_data)
        print(request)

        with open("request.bin", "wb") as file:
            file.write(client_data)

        print(request.header.id)
        print(request.header.q)
        print(request.header.a)
        print(request.header.auth)
        print(request.header.ar)
        print(request.ar)
        # print(request.question())
        # print(request.rr)
    
    except Exception as e:
        print(e)

    


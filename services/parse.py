from dnslib import QTYPE, CLASS


class DNSRequest():
    def __init__(self):
        self.header = list()
        self.questions = list()
        self.edns = set()

    def Header(self, request):
        # print(request.header.id, "Header ID")
        # print(request.header.opcode, "Header OpCode")
        # print(request.header.a, "Header A")
        # print(request.header.q, "Header Q")
        # print(request.header.ar, "Header AR")
        # print(request.header.auth, "Header Auth")

        payload = { 
            "id": request.header.id,
            "opcode": request.header.opcode,
            "a": request.header.a,
            "q": request.header.q,
            "ar": request.header.ar,
            "auth": request.header.auth
            }
        self.header.append(payload)

        return self.header


    def Question(self, request):
        for q in request.questions:
            # print(q.qname, q.qtype, q.qclass, "From Questions")

            payload = {
                "qname": str(q.qname).rstrip("."),
                "qtype": q.qtype,
                "str_qtype": QTYPE.get(q.qtype),
                "qclass": q.qclass,
                "str_qclass": CLASS.get(q.qclass),
                "idna": q.qname.idna().rstrip("."),
                "label": q.qname.label,
                "main_label": q.qname.label[0].decode(),
                "tld_label": q.qname.label[1].decode()
                }

            self.questions.append(payload)

        return self.questions


    def EDNS(self, request):
        for ar in request.ar:
            print(ar, "From EDNS")



class Pagamento:
    def processar_pagamento(self):
        pass

class PagamentoPix(Pagamento):
    def __init__(self, pix):
        self.pix = pix
        super().__init__()

    def processar_pagamento(self):
        print("Pagamento efetuado com PIX")


class PagamentoCartao(Pagamento):
    def __init__(self, cartao):
        self.cartao = cartao
        super().__init__()

    def processar_pagamento(self):
            print("Pagamento efetuado com cartão")


class PagamentoBoleto(Pagamento):
    def __init__(self, boleto):
        self.boleto = boleto
        super().__init__()

    def processar_pagamento(self):
            print("Pagamento efetuado com boleto")
            

pix = PagamentoPix("Pagamento efetuado com PIX")
cartao = PagamentoCartao("Pagamento efetuado com cartão")
boleto = PagamentoBoleto("Pagamento efetuado com boleto")

pix.processar_pagamento()
cartao.processar_pagamento()
boleto.processar_pagamento()
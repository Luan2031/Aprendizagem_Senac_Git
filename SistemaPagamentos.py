from abc import ABC, abstractmethod

class Pagamento(ABC):

    @abstractmethod
    def processar_pagamento(self):
        pass


class PagamentoCartao(Pagamento):

    def processar_pagamento(self):
        return "Pagamento realizado com cartão."


class PagamentoPix(Pagamento):

    def processar_pagamento(self):
        return "Pagamento realizado via Pix."

cartao = PagamentoCartao()
pix = PagamentoPix()

print(cartao.processar_pagamento())
print(pix.processar_pagamento())
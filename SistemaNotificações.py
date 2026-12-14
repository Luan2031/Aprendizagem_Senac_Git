from abc import ABC, abstractmethod

class Notificacao(ABC):
    def __init__(self):
        super().__init__()

    @abstractmethod
    def enviar(self):
        pass

class NotificacaoEmail(Notificacao):
    def __init__(self, email):
        super().__init__()
        self.email = email

    def enviar(self):
        return "Notificação do Email"


class NotificacaoSMS(Notificacao):
    def __init__(self, sms):
        super().__init__()
        self.sms = sms

    def enviar(self):
        return "Notificação do SMS"


class NotificacaoPush(Notificacao):
    def __init__(self, push):
        super().__init__()
        self.push = push

    def enviar(self):
        return "Notificação do Push"

notificacaoemail = NotificacaoEmail("robertogames337@gmail.com")
notificacaosms = NotificacaoSMS("6199235865")
notificacaopush = NotificacaoPush("aplicativo")

print(notificacaoemail.enviar())
print(notificacaosms.enviar())
print(notificacaopush.enviar())
import math

LIMITE_DIARIA = 720
VALOR_DIARIA = 50.00

HORA_BASE = 60
VALOR_HORA_BASE = 10.00
ADICIONAL = 5.00
MINUTOS_HORA = 60

def calcular_valor(minutos):

   if minutos > LIMITE_DIARIA:
      return VALOR_DIARIA

   if minutos <= HORA_BASE:
      return VALOR_HORA_BASE
   else:
      horas_cobradas = math.ceil(minutos / MINUTOS_HORA)
      horas_adicionais = horas_cobradas - 1
      valor_final = VALOR_HORA_BASE + (horas_adicionais * ADICIONAL)
      return valor_final

print('----------SISTEMA DE COBRANÇA --------------')

tempo_informado = input('Tempo de permanência (ex:2h30):')
horas, minutos = tempo_informado.split('h')
tempo_total = (int(horas) * 60+ int(minutos))

total = calcular_valor(tempo_total)

print(f'O valor  total a pagar: {total:.2f} ')


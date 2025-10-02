from model import data_user # module
from model import razor_cvc_check as razor_cvc
from model import razor_card_cheak as razor_card

num = input("Номер карты: ").replace(" ", "")
name = input("Имя держателя карты: ").title() # wait input data name
cvc = input("CVV/CVC: ").replace(" ", "")
user1 = data_user()
user1.set_data(num, name, cvc)

# print
print(" \n" * 4)
user1.get_data()
print(razor_cvc(cvc))
print(razor_card(num)) 





























#  TRANSLATE WORD
# wait - ждать 
# space - пробел
# every - каждый (например - (каждый символ))
# symbol - символ
# variable - переменная или хранилище
# keep - хранить/держать/
# save-ing - сохранить/сохранение (сохранение чего либо)
# quantity - количество
# select - выбирать
# first - первый/ближайший к первому (от начала)
# correct/right - привильный
# check - проверка
# condition - условие 
# result - результат 
# conclusion - вывод
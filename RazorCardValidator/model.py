# ↓↓↓ variable keep-  error ||or|| right input data ||or|| name banks ↓↓↓
error1 = "Ошибочный СVC, повторите попытку ввода!"
error2 = "Номер банковской карты неверный. Повторите попытку ввода!"
error3 = "Банк карты не определен."

rightcvc = "Вернный CVC"
rightnum = "Номер банковской карты верный!"

bankcard1 = " Карта - Пенсионная МИР» или «МИР Сбербанка России»"
bankcard2 = " Карта - Сбербанка Visa или Дебетовая карта «Аэрофлот» " 

def razor_len(data): # razor len
    return len(data)
    # print only metod "len"

def razor_number_check(num): # DELETE, ПЕРЕНЕСЕНО В def razorcardcheak(card)
    # delete all space in variable (num)
    if razor_len(num) == 16:
        return num
    else:
        return error2 
    # print "num" or "error2"

def razor_name_check(name): # DELETE, ПЕРЕНЕСЕНО В MAIN.PY
    return name.title() # делает первые буквы начала каждого слова заглавными
    # print only "name" 

def razor_cvc_check(cvc):  # проверка cvc 
    if razor_len(cvc) == 3:
        return rightcvc
    else:
        return error1
    # print "cvc" or "error1"

def razor_card_cheak(card): # определение банка
    if card[:2] == "22" and razor_len(card) == 16:
        return rightnum, bankcard1
    elif card[:4] == "4276" and razor_len(card) == 16:
        return rightnum, bankcard2
    elif razor_len(card) != 16:
        return error2
    elif card[:2] != "22" and card[:4] != "4276":
        return error3
    # print "card" or "error3"

class data_user: # data card user
    number = None
    name = None
    cvc = None

    def set_data(self, number, name, cvc):
        self.number = number
        self.name = name
        self.cvc = cvc

    def get_data(self):
        print(" Номер карты: ",self.number,"\n","Имя держателя карты: ",self.name,"\n","CVV/CVC: ",self.cvc)
        # user1 = data_user()
        # # user1.set_data(1 ,2 ,3)
        # # user1.get_data
        # # cat2 = data_user()

import string
import random

def parola_kontrol():

    karar = int(input("Rastgele Oluşturmak İçin 1, Kendiniz Oluşturmak İçin 2 : "))

    if karar == 1:
        hane_sayi = int(input("Şifre Kaç Hane Olacak ? : "))
        randompw(hane_sayi)
    elif karar == 2:
        parola = input("Sifrenizi Giriniz ")
        sizinti_kontrol(parola)
        buyukvar = False
        kucukvar = False
        ozelvar = False
        sayivar = False
        for karakter in parola:
            if karakter.isupper():
                buyukvar = True
            elif karakter.islower():
                kucukvar = True
            elif not karakter.isalnum():
                ozelvar = True
            elif karakter.isdigit():
                sayivar = True
        
        if buyukvar and kucukvar and ozelvar and sayivar:
            print("Şifreniz : ", parola, " Uygundur")
        else:
            print("Şifreniz : ", parola, " Uygun Değildir")
    
def sizinti_kontrol(parola):
    leaked = ["123456","qwerty","PASSWORD","password"]
    if parola in leaked:
        print("Zayıf")

def randompw(uzunluk):
    kume = (random.choice(string.ascii_uppercase) +#amacımız 4 adet karakteri garanti etmek
            random.choice(string.ascii_lowercase) +
            random.choice(string.digits) + 
            random.choice(string.punctuation)
            )
    havuz = (string.ascii_uppercase +
            string.ascii_lowercase +
            string.digits +
            string.punctuation)
    parola = kume

    for i in range (uzunluk-len(kume)):#4 karakterimiz zaten random choice dan geliyor
       parola += random.choice(havuz)
    print(parola)
    return parola
        

parola_kontrol()
    


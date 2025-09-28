# mesinatm.py

import programatm

print("MENU \n1. Setor Tunai \n2. Transfer\n3. Tarik Tunai \n4. Cek Saldo \n5. Keluar")

pin = 1234
saldo = 2000000
input_pin = pin

while True:
    menu = int(input("Silahkan Pilih Menu (1/2/3/4/5): "))
    if menu == 1:
        saldo = programatm.setor_tunai(pin, saldo, input_pin)
    elif menu == 2:
        saldo = programatm.transfer(pin, saldo, input_pin)
    elif menu == 3:
        saldo = programatm.tarik_tunai(pin, saldo, input_pin)
    elif menu == 4:
        saldo = programatm.cek_saldo(pin, saldo, input_pin)
    elif menu == 5:
        print("Terima Kasih Telah Menggunakan Jasa Kami")
        break
    else:
        print("Menu tidak tersedia")

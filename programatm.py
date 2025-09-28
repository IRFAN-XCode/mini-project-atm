# mesinatm.py (main program)

# programatm.py

pin = 1234
limit = 1000000

def cek_saldo(pin, saldo, input_pin):
    if input_pin == pin:
        print(f"Saldo Anda Sekarang Rp{saldo}")
    else:
        print("PIN Salah")
        
def setor_tunai(pin, saldo, input_pin):
    if input_pin == pin:
        jumlah = int(input("Masukkan nominal: "))
        if jumlah <= limit:
            saldo += jumlah
            print(f"Setoran berhasil! Saldo anda sekarang: {saldo}")
        else:
            print("Melebihi batas limit")
    else:
        print("PIN Salah")
    return saldo

def transfer(pin, saldo, input_pin):
    if input_pin == pin:
        nominal = int(input("Masukkan nominal uang yang ingin ditransfer: "))
        if nominal <= limit:
            penerima = input("Masukkan No. Rekening Penerima: ")
            saldo -= nominal
            print(f"Transfer berhasil ke {penerima}!\nSaldo anda sekarang: {saldo}")
        else:
            print("Melebihi batas limit transfer")
    else:
        print("Pin salah")
    return saldo

def tarik_tunai(pin, saldo, input_pin):
    if input_pin == pin:
        nominal = int(input("Masukkan nominal uang yang ingin ditarik: "))
        if nominal <= limit:
            saldo -= nominal
            print(f"Penarikan berhasil!\nSaldo anda sekarang: {saldo}")
        else:
            print("Melebihi batas limit penarikan")
    else:
        print("Pin salah")
    return saldo




       
       


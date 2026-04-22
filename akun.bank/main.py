from akun_bank import AkunBank

akun1 = AkunBank("001","Budi",200000)
akun2 = AkunBank("003","Almira",500000)

print(akun1.tarik_tunai(300000))
print(akun2.transfer(akun1, 200000))
print(akun1.tarik_tunai(100000))

print(akun1.cek_saldo())
print(akun2.cek_saldo())
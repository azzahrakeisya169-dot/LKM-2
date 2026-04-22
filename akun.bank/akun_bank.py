class AkunBank:
    def __init__(self, nomor, pemilik, saldo_awal):
        self.nomor = nomor 
        self.pemilik = pemilik
        self.saldo = saldo_awal
        self.riwayat = []

    def cek_saldo(self):
        return f"Saldo {self.pemilik}: Rp{self.saldo}"
    
    def tarik_tunai(self, jumlah):
        if jumlah <= 0:
            return "Jumlah harus lebih dari 0!"
        
        if jumlah <= self.saldo:
            self.saldo -= jumlah
            self.riwayat.append(f"Tarik: -Rp{jumlah}")
            return f"{self.pemilik} menarik Rp{jumlah}"
        else:
            return "Saldo tidak cukup!"
  
    def transfer(self, tujuan, jumlah):
        if jumlah <= 0:
            return "Jumlah harus lebih dari 0!"
        
        if self.saldo >= jumlah:
            self.saldo -= jumlah
            tujuan.saldo += jumlah

            self.riwayat.append(f"Transfer ke {tujuan.pemilik}: -Rp{jumlah}")
            tujuan.riwayat.append(f"Transfer dari {self.pemilik}: +Rp{jumlah}")

            return f"Transfer Rp{jumlah} ke {tujuan.pemilik} berhasil!"
        else:
            return "Transfer gagal: saldo tidak cukup."

def lihat_riwayat(self):
        if not self.riwayat:
            return "Belum ada transaksi."
        
        hasil = f"Riwayat {self.pemilik}:\n"
        for i, r in enumerate(self.riwayat, 1):
            hasil += f"{i}. {r}\n"
        return hasil
        
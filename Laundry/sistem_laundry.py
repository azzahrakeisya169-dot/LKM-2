from datetime import datetime, timedelta

class pelanggan: 
     def __init__(self, nama, telepon):
          self.nama = nama
          self.no = telepon
     

class transaksi_laundry:
     def __init__(self, id_transaksi, berat, layanan): 
          self.id = id_transaksi
          self.berat = berat
          self.layanan = layanan       
          self.tanggal_masuk=datetime.now()
          
          if layanan == "express":
               self.estimasi_selesai = self.tanggal_masuk + timedelta(hours=6)    
               self.harga_perkg = 10000
          elif layanan == "Cuci + setrika":
               self.estimasi_selesai = self.tanggal_masuk + timedelta(days= 2)
               self.harga_perkg = 8000
          else:
               print("Maaf kami tidak memiliki layanan yang di maksud!")
    
     def hitung_total(self):
        hasil = self.berat*self.harga_perkg
     
     def tampilkan(self, pelanggan):
        print("\n=== STRUK LAUNDRY ===")
        print(f"ID Transaksi : {self.id}")
        print(f"Nama         : {pelanggan.nama}")
        print(f"No HP        : {pelanggan.no}")
        print(f"Layanan      : {self.layanan}")
        print(f"Berat        : {self.berat} kg")
        print(f"Masuk        : {self.tanggal_masuk.strftime('%d-%m-%Y %H:%M')}")
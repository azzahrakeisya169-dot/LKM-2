from sistem_laundry import pelanggan, transaksi_laundry


p1 = pelanggan("Budi", "08123456789")

t1 = transaksi_laundry("TRX001", 3, "express")

t1.tampilkan(p1)
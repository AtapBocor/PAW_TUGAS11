-- Bagian 4 poin 1: isi awal kategori dan item tema "Destinasi Wisata Lampung"
-- (dari data koleksi.json aplikasi UTS)
INSERT INTO kategori (nama) VALUES
  ('Wisata Konservasi'),
  ('Rekreasi Keluarga'),
  ('Landmark & Wisata Budaya'),
  ('Wisata Alam Air Terjun'),
  ('Wisata Alam / Gunung');

INSERT INTO item (judul, kategori_id, kabupaten, harga_tiket, jam_buka) VALUES
  ('Taman Nasional Way Kambas', (SELECT id FROM kategori WHERE nama = 'Wisata Konservasi'), 'Lampung Timur', 20000, '08.00 - 18.00 WIB'),
  ('The Nice Park Lampung', (SELECT id FROM kategori WHERE nama = 'Rekreasi Keluarga'), 'Bandar Lampung', 25000, '09.00 - 18.00 WIB'),
  ('Navara City Park', (SELECT id FROM kategori WHERE nama = 'Rekreasi Keluarga'), 'Bandar Lampung', 50000, 'Weekday: 10.00 - 20.00 WIB | Weekend: 07.00 - 22.00 WIB'),
  ('Lembah Hijau', (SELECT id FROM kategori WHERE nama = 'Rekreasi Keluarga'), 'Bandar Lampung', 15000, '08.00 - 16.00 WIB'),
  ('Menara Siger', (SELECT id FROM kategori WHERE nama = 'Landmark & Wisata Budaya'), 'Lampung Selatan', 15000, '24 Jam'),
  ('Puncak Mas', (SELECT id FROM kategori WHERE nama = 'Rekreasi Keluarga'), 'Bandar Lampung', 20000, '08.00 - 22.00 WIB'),
  ('Wira Garden', (SELECT id FROM kategori WHERE nama = 'Rekreasi Keluarga'), 'Bandar Lampung', 15000, '08.00 - 17.00 WIB'),
  ('Air Terjun Way Lalaan', (SELECT id FROM kategori WHERE nama = 'Wisata Alam Air Terjun'), 'Tanggamus', 10000, '09.00 - 17.00 WIB'),
  ('Gunung Seminung', (SELECT id FROM kategori WHERE nama = 'Wisata Alam / Gunung'), 'Lampung Barat', 15000, '24 Jam'),
  ('Gunung Pesawaran', (SELECT id FROM kategori WHERE nama = 'Wisata Alam / Gunung'), 'Pesawaran', 20000, '06.00 - 18.00 WIB');

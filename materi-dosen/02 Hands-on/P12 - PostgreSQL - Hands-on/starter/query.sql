-- Bagian 1 poin 1: buat basis data krs_NIM (NIM 124140145), jalankan schema.sql dan seed.sql
-- Perintah (dari folder starter/, terhubung sebagai superuser postgres):
--   psql -U postgres -c "CREATE DATABASE krs_124140145;"
--   psql -d krs_124140145 -f schema.sql
--   psql -d krs_124140145 -f seed.sql
CREATE DATABASE krs_124140145;

-- Verifikasi setelah schema.sql dan seed.sql dijalankan:
SELECT current_database();
SELECT count(*) AS jml_mahasiswa FROM mahasiswa;
SELECT count(*) AS jml_matkul FROM matkul;
SELECT count(*) AS jml_krs FROM krs;

-- Bagian 1 poin 2: tambahkan diri ke mahasiswa, ambil tiga mata kuliah (semester 3) ke krs
INSERT INTO mahasiswa (nim, nama) VALUES ('124140145', 'Hanif');
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, k.id, 3
FROM mahasiswa m, matkul k
WHERE m.nim = '124140145'
  AND k.kode IN ('IF25-22014', 'IF25-22017', 'IF25-21012');

-- Bagian 1 poin 3: KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT mhs.nama AS nama_mahasiswa, mat.nama AS nama_mata_kuliah, mat.sks
FROM krs
JOIN mahasiswa mhs ON mhs.id = krs.mahasiswa_id
JOIN matkul mat ON mat.id = krs.matkul_id
WHERE krs.semester = 3
ORDER BY mhs.nama, mat.kode;

-- Bagian 1 poin 4: total SKS per mahasiswa yang di atas 6 (GROUP BY + HAVING)
SELECT mhs.nama AS nama_mahasiswa, SUM(mat.sks) AS total_sks
FROM krs
JOIN mahasiswa mhs ON mhs.id = krs.mahasiswa_id
JOIN matkul mat ON mat.id = krs.matkul_id
GROUP BY mhs.nama
HAVING SUM(mat.sks) > 6
ORDER BY total_sks DESC, mhs.nama;

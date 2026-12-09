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

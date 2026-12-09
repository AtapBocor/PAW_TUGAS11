"use client";
// Bagian 4 poin 3: tampilkan saran kategori AI di React — keadaan memuat,
// tombol Batal, label AI, hasil (kategori terpilih) yang bisa diedit pengguna.
import { useEffect, useRef, useState } from "react";

const API = "http://localhost:8000";

export default function SaranKategori() {
  const [judul, setJudul] = useState("");
  const [kabupaten, setKabupaten] = useState("");
  const [daftarKategori, setDaftarKategori] = useState([]);
  const [kategoriId, setKategoriId] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [galat, setGalat] = useState("");
  const [alasan, setAlasan] = useState("");
  const kendali = useRef(null);

  useEffect(() => {
    fetch(`${API}/kategori`)
      .then((res) => {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(setDaftarKategori)
      .catch((err) => {
        console.error("Gagal memuat kategori:", err);
        setGalat("Gagal memuat kategori. Coba lagi.");
      });
  }, []);

  async function sarankan() {
    if (!judul.trim()) {
      setGalat("Judul wisata wajib diisi.");
      return;
    }
    kendali.current = new AbortController();
    setMemuat(true);
    setGalat("");
    setAlasan("");
    try {
      const res = await fetch(`${API}/saran-kategori`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ judul: judul.trim(), kabupaten }),
        signal: kendali.current.signal,
      });
      const data = await res.json().catch(() => null);
      if (!res.ok) {
        throw new Error(data?.detail?.[0]?.msg || data?.detail || "Gagal menyarankan (status " + res.status + ")");
      }
      const cocok = daftarKategori.find((k) => k.nama === data.kategori);
      if (!cocok) throw new Error("Kategori saran tidak dikenal.");
      setKategoriId(String(cocok.id));
      setAlasan(data.alasan);
    } catch (err) {
      if (err.name !== "AbortError") setGalat("Gagal menyarankan kategori. Coba lagi.");
    } finally {
      setMemuat(false);
    }
  }

  function batal() {
    kendali.current?.abort();
  }

  return (
    <main>
      <h1>Saran kategori wisata</h1>
      <div>
        <label htmlFor="judul">Judul</label>{" "}
        <input id="judul" value={judul} onChange={(e) => setJudul(e.target.value)} />
      </div>
      <div>
        <label htmlFor="kabupaten">Kabupaten/Kota</label>{" "}
        <input id="kabupaten" value={kabupaten} onChange={(e) => setKabupaten(e.target.value)} />
      </div>
      <div>
        <label htmlFor="kategori">Kategori</label>{" "}
        <select id="kategori" value={kategoriId} onChange={(e) => setKategoriId(e.target.value)}>
          <option value="">Pilih kategori</option>
          {daftarKategori.map((k) => (
            <option key={k.id} value={k.id}>
              {k.nama}
            </option>
          ))}
        </select>{" "}
        <button onClick={sarankan} disabled={memuat}>
          Sarankan Kategori (AI)
        </button>{" "}
        <button onClick={batal} disabled={!memuat}>
          Batalkan
        </button>
      </div>
      {memuat && <p role="status">Menyarankan kategori, biasanya 5 sampai 15 detik…</p>}
      {galat && <p role="alert">{galat}</p>}
      {alasan && (
        <p>
          Dibuat AI — periksa sebelum dipakai. Alasan: {alasan}
        </p>
      )}
    </main>
  );
}

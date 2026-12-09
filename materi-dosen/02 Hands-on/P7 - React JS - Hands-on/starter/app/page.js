"use client";

// Bagian 4 poin 3: ambil data dari API FastAPI P11 di http://localhost:8000/matkul
// (butuh CORSMiddleware di backend untuk origin http://localhost:3000)
import { useEffect, useState } from "react";

const API = "http://localhost:8000";

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [status, setStatus] = useState("memuat"); // memuat | sukses | gagal

  useEffect(() => {
    fetch(`${API}/matkul`)
      .then((res) => {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then((data) => {
        setMatkul(data);
        setStatus("sukses");
      })
      .catch((err) => {
        console.error("Gagal memuat data matkul:", err);
        setStatus("gagal");
      });
  }, []);

  return (
    <main>
      <h1>Mata kuliah</h1>
      {status === "memuat" && <p>Memuat data...</p>}
      {status === "gagal" && (
        <p role="alert">Gagal memuat data. Lihat pesan di Console (F12).</p>
      )}
      {status === "sukses" && (
        <ul>
          {matkul.map((m) => (
            <li key={m.kode}>
              {m.kode} - {m.nama} ({m.sks} SKS)
            </li>
          ))}
        </ul>
      )}
    </main>
  );
}

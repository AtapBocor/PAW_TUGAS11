"use client";
// TODO 3: textarea, tombol Ringkas (mati saat memuat), teks status dengan perkiraan waktu,
//         tombol Batalkan (AbortController), hasil berlabel "Dibuat AI" yang bisa diedit, pesan galat untuk 502
import { useRef, useState } from "react";

const API = "http://localhost:8000";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [hasil, setHasil] = useState("");
  const [kategori, setKategori] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [galat, setGalat] = useState("");
  const kendali = useRef(null);

  async function ringkas() {
    kendali.current = new AbortController();
    setMemuat(true);
    setGalat("");
    try {
      const r = await fetch(`${API}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: kendali.current.signal,
      });
      if (!r.ok) throw new Error(r.status);
      const data = await r.json();
      setHasil(data.poin.join("\n"));
      setKategori(data.kategori);
    } catch (e) {
      if (e.name !== "AbortError") setGalat("Gagal meringkas. Coba lagi.");
    } finally {
      setMemuat(false);
    }
  }

  function batal() {
    kendali.current?.abort();
  }

  return (
    <main>
      <h1>Ringkas pengumuman</h1>
      <div>
        <label htmlFor="teks">Teks pengumuman</label>
        <br />
        <textarea
          id="teks"
          value={teks}
          onChange={(e) => setTeks(e.target.value)}
          rows={8}
          cols={60}
        />
      </div>
      {memuat && <p role="status">Meringkas, biasanya 5 sampai 15 detik…</p>}
      <button onClick={ringkas} disabled={memuat}>
        Ringkas
      </button>{" "}
      <button onClick={batal} disabled={!memuat}>
        Batalkan
      </button>
      {galat && <p role="alert">{galat}</p>}
      {hasil && (
        <div>
          <p>Dibuat AI — periksa sebelum dipakai</p>
          <label htmlFor="hasil">Hasil ringkasan (bisa diedit)</label>
          <br />
          <textarea
            id="hasil"
            value={hasil}
            onChange={(e) => setHasil(e.target.value)}
            rows={6}
            cols={60}
          />
          {kategori && <p>Kategori (AI): {kategori}</p>}
        </div>
      )}
    </main>
  );
}

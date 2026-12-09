"use client";

// Bagian 4 poin 3: ambil data dari API FastAPI P11 di http://localhost:8000/matkul
// (butuh CORSMiddleware di backend untuk origin http://localhost:3000)
// Bagian 4 poin 4: formulir tambah mengirim POST; pesan 422 dari detail
// ditampilkan di dekat kolom yang salah, sukses 201 menampilkan pesan berhasil.
import { useEffect, useState } from "react";

const API = "http://localhost:8000";

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [status, setStatus] = useState("memuat"); // memuat | sukses | gagal
  const [form, setForm] = useState({ kode: "", nama: "", sks: "" });
  const [galatKolom, setGalatKolom] = useState({}); // { kode: msg, nama: msg, sks: msg }
  const [galatUmum, setGalatUmum] = useState("");
  const [pesan, setPesan] = useState("");

  function muat() {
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
  }

  useEffect(() => {
    muat();
  }, []);

  function ubah(e) {
    setForm({ ...form, [e.target.name]: e.target.value });
  }

  async function kirim(e) {
    e.preventDefault();
    setGalatKolom({});
    setGalatUmum("");
    setPesan("");

    try {
      const res = await fetch(`${API}/matkul`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          kode: form.kode,
          nama: form.nama,
          sks: Number(form.sks),
        }),
      });

      if (res.status === 422) {
        const data = await res.json();
        const errs = {};
        for (const d of data.detail ?? []) {
          const kolom = d.loc?.[d.loc.length - 1];
          if (kolom) errs[kolom] = d.msg;
        }
        if (Object.keys(errs).length === 0 && data.detail?.[0]?.msg) {
          setGalatUmum(data.detail[0].msg);
        } else {
          setGalatKolom(errs);
        }
        return;
      }

      if (!res.ok) {
        let msg = "Gagal menyimpan. Coba lagi.";
        try {
          const data = await res.json();
          if (data.detail) msg = data.detail;
        } catch {
          // biarkan msg bawaan
        }
        setGalatUmum(msg);
        return;
      }

      // 201 Created
      setPesan("Mata kuliah tersimpan.");
      setForm({ kode: "", nama: "", sks: "" });
      muat();
    } catch (err) {
      console.error("Gagal menyimpan data matkul:", err);
      setGalatUmum("Gagal menyimpan. Coba lagi.");
    }
  }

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

      <h2>Tambah mata kuliah</h2>
      <form onSubmit={kirim} noValidate>
        <div>
          <label htmlFor="kode">Kode</label>{" "}
          <input id="kode" name="kode" value={form.kode} onChange={ubah} />
          {galatKolom.kode && <p role="alert">{galatKolom.kode}</p>}
        </div>
        <div>
          <label htmlFor="nama">Nama</label>{" "}
          <input id="nama" name="nama" value={form.nama} onChange={ubah} />
          {galatKolom.nama && <p role="alert">{galatKolom.nama}</p>}
        </div>
        <div>
          <label htmlFor="sks">SKS</label>{" "}
          <input
            id="sks"
            name="sks"
            type="number"
            value={form.sks}
            onChange={ubah}
          />
          {galatKolom.sks && <p role="alert">{galatKolom.sks}</p>}
        </div>
        {galatUmum && <p role="alert">{galatUmum}</p>}
        {pesan && <p>{pesan}</p>}
        <button type="submit">Tambah</button>
      </form>
    </main>
  );
}

import { useEffect, useState } from 'react'              // hook React
import { KoleksiContext } from './koleksiContext.js'     // wadah data

const API = 'http://127.0.0.1:8000/item'                 // alamat API

export function KoleksiProvider({ children }) {
  const [koleksi, setKoleksi] = useState([])             // daftar alat
  const [loading, setLoading] = useState(true)           // status memuat
  const [error, setError] = useState(null)               // pesan gagal

  useEffect(() => {                                      // saat web dibuka
    fetch(API)                                           // minta data
      .then((res) => {
        if (!res.ok) throw new Error(`Status ${res.status}`)
        return res.json()                                // ubah ke objek
      })
      .then(setKoleksi)                                  // tampilkan
      .catch((err) => setError(err.message))             // tangkap error
      .finally(() => setLoading(false))                  // selesai
  }, [])

  const tambahAlat = async (alat) => {
    const res = await fetch(API, {
      method: 'POST',                                    // tambah
      headers: { 'Content-Type': 'application/json' },   // format JSON
      body: JSON.stringify(alat),                        // isi data
    })
    if (!res.ok) throw new Error('Gagal menyimpan, cek kode alat')
    const baru = await res.json()                        // balasan server
    setKoleksi((lama) => [...lama, baru])                // masukkan
  }

  const hapusAlat = async (id) => {
    const res = await fetch(`${API}/${id}`, { method: 'DELETE' })  // hapus
    if (!res.ok) throw new Error('Gagal menghapus')
    setKoleksi((lama) => lama.filter((a) => a.id !== id))          // buang
  }

  return (
    <KoleksiContext.Provider value={{ koleksi, loading, error, tambahAlat, hapusAlat }}>
      {children}
    </KoleksiContext.Provider>
  )
}
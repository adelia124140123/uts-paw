import { useRef, useState } from 'react'

const API = 'http://localhost:8000'

export default function Ringkas() {
  const [catatan, setCatatan] = useState('')
  const [memuat, setMemuat] = useState(false)
  const [poin, setPoin] = useState('')
  const [kondisi, setKondisi] = useState('')
  const [galat, setGalat] = useState('')
  const kendali = useRef(null)

  async function ringkas() {
    kendali.current = new AbortController()
    setMemuat(true)
    setGalat('')
    setPoin('')
    setKondisi('')
    try {
      const r = await fetch(`${API}/ai/ringkas-catatan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ catatan }),
        signal: kendali.current.signal,
      })
      if (!r.ok) throw new Error(String(r.status))
      const data = await r.json()
      setPoin(data.poin.join('\n'))
      setKondisi(data.kondisi)
    } catch (e) {
      if (e.name === 'AbortError') return
      if (e.message === '502') setGalat('Jawaban AI tidak sesuai format. Coba lagi.')
      else if (e.message === '503') setGalat('Layanan AI belum bisa dihubungi. Coba lagi nanti.')
      else if (e.message === '422') setGalat('Catatan harus 20 sampai 2000 karakter.')
      else setGalat('Server tidak bisa dihubungi. Pastikan server FastAPI menyala, lalu coba lagi.')
    } finally {
      setMemuat(false)
    }
  }

  function batalkan() {
    kendali.current?.abort()
  }

  return (
    <section>
      <h1>Ringkas Catatan Alat</h1>

      <textarea
        rows={6}
        style={{ width: '100%' }}
        value={catatan}
        onChange={(e) => setCatatan(e.target.value)}
        placeholder='Tempel catatan kondisi alat di sini (minimal 20 karakter)'
      />

      <div style={{ marginTop: 8 }}>
        <button onClick={ringkas} disabled={memuat}>Ringkas</button>{' '}
        {memuat && <button onClick={batalkan}>Batalkan</button>}
      </div>

      {memuat && <p role='status'>Meringkas… biasanya 5 sampai 15 detik.</p>}

      {galat && <p role='alert' style={{ color: 'crimson' }}>{galat}</p>}

      {poin && (
        <div style={{ marginTop: 16 }}>
          <p>
            <strong>Dibuat AI</strong>, periksa sebelum dipakai. Saran kondisi: <strong>{kondisi}</strong>
          </p>
          <textarea
            rows={5}
            style={{ width: '100%' }}
            value={poin}
            onChange={(e) => setPoin(e.target.value)}
          />
        </div>
      )}
    </section>
  )
}
<h1 align="center">Dashboard Intelijen Logistik &amp; Lead Time Pengiriman</h1>

<p align="center">
  Aplikasi web visualisasi data interaktif berbasis <b>Python, Streamlit, Plotly, dan Supabase (PostgreSQL)</b> untuk menganalisis <i>lead time</i> pengiriman serta nilai distribusi pada sektor <b>Logistik</b>.
</p>

<hr>

<h2>📊 Pertanyaan Analitis Bisnis</h2>

<ol>
  <li>Bagaimana tren rata-rata <i>lead time</i> pengiriman dan volume kiriman antar tahun (<code>order_year</code>) berdasarkan moda layanan (<code>ship_mode</code>)?</li>
  <li>Wilayah (<code>region</code>, <code>state</code>, dan <code>city</code>) mana yang mencatat rata-rata <i>lead time</i> tertinggi sebagai prioritas evaluasi rute dan penjadwalan?</li>
  <li>Bagaimana perbandingan rata-rata <i>lead time</i> antar kategori produk (<code>category</code>) dan moda pengiriman (<code>ship_mode</code>)?</li>
  <li>Bagaimana sebaran <i>lead time</i> (median, IQR, <i>outlier</i>) serta hubungan nilai kiriman (<code>sales</code>) terhadap profitabilitas (<code>profit</code>)?</li>
</ol>

<h2>🚀 Fitur Dashboard</h2>

<ul>
  <li><b>5 Filter Interaktif:</b> Tahun (<code>order_year</code> berupa angka tahun saja), <code>Region</code>, <code>State</code>, <code>City</code>, dan <code>Category</code>.</li>
  <li><b>Hero &amp; Ringkasan Eksekutif:</b> header bernuansa <i>blueprint</i>, 4 KPI adaptif, dan tiga temuan utama yang dihitung ulang mengikuti filter.</li>
  <li><b>6 Visualisasi Insight-Driven:</b> combo volume + <i>lead time</i>, <i>choropleth</i> AS, heatmap kategori × moda, box plot, treemap region → state, dan scatter sales–profit berwarna diskon. Setiap grafik memiliki judul berbasis temuan dan ringkasan interpretasi.</li>
  <li><b>Tema “Operations Atelier”:</b> palet gelap <i>slate</i> (<code>#070C16</code> / <code>#0E1626</code>) dengan aksen amber (<code>#F5B942</code>) dan cyan (<code>#4CC9F0</code>), tipografi Space Grotesk + Plus Jakarta Sans, serta kartu ber-border tipis.</li>
  <li><b>Animasi Halus Tanpa JavaScript:</b> reveal saat scroll, transisi hover, dan animasi masuk hero/KPI memakai CSS scroll-driven animation. Otomatis dinonaktifkan saat <code>prefers-reduced-motion</code> aktif.</li>
</ul>

<p>
  Judul dan angka pada grafik tidak ditulis statis: semuanya dihitung dari DataFrame hasil filter,
  dengan fallback aman saat filter menyisakan sedikit baris (misalnya satu kota atau satu moda).
</p>

<h2>🧩 Struktur Presentasi</h2>

<ul>
  <li><code>.streamlit/config.toml</code> — tema native Streamlit (warna, font, radius, palet chart).</li>
  <li><code>theme.py</code> — token palet, CSS global (hero, kartu, sidebar, animasi), dan styling Plotly terpusat.</li>
  <li><code>ui.py</code> — komponen HTML: hero, KPI, section head, header kartu, insight bar, sidebar.</li>
  <li><code>charts.py</code> — enam builder Plotly beserta judul dan interpretasi yang dihitung dari data.</li>
  <li><code>formatting.py</code> — format angka gaya Indonesia (ribuan titik, desimal koma).</li>
</ul>

<h2>🖥️ Menjalankan di Lokal</h2>

<ol>
  <li>
    <b>Siapkan project Supabase.</b> Buat project baru (region <i>Singapore</i> disarankan), lalu buka
    <b>Connect &rarr; Session pooler</b> dan salin connection string-nya.
    Gunakan <i>Session pooler</i>, bukan <i>Direct connection</i> (Direct hanya mendukung IPv6 dan
    sering gagal dari jaringan lokal).
  </li>
  <li>
    <b>Isi kredensial.</b> Buka <code>.streamlit/secrets.toml</code> lalu isi:
    <pre>SUPABASE_DB_URL = "postgresql://postgres.&lt;project-ref&gt;:&lt;PASSWORD&gt;@aws-0-&lt;region&gt;.pooler.supabase.com:5432/postgres?sslmode=require"</pre>
    File ini di-ignore oleh git sehingga tidak ikut ter-commit. Alternatif: set environment variable
    <code>SUPABASE_DB_URL</code> (dipakai juga oleh skrip uploader).
  </li>
  <li>
    <b>Buat tabel &amp; unggah data.</b> Skrip akan menjalankan <code>schema.sql</code>
    (<code>CREATE TABLE IF NOT EXISTS</code>) lalu mengunggah 9.994 baris:
    <pre>.\.venv\Scripts\python.exe upload_to_supabase.py</pre>
    Keluaran akhir harus menyebut <code>9,994 baris</code>. Tabel bisa juga dibuat manual dengan
    menempelkan isi <code>schema.sql</code> ke Supabase SQL Editor.
  </li>
  <li>
    <b>Jalankan dashboard.</b>
    <pre>.\.venv\Scripts\streamlit.exe run app.py</pre>
    Buka <code>http://localhost:8501</code>. <code>runOnSave</code> sudah aktif, jadi perubahan pada
    <code>theme.py</code>, <code>ui.py</code>, <code>charts.py</code>, atau <code>app.py</code>
    langsung ter-reload saat disimpan. Perubahan <code>.streamlit/config.toml</code> butuh restart.
    Server berjalan dengan <code>headless = true</code> agar kompatibel dengan Streamlit Cloud,
    jadi buka URL tersebut secara manual.
  </li>
</ol>

<p>
  <b>Catatan:</b> data di-cache 5 menit (<code>st.cache_data</code>), sehingga setelah upload ulang
  perlu restart Streamlit atau tunggu TTL habis. Project Supabase gratis juga akan <i>pause</i>
  setelah sekitar seminggu tanpa aktivitas; buka dashboard Supabase untuk membangunkannya.
  Animasi scroll memakai CSS <code>animation-timeline</code> (Chrome/Edge/Safari modern); di browser
  lama konten tetap tampil tanpa animasi.
</p>
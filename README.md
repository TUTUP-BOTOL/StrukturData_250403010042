
# PRAKTIKUM PERTEMUAN 11
## GRAPH, BFS, DFS, CYCLE DETECTION, DAN SHORTEST PATH

### 1. Identitas Mahasiswa

- Nama: ILHAM RAGA KUSUMA
- NIM: 250403010042
- Kelas: A

---

## 3. Hasil Pengujian Tugas 1
### Adjacency Matrix

Graf tak berarah memiliki 5 simpul, yaitu 0, 1, 2, 3, dan 4.

Sisi yang digunakan:
- (0, 1)
- (0, 2)
- (1, 3)
- (2, 3)
- (3, 4)

Hasil Adjacency Matrix:

```text
 0  1  1  0  0
 1  0  0  1  0
 1  0  0  1  0
 0  1  1  0  1
 0  0  0  1  0
```

### Pertanyaan Analisis 1

Perhatikan matriks hasil cetakan Anda untuk graf tak berarah (undirected). Pola simetri apa yang terlihat terhadap diagonal utama matriks? Mengapa pola tersebut berubah jika parameter directed=True diaktifkan?

**Jawaban:**

Pada graf tak berarah (undirected), Adjacency Matrix memiliki pola simetris terhadap diagonal utama. Artinya, nilai pada posisi baris ke-i dan kolom ke-j sama dengan nilai pada posisi baris ke-j dan kolom ke-i.

Contohnya, jika terdapat hubungan antara simpul 0 dan 1, maka matriks[0][1] dan matriks[1][0] sama-sama bernilai 1.

Hal tersebut terjadi karena hubungan pada graf tak berarah berlaku dua arah. Jika simpul A terhubung dengan simpul B, maka simpul B juga terhubung dengan simpul A.

Namun, jika parameter directed=True diaktifkan, pola simetri tersebut tidak harus berlaku karena hubungan pada graf berarah hanya menunjukkan satu arah sesuai sisi yang ditambahkan.

---

## 4. Hasil Pengujian Tugas 2
### Adjacency List, BFS, dan DFS

Jaringan rute antarkota Jawa Timur menggunakan sisi:

- Malang - Surabaya
- Malang - Blitar
- Surabaya - Gresik
- Surabaya - Mojokerto
- Blitar - Kediri
- Mojokerto - Kediri

Hasil BFS:

```text
['Malang', 'Surabaya', 'Blitar',
 'Gresik', 'Mojokerto', 'Kediri']
```

Hasil DFS:

```text
['Malang', 'Surabaya', 'Gresik',
 'Mojokerto', 'Kediri', 'Blitar']
```

### Pertanyaan Analisis 2

Jelaskan mengapa pada implementasi bfs(), perintah visited.add(neighbor) wajib dieksekusi tepat saat neighbor dimasukkan ke dalam queue (enqueue), dan bukan saat dikeluarkan (dequeue)!

**Jawaban:**

Perintah visited.add(neighbor) harus dilakukan ketika simpul dimasukkan ke dalam queue (enqueue) agar simpul tersebut langsung ditandai sebagai sudah ditemukan.

Jika penandaan dilakukan ketika simpul dikeluarkan dari queue (dequeue), simpul yang sama berpotensi dimasukkan berkali-kali oleh simpul tetangganya sebelum sempat diproses.

Hal ini dapat menyebabkan antrean berisi duplikasi simpul, meningkatkan penggunaan memori, dan membuat proses penelusuran menjadi tidak efisien.

Dengan menandai simpul saat enqueue, setiap simpul hanya dimasukkan satu kali ke dalam antrean sehingga BFS berjalan lebih efisien dan terhindar dari pengulangan yang tidak diperlukan.

---

## 5. Hasil Pengujian Tugas 3
### Cycle Detection dan Shortest Path

Hasil Cycle Detection:

```text
Apakah terdapat siklus? True
```

Graf memiliki siklus dengan rute:

Malang - Surabaya - Mojokerto - Kediri - Blitar - Malang.

Hasil Shortest Path BFS:

```text
Rute terpendek:
['Malang', 'Blitar', 'Kediri']

Jumlah hop: 2
```

### Pertanyaan Analisis 3

Mengapa algoritma BFS selalu menjamin ditemukannya jalur terpendek berdasarkan jumlah sisi (unweighted shortest path), sedangkan DFS tidak menjamin hal tersebut?

**Jawaban:**

BFS menjamin ditemukannya jalur terpendek berdasarkan jumlah sisi karena algoritma ini melakukan penelusuran secara melebar atau berdasarkan tingkat jarak dari simpul awal.

BFS akan mengunjungi seluruh simpul yang berjarak satu sisi terlebih dahulu, kemudian simpul yang berjarak dua sisi, dan seterusnya.

Dengan cara tersebut, ketika simpul tujuan pertama kali ditemukan, jalur yang diperoleh merupakan jalur dengan jumlah sisi paling sedikit pada graf tanpa bobot.

Sementara itu, DFS melakukan penelusuran secara mendalam pada satu cabang terlebih dahulu sebelum kembali ke cabang lainnya.

Akibatnya, DFS dapat menemukan jalur yang lebih panjang terlebih dahulu meskipun sebenarnya terdapat jalur lain dengan jumlah sisi lebih sedikit.

Oleh karena itu, BFS lebih tepat digunakan untuk mencari jalur terpendek berdasarkan jumlah sisi pada graf tanpa bobot.

---

## 6. Pengujian Otomatis (Unittest)

Perintah yang digunakan:

```bash
python -m unittest test_praktikum_11.py
```

Hasil pengujian:

```text
Ran 6 tests
OK
```

Pengujian mencakup:

1. Adjacency Matrix graf tak berarah.
2. Adjacency Matrix graf berarah.
3. BFS dan DFS.
4. Validasi simpul awal.
5. Cycle Detection.
6. Shortest Path BFS.

---

## 7. Dokumentasi Screenshot

### Screenshot Hasil Program

Tempelkan screenshot hasil eksekusi praktikum_11.py di sini.

### Screenshot Hasil Unittest

Tempelkan screenshot hasil pengujian test_praktikum_11.py di sini.

---

## 8. Kesimpulan

Berdasarkan praktikum yang telah dilakukan, graf dapat direpresentasikan menggunakan Adjacency Matrix maupun Adjacency List.

Adjacency Matrix menggunakan matriks dua dimensi untuk menyimpan hubungan antarsimpul, sedangkan Adjacency List menyimpan daftar tetangga setiap simpul.

Algoritma BFS melakukan penelusuran secara melebar menggunakan Queue, sedangkan DFS melakukan penelusuran secara mendalam menggunakan rekursi.

Selain itu, Cycle Detection dapat digunakan untuk mengetahui keberadaan siklus pada graf tak berarah. Shortest Path BFS dapat menemukan jalur dengan jumlah sisi paling sedikit pada graf tanpa bobot.

Pengujian menggunakan unittest dilakukan untuk memastikan seluruh fungsi berjalan sesuai dengan hasil yang diharapkan.

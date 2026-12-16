
# Praktikum Pertemuan 10
## Binary Search Tree (BST) dan Simulasi Rotasi AVL

- Nama: ILHAM RAGA KUSUMA
- NIM: 250403010042
- Kelas: A
---


## Hasil Pengujian Tugas 1

Data yang dimasukkan:

[50, 30, 70, 20, 40, 60, 80]

Hasil Inorder Traversal:

[20, 30, 40, 50, 60, 70, 80]

Hasil pencarian:
- Search 40: True
- Search 99: False
![Hasil Program](HasilTes/image.png)

### Jawaban Analisis 1

Karena Binary Search Tree memiliki aturan bahwa nilai pada subtree kiri harus lebih kecil daripada nilai simpul induknya, sedangkan nilai pada subtree kanan harus lebih besar daripada nilai simpul induknya.

Inorder Traversal menggunakan urutan Left, Node, Right (L-N-R), yaitu mengunjungi subtree kiri terlebih dahulu, kemudian simpul induk, dan terakhir subtree kanan.

Dengan mengikuti aturan tersebut secara rekursif, seluruh nilai akan ditampilkan mulai dari yang terkecil hingga terbesar. Oleh karena itu, hasil Inorder Traversal selalu terurut secara ascending meskipun urutan penyisipan datanya berbeda.

---

## Hasil Pengujian Tugas 2

Penghapusan dilakukan secara bertahap:

1. Menghapus 20 (Leaf Node).
   Hasil: [30, 40, 50, 60, 70, 80]

2. Menghapus 30 (Node dengan 1 anak).
   Hasil: [40, 50, 60, 70, 80]

3. Menghapus 50 (Node dengan 2 anak).
   Hasil: [40, 60, 70, 80]

Root baru: 60
![Hasil Program2](HasilTes/image-1.png)

### Jawaban Analisis 2

In-Order Predecessor merupakan simpul dengan nilai terbesar pada subtree kiri dari simpul yang akan dihapus.

In-Order Successor merupakan simpul dengan nilai terkecil pada subtree kanan.

Keduanya dapat digunakan sebagai pengganti simpul yang memiliki dua anak karena posisinya memenuhi aturan Binary Search Tree.

Jika menggunakan In-Order Predecessor, nilainya merupakan nilai terbesar yang masih lebih kecil daripada simpul induk. Sementara itu, In-Order Successor merupakan nilai terkecil yang lebih besar daripada simpul induk.

Dengan demikian, penggantian menggunakan salah satu dari kedua simpul tersebut tetap mempertahankan urutan nilai pada BST dan tidak merusak hubungan antara subtree kiri dan kanan.

---

## 4. Hasil Pengujian Tugas 3
![Hasil Program3](HasilTes/image-2.png)
### Balanced BST

Data:
[40, 20, 60, 10, 30, 50, 70]

Hasil:
- Height: 2
- Balance Factor: 0

### Skewed BST

Data:
[10, 20, 30, 40, 50, 60, 70]

Hasil:
- Height: 6
- Balance Factor: -6

### Simulasi Rotasi AVL

Right Rotation (LL):
- Sebelum: 30 -> 20 -> 10
- Sesudah: 20 menjadi root baru.
- Anak kiri: 10
- Anak kanan: 30

Left Rotation (RR):
- Sebelum: 10 -> 20 -> 30
- Sesudah: 20 menjadi root baru.
- Anak kiri: 10
- Anak kanan: 30

### Jawaban Analisis 3

Red-Black Tree lebih banyak digunakan untuk penyimpanan key-value umum karena memiliki keseimbangan yang cukup baik dengan proses penyesuaian struktur yang relatif lebih sedikit ketika terjadi penyisipan dan penghapusan data.

AVL Tree memiliki aturan keseimbangan yang lebih ketat sehingga pencarian biasanya sedikit lebih cepat karena tinggi pohonnya lebih terjaga. Namun, ketika data sering ditambahkan atau dihapus, AVL Tree dapat membutuhkan lebih banyak rotasi untuk mempertahankan keseimbangannya.

Sementara itu, Red-Black Tree memiliki aturan keseimbangan yang lebih fleksibel. Hal tersebut membuat proses insert dan delete cenderung lebih efisien untuk penggunaan umum yang melibatkan banyak perubahan data.

Oleh karena itu, Red-Black Tree menjadi pilihan yang baik untuk struktur penyimpanan key-value seperti std::map pada C++ dan TreeMap pada Java karena mampu memberikan keseimbangan antara pencarian, penyisipan, dan penghapusan data.

---

## 5. Pengujian Otomatis (Unittest)

Perintah pengujian:

```bash
python -m unittest test_praktikum_10.py
```

## Hasil pengujian:

```text
Ran 5 tests
OK
```
![alt text](HasilTes/image-3.pngimage.png)

Seluruh pengujian berhasil dijalankan, meliputi:
- Insert dan Inorder Traversal.
- Search.
- Delete tiga kasus.
- Pengujian tinggi dan Balance Factor.
- Pengujian rotasi AVL.


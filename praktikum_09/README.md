Tugas Analis 1 :
 ->Pohon tersebut termasuk General Binary Tree (Biner Umum) dan bukan termasuk Full, Complete, Perfect, maupun Skewed Binary     Tree.
 ->Bukan Full Binary Tree: Syarat Full mengharuskan setiap simpul memiliki tepat 0 atau 2 anak. Pada pohon ini, simpul C hanya memiliki 1 anak (anak kanan F).
 -> Bukan Complete Binary Tree: Syarat Complete mengharuskan semua level terisi penuh kecuali level terakhir yang pengisiannya wajib rata dari paling kiri ke kanan. Pada level 2, anak kiri dari C kosong sementara anak kanannya (F) terisi.
 -> Bukan Perfect Binary Tree: Syarat Perfect mengharuskan semua simpul internal punya 2 anak dan semua daun berada pada level yang sama (untuk tinggi 2 harus memiliki $2^{2+1}-1 = 7$ simpul, sedangkan pohon ini hanya memiliki 6 simpul).
 -> Bukan Skewed Binary Tree: Pohon bercabang ke kiri dan ke kanan secara seimbang, tidak condong ke satu arah saja.

 Tugas Analis 2 :
 -> Alasan Kalkulasi Ukuran: Ukuran suatu folder induk (parent) merupakan akumulasi dari ukuran seluruh berkas dan subfolder di dalamnya (children). Dengan Post-Order Traversal (Left -> Right -> Node), sistem mengunjungi dan menghitung ukuran seluruh subdirektori anak terlebih dahulu sebelum menjumlahkannya ke folder induk.
 ->Alasan Penghapusan Direktori: Dalam sistem operasi, sebuah direktori tidak dapat dihapus sebelum isinya dikosongkan. Jika menggunakan Pre-Order (menghapus induk lebih dulu), referensi ke simpul-simpul anak akan terputus sebelum memori/blok penyimpanan anak dibebaskan, yang berakibat pada memory leak atau orphaned files/inodes.

 Tugas Analis 3 :
 -> Tidak dapat direkonstruksi secara unik untuk sembarang Binary Tree umum (kecuali jika dijamin pohon tersebut adalah Full Binary Tree).
 -> Alasan Teknis: Pre-Order memberikan posisi root di awal dan Post-Order di akhir, tetapi keduanya tidak memberikan batas yang jelas antara elemen mana yang masuk ke subtree kiri dan mana yang masuk ke subtree kanan apabila suatu simpul hanya memiliki 1 anak. Tanpa In-Order, sistem tidak bisa membedakan apakah anak tunggal tersebut berada di posisi kiri atau kanan.

->Kedua pohon memiliki struktur yang berbeda, tetapi menghasilkan urutan traversal yang identik:
  Pre-Order: ['A', 'B']
  Post-Order: ['B', 'A']

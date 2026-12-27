CREATE TABLE pelanggan (id INT PRIMARY KEY, nama VARCHAR(100) NOT NULL, email VARCHAR(120) UNIQUE);
CREATE TABLE produk (id INT PRIMARY KEY, nama VARCHAR(100) NOT NULL, harga INT NOT NULL);
CREATE TABLE pesanan (id INT PRIMARY KEY, pelanggan_id INT NOT NULL REFERENCES pelanggan(id), tanggal DATE NOT NULL);
CREATE TABLE pesanan_item (pesanan_id INT REFERENCES pesanan(id), produk_id INT REFERENCES produk(id), jumlah INT NOT NULL, PRIMARY KEY (pesanan_id, produk_id));

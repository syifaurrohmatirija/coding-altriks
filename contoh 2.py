# Contoh 2: tidak bebas linier

# vektor
v1 = (1, 2, 3)
v2 = (2, 4, 6)
v3 = (1, 0, 1)

# dari hasil eliminasi manual (sesuai papan):
# k1 = -2k2
# k3 = 0

# ambil permisalan
k2 = 1
k1 = -2 * k2
k3 = 0

print("Nilai koefisien:")
print("k1 =", k1)
print("k2 =", k2)
print("k3 =", k3)

# cek hasil kombinasi
hasil = (
    k1*v1[0] + k2*v2[0] + k3*v3[0],
    k1*v1[1] + k2*v2[1] + k3*v3[1],
    k1*v1[2] + k2*v2[2] + k3*v3[2]
)

print("Hasil kombinasi =", hasil)

if hasil == (0, 0, 0):
    print("Ada solusi non-trivial")
    print("Maka bukan vektor bebas linier")
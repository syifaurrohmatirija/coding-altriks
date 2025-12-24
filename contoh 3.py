# Contoh 3: fungsi (polinom) tidak bebas linier

# vektor koefisien
p1 = (0, 0, 1)
p2 = (0, 1, 1)
p3 = (0, 1, 0)

# hasil analisis manual:
# k1 = s
# k2 = -s
# k3 = s

s = 1
k1 = s
k2 = -s
k3 = s

print("Nilai koefisien:")
print("k1 =", k1)
print("k2 =", k2)
print("k3 =", k3)

# cek kombinasi
hasil = (
    k1*p1[0] + k2*p2[0] + k3*p3[0],
    k1*p1[1] + k2*p2[1] + k3*p3[1],
    k1*p1[2] + k2*p2[2] + k3*p3[2]
)

print("Hasil kombinasi =", hasil)

if hasil == (0, 0, 0):
    print("Solusi non-trivial ditemukan")
    print("Maka bukan vektor bebas linier")
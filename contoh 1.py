# Nama 1 : Zikrah Neisya Fabiola Evelyna
# NIM  1 : 25031554102
#
# Nama 2 : Syifaur Rohmati Rija
# NIM  2 : 25031554258


# Contoh 1: vektor bebas linier

v1 = (1, 2)
v2 = (3, 4)

# persamaan:
# k1*1 + k2*3 = 0
# k1*2 + k2*4 = 0

# determinan matriks koefisien
determinan = v1[0]*v2[1] - v1[1]*v2[0]

if determinan != 0:
    print("Hanya solusi trivial (k1=0, k2=0)")
    print("Maka termasuk vektor bebas linier")
else:
    print("Ada solusi non-trivial")
    print("Bukan vektor bebas linier")
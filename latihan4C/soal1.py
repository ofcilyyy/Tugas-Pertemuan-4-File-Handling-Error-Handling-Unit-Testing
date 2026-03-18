import unittest

def kali(a, b):
    return a * b
def bagi(a, b):
    return a / b
def tambah(a, b):
    return a + b

class TestKali(unittest.TestCase):
    def test_kali_positif(self):
        self.assertEqual(kali(5, 2), 10)

    def test_kali_negatif(self):
        self.assertEqual(kali(-5, -4), 20)

    def test_kali_campuran(self):
        self.assertEqual(kali(-5, 6), -30)

class TestBagi(unittest.TestCase):
    def test_bagi_positif(self):
        self.assertEqual(bagi(4, 2), 2)

    def test_bagi_negatif(self):
        self.assertEqual(bagi(-15, -3), 5)
    
    def test_bagi_campuran(self):
        self.assertEqual(bagi(-35, 5), -7)

class TestTambah(unittest.TestCase):
    def test_tambah_positif(self):
        self.assertEqual(tambah(40, 5), 45)

    def test_tambah_negatif(self):
        self.assertEqual(tambah(-20, -8), -28)
    
    def test_tambah_campuran(self):
        self.assertEqual(tambah(50, -6), 44)

if __name__ == "__main__":
    unittest.main()
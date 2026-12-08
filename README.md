# Rasyonel Trigonometrik İntegraller: Weierstrass Yarım Açı Dönüşümü ve Sayısal Doğrulama

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![SymPy](https://img.shields.io/badge/SymPy-Sembolik%20Hesaplama-3B5526?style=flat-square)
![NumPy](https://img.shields.io/badge/NumPy-Say%C4%B1sal%20Analiz-013243?style=flat-square&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-G%C3%B6rselle%C5%9Ftirme-11557C?style=flat-square)
![Ders](https://img.shields.io/badge/MAT111-Matematik%20I-8B1E24?style=flat-square)

Bu depo, **MAT111 Matematik I** dersi dönem projesi (**Konu No: 54**) kapsamında geliştirilen; rasyonel trigonometrik integrallerin **Weierstrass evrensel yarım açı dönüşümü** ile analitik olarak çözülmesini ve **Bileşik Simpson 1/3 kuralı** ile sayısal olarak doğrulanmasını sağlayan Python yazılımını, proje raporunu ve sunum dosyalarını içerir.

---

## Proje Künyesi

| Bilgi | Detay |
| :--- | :--- |
| **Ders** | MAT111 — Matematik I |
| **Proje Konusu** | Konu No: 54 — Rasyonel Trigonometrik İntegraller |
| **Hazırlayan** | Ömer Faruk Kaya |
| **Öğrenci No** | `260501034` |
| **Bölüm** | Bilgisayar Mühendisliği |

---

## Matematiksel Arka Plan

Pay ve paydası $\sin x$ ve $\cos x$ polinomlarından oluşan $\int_a^b R(\sin x, \cos x)\,dx$ biçimindeki rasyonel trigonometrik integraller, $x \in (-\pi, \pi)$ aralığında tanımlanan **Weierstrass yarım açı dönüşümü** ile cebirsel rasyonel kesirlere indirgenir:

$$t = \tan\!\left(\frac{x}{2}\right) \quad \Longleftrightarrow \quad x = 2\arctan(t)$$

Bu parametrizasyon altında temel trigonometrik bileşenler ve diferansiyel elemanı aşağıdaki özdeşliklerle ifade edilir:

$$\sin x = \frac{2t}{1 + t^2}, \qquad \cos x = \frac{1 - t^2}{1 + t^2}, \qquad dx = \frac{2\,dt}{1 + t^2}$$

Sınır değerlerinin $t_1 = \tan(a/2)$ ve $t_2 = \tan(b/2)$ olarak güncellenmesiyle integral saf cebirsel bir yapıya dönüşür ve basit kesirlere ayırma yöntemiyle kapalı formda çözülür:

$$\int_a^b R(\sin x, \cos x)\,dx = \int_{t_1}^{t_2} R\!\left(\frac{2t}{1+t^2},\,\frac{1-t^2}{1+t^2}\right)\frac{2}{1+t^2}\,dt$$

---

## Yazılım Mimarisi ve Özellikler

`54_260501034_OmerFarukKaya.py` uygulaması dört ana aşamadan oluşur:

1. **Tekillik (Singularity) Denetimi:** İntegrasyon aralığı $[a, b]$ içerisinde $\cos(x/2) = 0$ yapan $x = (2k+1)\pi$ noktalarını ve payda köklerini önceden tarayarak tanımsızlık risklerini denetler.
2. **Sembolik Analitik Çözüm (`SymPy`):** Weierstrass dönüşümünü sembolik olarak uygular, kesri sadeleştirir ve kesin analitik integral sonucunu üretir.
3. **Sayısal Entegrasyon (`NumPy`):** Çift sayıda alt aralık ($n$) üzerinde vektörel dilimleme kullanarak **Bileşik Simpson 1/3** algoritmasını yüksek hızda çalıştırır.
4. **Yakınsama ve Hata Analizi (`Matplotlib`):** Farklı $n$ değerleri için mutlak hataları ($E_n = \vert{}I_{\text{analitik}} - S_n\vert{}$) hesaplar ve log-log ölçekte $\mathcal{O}(h^4)$ yakınsama eğimini görselleştirir.

---

## Depo Yapısı

```text
├── 54_260501034_OmerFarukKaya.py          # Sembolik ve sayısal integral çözücü ana kaynak kod
├── 54_260501034_OmerFarukKaya.pdf         # MAT111 proje final raporu
├── 54_260501034_OmerFarukKaya_Sunum.pptx  # Proje sunum dosyası (konuşmacı notları gömülü)
└── README.md                              # Proje dokümantasyonu
```

---

## Kurulum ve Çalıştırma

### 1. Depoyu Klonlayın
```bash
git clone [https://github.com/](https://github.com/)<kullanici-adin>/<repo-adin>.git
cd <repo-adin>
```

### 2. Gerekli Kütüphaneleri Yükleyin
```bash
pip install sympy numpy matplotlib
```

### 3. Programı Çalıştırın
```bash
python 54_260501034_OmerFarukKaya.py
```

---

## Deneysel Doğrulama Sonuçları

Geliştirilen yazılım iki farklı test problemi üzerinde doğrulanmıştır:

* **Örnek 1:** $I_1 = \displaystyle\int_0^{\pi/2} \frac{1}{2 + \cos x}\,dx = \frac{\pi}{3\sqrt{3}} \approx 0.604599788078$
* **Örnek 2:** $I_2 = \displaystyle\int_0^{\pi/3} \frac{1}{3 + 2\sin x + \cos x}\,dx = \arctan\!\left(1 + \frac{1}{\sqrt{3}}\right) - \frac{\pi}{4} \approx 0.220371220712$

### Bileşik Simpson 1/3 Yakınsama Özeti

| Alt Aralık ($n$) | Örnek 1 Sayısal ($S_n$) | Örnek 1 Mutlak Hata | Örnek 2 Sayısal ($S_n$) | Örnek 2 Mutlak Hata |
| :---: | :---: | :---: | :---: | :---: |
| $n = 4$ | `0.604619708564` | $1.9920 \times 10^{-5}$ | `0.220377376269` | $6.1556 \times 10^{-6}$ |
| $n = 10$ | `0.604600226682` | $4.3860 \times 10^{-7}$ | `0.220371381923` | $1.6121 \times 10^{-7}$ |
| $n = 20$ | `0.604599814753` | $2.6675 \times 10^{-8}$ | `0.220371230821` | $1.0109 \times 10^{-8}$ |
| $n = 50$ | `0.604599788756` | $6.7748 \times 10^{-10}$ | `0.220371220971` | $2.5901 \times 10^{-10}$ |
| $n = 100$ | `0.604599788120` | $4.2294 \times 10^{-11}$ | `0.220371220729` | $1.6190 \times 10^{-11}$ |

Alt aralık sayısı $10$ kat artırıldığında ($n = 10 \rightarrow n = 100$) mutlak hatanın yaklaşık $10^4 = 10.000$ kat azaldığı gözlemlenmiş ve yöntemin teorik $\mathcal{O}(h^4)$ yakınsama hızı deneysel olarak doğrulanmıştır.

---

## Kaynakça

1. G. B. Thomas, M. D. Weir, J. Hass, *Thomas' Calculus*, 14th ed. Pearson, 2018.
2. R. L. Burden, J. D. Faires, A. M. Burden, *Numerical Analysis*, 10th ed. Cengage Learning, 2016.
3. SymPy Development Team, *SymPy Documentation: Symbolic Integration*. [Çevrimiçi]. Erişim: https://docs.sympy.org/

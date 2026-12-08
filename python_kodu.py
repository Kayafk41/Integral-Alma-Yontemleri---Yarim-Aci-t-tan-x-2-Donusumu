# ==============================================================================
# Ders          : MAT111 Matematik I (2026-2027 Guz Donemi)
# Konu No       : 54
# Proje Basligi : Rasyonel trigonometrik integraller
# Izlence       : Integral Alma Yontemleri - Yarim Aci (t = tan(x/2)) Donusumu
# Hazirlayan    : 260501034 - Omer Faruk Kaya
# ==============================================================================

import numpy as np
import sympy as sp
import matplotlib.pyplot as plt


def weierstrass_donusumu_uygula(ifade_x, x, t):
    """
    R(sin(x), cos(x)) bicimindeki trigonometrik rasyonel ifadeyi
    t = tan(x/2) Weierstrass donusumu kullanarak t degiskenine bagli
    rasyonel bir fonksiyona donusturur.
    """
    sin_t = (2 * t) / (1 + t**2)
    cos_t = (1 - t**2) / (1 + t**2)
    tan_t = (2 * t) / (1 - t**2)
    dx_dt = 2 / (1 + t**2)

    ifade_t = ifade_x.subs({
        sp.sin(x): sin_t,
        sp.cos(x): cos_t,
        sp.tan(x): tan_t
    })
    integrand_t = sp.simplify(ifade_t * dx_dt)
    return integrand_t


def tekillik_kontrolu(a, b):
    """
    t = tan(x/2) donusumunun tanimsiz oldugu x = (2k + 1)*pi
    noktalarinin [a, b] araliginda yer alip almadigini kontrol eder.
    """
    k_min = int(np.floor((a / np.pi - 1) / 2)) + 1
    k_max = int(np.ceil((b / np.pi - 1) / 2)) - 1
    return [(2 * k + 1) * np.pi for k in range(k_min, k_max + 1)]


def bilesik_simpson_1_3(f, a, b, n):
    """
    [a, b] araliginda n alt aralik (n cift tam sayi) icin
    Bilesik Simpson 1/3 Kurali ile sayisal integral hesaplar.
    """
    if n % 2 != 0:
        raise ValueError("Simpson 1/3 kurali icin alt aralik sayisi (n) cift olmalidir.")

    h = (b - a) / n
    x_noktalari = np.linspace(a, b, n + 1)
    y_noktalari = f(x_noktalari)

    sonuc = (h / 3.0) * (
        y_noktalari[0]
        + y_noktalari[-1]
        + 4.0 * np.sum(y_noktalari[1:-1:2])
        + 2.0 * np.sum(y_noktalari[2:-2:2])
    )
    return float(sonuc)


def problemi_coz_ve_dogrula(ornek_adi, ifade_x, a, b, a_sym, b_sym, x, t):
    """
    Verilen trigonometrik rasyonel integral icin:
    1) Tekillik sinirlarini denetler,
    2) Weierstrass donusumu ile sembolik analitik cozumu uretir,
    3) Bilesik Simpson 1/3 Kurali ile farkli n degerleri icin hata analizi yapar.
    """
    print("=" * 72)
    print(f"{ornek_adi}: int_[{a:.4f}]^[{b:.4f}] ({ifade_x}) dx")
    print("=" * 72)

    tekillikler = tekillik_kontrolu(a, b)
    if tekillikler:
        print(f"[UYARI] Aralik icinde t = tan(x/2) tekilligi bulundu: {tekillikler}")
        print("Aralik tekillik noktasindan bolunerek genellestirilmis integral incelenmelidir.")
        return None

    # 1. Adim: Weierstrass donusumu ile rasyonel fonksiyona gecis
    integrand_t = weierstrass_donusumu_uygula(ifade_x, x, t)
    belirsiz_t = sp.integrate(integrand_t, t)
    belirsiz_x = sp.simplify(belirsiz_t.subs(t, sp.tan(x / 2)))

    # 2. Adim: Sinir donusumu t_alt = tan(a/2), t_ust = tan(b/2) ile kesin sonuc
    t_alt = sp.tan(a_sym / 2)
    t_ust = sp.tan(b_sym / 2)
    analitik_tam = sp.simplify(sp.integrate(integrand_t, (t, t_alt, t_ust)))
    analitik_deger = float(analitik_tam.evalf())

    print(f"1) t-duzleminde rasyonel integrand g(t) : {integrand_t}")
    print(f"2) t'ye gore belirsiz integral           : {belirsiz_t} + C")
    print(f"3) x'e geri donusturulmus sonuc          : {belirsiz_x} + C")
    print(f"4) Analitik belirli integral             : {analitik_tam} = {analitik_deger:.12f}\n")

    # 3. Adim: Bilesik Simpson 1/3 Kurali ile sayisal dogrulama ve yakinsama analizi
    f_num = sp.lambdify(x, ifade_x, "numpy")
    n_listesi = [4, 10, 20, 50, 100]
    hatalar = []

    print(f"{'n (Alt Aralik)':>14} | {'Simpson 1/3 Sonucu':>20} | {'Mutlak Hata |I - S_n|':>22}")
    print("-" * 62)
    for n in n_listesi:
        sayisal_deger = bilesik_simpson_1_3(f_num, a, b, n)
        mutlak_hata = abs(analitik_deger - sayisal_deger)
        hatalar.append(mutlak_hata)
        print(f"{n:>14} | {sayisal_deger:>20.12f} | {mutlak_hata:>22.3e}")
    print()

    return {
        "ad": ornek_adi,
        "ifade_str": str(ifade_x),
        "f_num": f_num,
        "a": a,
        "b": b,
        "analitik": analitik_deger,
        "n_listesi": n_listesi,
        "hatalar": hatalar,
    }


def grafikleri_ciz(sonuclar):
    """
    Iki ornek icin integrali alinan alanlari ve Simpson 1/3 yakinsama
    hatalarini (log-log) tek bir sekilde gorsellestirir.
    """
    fig, eksenler = plt.subplots(2, 2, figsize=(12, 8))

    for idx, veri in enumerate(sonuclar):
        # Sol grafik: Fonksiyon egrisi ve tarali integral alani
        ax_alan = eksenler[idx, 0]
        x_vals = np.linspace(veri["a"], veri["b"], 400)
        y_vals = veri["f_num"](x_vals)
        ax_alan.plot(x_vals, y_vals, color="navy", linewidth=2, label=f"f(x) = {veri['ifade_str']}")
        ax_alan.fill_between(x_vals, y_vals, color="skyblue", alpha=0.45,
                             label=f"Alan = {veri['analitik']:.6f}")
        ax_alan.set_title(f"{veri['ad']}: Belirli Integral Alani")
        ax_alan.set_xlabel("x (radyan)")
        ax_alan.set_ylabel("f(x)")
        ax_alan.grid(True, linestyle="--", alpha=0.6)
        ax_alan.legend()

        # Sag grafik: Alt aralik sayisina (n) gore mutlak hata yakinsamasi
        ax_hata = eksenler[idx, 1]
        ax_hata.loglog(veri["n_listesi"], veri["hatalar"], marker="o", color="crimson", linewidth=2)
        ax_hata.set_title(f"{veri['ad']}: Simpson 1/3 Hata Yakinsamasi (O(h^4))")
        ax_hata.set_xlabel("Alt aralik sayisi (n)")
        ax_hata.set_ylabel("Mutlak Hata")
        ax_hata.grid(True, which="both", linestyle="--", alpha=0.6)

    plt.tight_layout()
    plt.savefig("54_260501034_OmerFarukKaya_grafik.png", dpi=300)
    plt.show()


if __name__ == "__main__":
    x_sembol = sp.Symbol("x", real=True)
    t_sembol = sp.Symbol("t", real=True)

    # Ornek Girdi 1: int_0^(pi/2) 1 / (2 + cos(x)) dx = pi / (3*sqrt(3))
    sonuc_1 = problemi_coz_ve_dogrula(
        ornek_adi="Ornek 1",
        ifade_x=1 / (2 + sp.cos(x_sembol)),
        a=0.0,
        b=np.pi / 2,
        a_sym=sp.Integer(0),
        b_sym=sp.pi / 2,
        x=x_sembol,
        t=t_sembol,
    )

    # Ornek Girdi 2: int_0^(pi/3) 1 / (3 + 2*sin(x) + cos(x)) dx
    sonuc_2 = problemi_coz_ve_dogrula(
        ornek_adi="Ornek 2",
        ifade_x=1 / (3 + 2 * sp.sin(x_sembol) + sp.cos(x_sembol)),
        a=0.0,
        b=np.pi / 3,
        a_sym=sp.Integer(0),
        b_sym=sp.pi / 3,
        x=x_sembol,
        t=t_sembol,
    )

    # Sinir / Tekillik Testi: [0, 2*pi] araliginda x = pi tekilligini yakalama
    problemi_coz_ve_dogrula(
        ornek_adi="Tekillik Kontrol Testi",
        ifade_x=1 / (2 + sp.cos(x_sembol)),
        a=0.0,
        b=2 * np.pi,
        a_sym=sp.Integer(0),
        b_sym=2 * sp.pi,
        x=x_sembol,
        t=t_sembol,
    )

    gecerli_sonuclar = [s for s in (sonuc_1, sonuc_2) if s is not None]
    if gecerli_sonuclar:
        grafikleri_ciz(gecerli_sonuclar)

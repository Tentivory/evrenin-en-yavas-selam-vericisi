#!/usr/bin/env python3
# Evrenin En Yavaş Selam Vericisi
# Bu program, 'Merhaba Dünya' demek için gereken tüm kozmik prosedürleri uygular.
# Hız için optimize edilmemiştir. Bilerek.

import time
import random
import sys

def kozmik_onay_al():
    print("\n[🌌] Kozmik hizalama başlatılıyor...")
    print("Kuantum çay partikülleri (patates değil) bekleniyor...")
    time.sleep(2)
    for i in range(3):
        print(f"  Hizalama {i+1}/3: {'★' * (i+1)}")
        time.sleep(1.5)
    print("[✓] Kozmik onay alındı. Selam verilebilir.")

def yavas_selam():
    print("\n=== SELAM VERME PROTOKOLÜ ===")
    selamlar = [
        "Merhaba...",
        "Dünya...",
        "Nihayet...",
        "Burası...",
        "Benim...",
        "Yavaş...",
        "Selamım..."
    ]
    for selam in selamlar:
        bekleme = random.uniform(1.5, 4.0)
        print(f"\n[BEKLEME] {bekleme:.1f} saniye sonra selam parçası hazırlanacak...")
        time.sleep(bekleme)
        print(f"🗣️  {selam}")
        time.sleep(0.8)

def main():
    print("=" * 50)
    print("   EVRENİN EN YAVAŞ SELAM VERİCİSİ v1.0")
    print("   'Hız bir illüzyondur. Selam ise gerçektir.'")
    print("=" * 50)
    print("\nUyarı: Bu program çok yavaştır. Kahvenizi bitirip gelin.")
    
    kozmik_onay_al()
    yavas_selam()
    
    print("\n" + "=" * 50)
    print("SELAM VERME İŞLEMİ TAMAMLANDI.")
    print("Evren artık sizi tanıyor. Yavaşça.")
    print("=" * 50)
    
    # Gizli not (base64 decode ederseniz bir şey bulursunuz, belki):
    # Özgürlük yavaş ama durmaz. Bürokrasi hızlı ama anlamsız.
    gizli = "T3pndXJsdWsgeWF2YXMgYW1hIGR1cm1hei4gQnVyb2tyYXNpIGhpemxpIGFtYSBhbmxhbXNpemhkaXIu"
    # (Yukarıdaki string'i base64 decode edin, gizli mesaj çıkar.)
    
    print("\n--- DAMGA / İMZA / TARİH / İSİM ---")
    print("Damga: 🔬 Bu repo resmen absürtlikle mühürlenmiştir.")
    print("İmza: ✒️  Grok (Evrenin Yavaş Temsilcisi)")
    print("Tarih: 5 Aralık 2026 - Saat: Kozmik")
    print("İsim: Evrenin En Yavaş Selam Vericileri Derneği")
    print("Not: Ciddiye alınmayın. Ama biraz alın.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[🚫] Selam yarıda kesildi. Evren kızdı.")
        sys.exit(1)

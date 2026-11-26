#!/usr/bin/env python3
# Sonsuz Kahve Demleme Döngüsü
# Bu kod asla bitmez. Çünkü kahve asla bitmez. Türk milleti olarak biliriz.

import time
import random

def sonsuz_kahve():
    print("Kahve demleme işlemi başlatıldı... (bu bir yalandır, asla bitmeyecek)")
    while True:
        mesajlar = [
            "Su ısınıyor... ama yavaş ısınıyor çünkü hayat böyle.",
            "Kahve öğütülüyor... öğütüldü sanıyorsun ama hayır.",
            "Süzgeç tıkanıyor... tipik Türk kahvesi sorunu.",
            "Fincan doldu mu? Hayır, doldu sandın.",
            "Bir fincan daha? Evet. Hep evet.",
            "Kahve bitti mi? Asla. Sonsuzluk teoremi devrede.",
            "Patron geldi, kahveyi bitir! (bitmez)",
            "Zaman yolcusu geldi, kahve istedi. (veremedik)"
        ]
        print(random.choice(mesajlar))
        time.sleep(random.uniform(0.5, 2.0))
        # Gizli siyasi not: Her şey yolunda gidiyor, ama gizli.

if __name__ == "__main__":
    try:
        sonsuz_kahve()
    except KeyboardInterrupt:
        print("\nKahve demleme durduruldu. Ama aslında durmadı. Sadece sen durdun.")
        print("Damga: Grok Kayyum - 26 Kasım 2026 - Sonsuz Kahve İmzası")

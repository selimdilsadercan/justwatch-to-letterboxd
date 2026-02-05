import re
import csv
import html
import os

# Ayarlar
input_file = r'c:\Users\Lenovo\Desktop\Yeni klasör\justwatch.html'
output_csv = r'c:\Users\Lenovo\Desktop\Yeni klasör\letterboxd_import.csv'

def convert_to_csv():
    if not os.path.exists(input_file):
        print(f"Hata: {input_file} bulunamadı.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Film kartlarını ayır
    # title-card sınıfı her film/dizi için benzersiz bir kapsayıcıdır
    cards = content.split('class="title-card"')
    if len(cards) <= 1:
        print("Film bulunamadı. HTML yapısı farklı olabilir.")
        return

    movies = []
    # İlk eleman split sebebiyle boştur veya kart öncesi kısımdır, atlıyoruz
    for card in cards[1:]:
        # Başlık çekme (h2 içindeki metin)
        title_match = re.search(r'class="title-card-heading"[^>]*>\s*([^<]+?)\s*<span', card)
        if not title_match:
            title_match = re.search(r'class="title-card-heading"[^>]*>\s*([^<]+?)\s*</h2>', card)
        
        # Yıl çekme (info içindeki parantezli yıl)
        year_match = re.search(r'class="title-card-heading__info"[^>]*>\s*\(([\d]{4})\)\s*</span>', card)
        
        if title_match:
            title = html.unescape(title_match.group(1).strip())
            year = year_match.group(1) if year_match else ""
            
            # Letterboxd için sadece Title ve Year yeterlidir (en güvenli eşleşme)
            movies.append({
                'Title': title,
                'Year': year
            })

    # CSV oluşturma
    # Letterboxd "Title, Year" formatını anlar
    with open(output_csv, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['Title', 'Year'])
        writer.writeheader()
        writer.writerows(movies)

    print(f"İşlem tamamlandı!")
    print(f"Sayılan film: {len(movies)}")
    print(f"CSV Dosyası: {output_csv}")
    print("\nLetterboxd'a nasıl import edilir:")
    print("1. Letterboxd'da 'Settings' > 'Import & Export' kısmına git.")
    print("2. 'Import Data' butonuna tıkla.")
    print(f"3. Bilgisayarındaki '{os.path.basename(output_csv)}' dosyasını seç.")

if __name__ == "__main__":
    convert_to_csv()

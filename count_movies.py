import re

file_path = r'c:\Users\Lenovo\Desktop\Yeni klasör\justwatch.html'

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # JustWatch typically uses "title-card" for each item in the list
    count = content.count('class="title-card"')
    
    print(f"Toplam film/dizi sayısı: {count}")

    # Optionally, let's try to extract some titles to be sure
    titles = re.findall(r'<h2[^>]*class="title-card-heading"[^>]*>\s*([^<]+?)\s*<span', content)
    if titles:
        print("\nBazı filmler:")
        for title in titles[:5]:
            print(f"- {title.strip()}")
            
except Exception as e:
    print(f"Hata: {e}")

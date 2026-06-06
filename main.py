import os
from bs4 import BeautifulSoup

HTML_DIR = 'offline_pages'


def kill_the_base_tag():
    print("🧹 Начинаю чистку ссылок от влияния сайта...")

    if not os.path.exists(HTML_DIR):
        print(f"❌ Папка {HTML_DIR} не найдена!")
        return

    pages = [f for f in os.listdir(HTML_DIR) if f.endswith('.html')]

    for page_name in pages:
        path = os.path.join(HTML_DIR, page_name)
        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                soup = BeautifulSoup(f.read(), 'html.parser')

            # 1. УДАЛЯЕМ ТЕГ <base> — он главный виновник 404 ошибки
            for base in soup.find_all('base'):
                base.decompose()

            # 2. ПРОВЕРЯЕМ ССЫЛКИ
            for a in soup.find_all('a', href=True):
                href = a['href']
                # Если ссылка начинается со слеша /, она будет вести на сайт.
                # Нам нужно, чтобы она вела на локальный файл.
                if href.startswith('/pages/metodiceskii-kabinet/'):
                    local_name = href.strip("/").replace("/", "_") + ".html"
                    a['href'] = local_name

            with open(path, 'w', encoding='utf-8') as f:
                f.write(soup.prettify())

        except Exception as e:
            print(f"⚠️ Ошибка в {page_name}: {e}")

    print(f"\n✅ ГОТОВО! Обработано страниц: {len(pages)}")
    print("Теперь открывай index.html и всё должно работать локально.")


if __name__ == "__main__":
    kill_the_base_tag()
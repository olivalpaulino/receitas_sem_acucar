"""
Script para baixar imagens do site original
Execute: python baixar_imagens.py
"""
import requests
from bs4 import BeautifulSoup
import os
from urllib.parse import urljoin, urlparse

def baixar_imagem(url, nome_arquivo):
    """Baixa uma imagem de uma URL"""
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        caminho_completo = os.path.join('images', nome_arquivo)
        with open(caminho_completo, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"✓ Baixado: {nome_arquivo}")
        return True
    except Exception as e:
        print(f"✗ Erro ao baixar {nome_arquivo}: {e}")
        return False

def main():
    url_site = "https://1001receitasdeliciosaszeroacucar.editoramaternum.com.br/promo29"
    
    print("Acessando o site...")
    try:
        response = requests.get(url_site)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Criar pasta images se não existir
        os.makedirs('images', exist_ok=True)
        
        # Encontrar todas as imagens
        imagens = soup.find_all('img')
        print(f"\nEncontradas {len(imagens)} imagens no site\n")
        
        # Baixar imagens
        contador = 1
        for img in imagens:
            src = img.get('src') or img.get('data-src')
            if src:
                # Converter URL relativa em absoluta
                img_url = urljoin(url_site, src)
                
                # Obter nome do arquivo
                parsed = urlparse(img_url)
                nome_arquivo = os.path.basename(parsed.path)
                
                # Se não tiver extensão, adicionar .jpg
                if not nome_arquivo or '.' not in nome_arquivo:
                    nome_arquivo = f"imagem_{contador}.jpg"
                
                baixar_imagem(img_url, nome_arquivo)
                contador += 1
        
        print("\n✓ Download concluído!")
        print("\nNota: Você pode precisar renomear as imagens manualmente")
        print("de acordo com os nomes esperados no index.html")
        
    except Exception as e:
        print(f"Erro ao acessar o site: {e}")
        print("\nVocê pode baixar as imagens manualmente:")
        print("1. Abra o site no navegador")
        print("2. Pressione F12 para abrir DevTools")
        print("3. Vá para a aba Network > Imagens")
        print("4. Recarregue a página")
        print("5. Baixe as imagens e salve na pasta 'images'")

if __name__ == "__main__":
    main()

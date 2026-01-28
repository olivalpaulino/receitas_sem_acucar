# Site - 1000+ Receitas Deliciosas Zero Açúcar

Este é um clone do site de vendas de receitas sem açúcar, glúten e lactose.

## Estrutura do Projeto

```
receitas_sem_acucar/
├── index.html          # Página principal
├── styles.css          # Estilos CSS
├── script.js           # JavaScript para interatividade
├── images/             # Pasta para imagens
│   └── README.md       # Instruções sobre as imagens
├── baixar_imagens.py   # Script para baixar imagens do site original
└── README.md           # Este arquivo
```

## Como Usar

### 1. Obter as Imagens

Você tem duas opções:

#### Opção A: Usar o script Python
```bash
pip install requests beautifulsoup4
python baixar_imagens.py
```

#### Opção B: Baixar Manualmente
1. Acesse o site original: https://1001receitasdeliciosaszeroacucar.editoramaternum.com.br/promo29
2. Abra o DevTools (F12)
3. Vá para Network > Imagens
4. Recarregue a página
5. Baixe as imagens e salve na pasta `images/` com os nomes corretos

### 2. Abrir o Site

Simplesmente abra o arquivo `index.html` no seu navegador ou use um servidor local:

```bash
# Com Python
python -m http.server 8000

# Com Node.js
npx http-server

# Com PHP
php -S localhost:8000
```

Depois acesse: http://localhost:8000

## Imagens Necessárias

Veja a lista completa em `images/README.md`

## Personalização

- **Cores**: Edite as variáveis de gradiente no `styles.css`
- **Links**: Altere os links de compra no `index.html` (procure por `https://pay.kiwify.com.br/`)
- **Conteúdo**: Edite os textos diretamente no `index.html`

## Características

- ✅ Design responsivo (mobile-friendly)
- ✅ Animações suaves
- ✅ Layout moderno e atraente
- ✅ Otimizado para conversão
- ✅ Compatível com todos os navegadores modernos

## Notas

- As imagens precisam ser baixadas do site original ou substituídas por imagens próprias
- Os links de compra apontam para o site original - altere conforme necessário
- O design é idêntico ao original, mantendo a mesma estrutura e layout

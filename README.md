# 🎮 Gerador Automático de Anúncios

Programa desktop para Windows que gera anúncios prontos (título, descrição,
características, informações importantes e observações) a partir de campos
simples: **Produto, Plataforma, Preço, Inclui e Entrega**.

Gera automaticamente **3 modelos diferentes** de anúncio (ordem, tom e
palavras diferentes), para você escolher o melhor ou publicar versões
distintas em canais diferentes (evitando parecer o mesmo anúncio copiado).

---

## ⚠️ Importante sobre este pacote

Este pacote contém o **código-fonte completo** do aplicativo, pronto para
virar um instalador `.exe` do Windows. Como o ambiente onde este projeto foi
gerado é Linux e sem acesso à internet, **não foi possível compilar o `.exe`
final aqui** — mas o processo no Windows é automático e leva poucos minutos
com o script `build.bat` incluso.

Você **não precisa saber programar**: basta seguir os 3 passos abaixo, uma
única vez.

---

## 🚀 Como gerar o instalador (.exe)

Existem dois caminhos. Escolha o que fizer mais sentido pra você:

- **Opção A — Nuvem, sem instalar nada no seu PC** (recomendado se você não
  tem Windows à mão, ou não quer mexer em Python/NSIS localmente).
- **Opção B — Local, no seu próprio Windows**, usando o `build.bat`.

---

### ✅ Opção A — Build automático na nuvem (GitHub Actions)

Este projeto já vem com um workflow pronto (`.github/workflows/build.yml`)
que compila o programa numa máquina **Windows real, gratuita, na nuvem**,
sem você precisar instalar Python, PyInstaller nem NSIS no seu computador.

1. Crie uma conta gratuita em https://github.com (se ainda não tiver).
2. Crie um repositório novo (pode ser privado), por exemplo `gerador-anuncios`.
3. Envie os arquivos desta pasta para o repositório. O jeito mais simples,
   sem usar linha de comando: na página do repositório, clique em
   **"Add file" → "Upload files"**, arraste todos os arquivos e pastas
   (incluindo a pasta `.github` e `assets`) e clique em **"Commit changes"**.
4. Vá na aba **"Actions"** do repositório. O build já deve iniciar
   automaticamente (ou clique em **"Build Instalador Windows" → "Run workflow"**
   se não iniciar sozinho).
5. Aguarde ~2–4 minutos até o ícone ficar verde (✅).
6. Clique no build concluído → na seção **"Artifacts"** (embaixo da página)
   → baixe **`GeradorDeAnuncios_Setup`**. Dentro do `.zip` baixado está o
   **`GeradorDeAnuncios_Setup.exe`** pronto — esse é o instalador final,
   compilado numa máquina Windows de verdade.

> Esse processo usa GitHub Actions, que é gratuito para esse tipo de uso
> (repositórios públicos têm minutos ilimitados; privados têm uma cota
> mensal gratuita generosa — este build usa poucos minutos).

---

### 🖥️ Opção B — Build local no seu Windows

### 1. Instale o Python (só na primeira vez)
Baixe em: https://www.python.org/downloads/
Durante a instalação, **marque a caixa "Add python.exe to PATH"**.

### 2. Instale o NSIS (só na primeira vez)
Baixe em: https://nsis.sourceforge.io/Download e instale normalmente
(next, next, next). Isso permite gerar o instalador `.exe` bonito, com
atalho na área de trabalho, no menu iniciar e desinstalador.

### 3. Rode o build
Extraia esta pasta em qualquer lugar do seu PC, entre nela e dê **duplo
clique em `build.bat`**.

O script vai:
1. Instalar automaticamente o `PyInstaller` (empacotador Python → .exe);
2. Gerar `dist\GeradorDeAnuncios.exe` (o programa em si);
3. Gerar `GeradorDeAnuncios_Setup.exe` (o **instalador final**, usando o NSIS).

Ao final, você terá o arquivo **`GeradorDeAnuncios_Setup.exe`** — é esse
arquivo que você distribui/executa para instalar o programa, com:
- Atalho na Área de Trabalho
- Atalho no Menu Iniciar
- Desinstalador em "Adicionar ou remover programas"
- Ícone personalizado

> Se preferir só o `.exe` do programa sem instalador, pode usar direto o
> `dist\GeradorDeAnuncios.exe` gerado no passo 2 — ele já funciona sozinho,
> não precisa do NSIS.

---

## 🖥️ Como usar o programa

1. Abra o **Gerador de Anúncios**.
2. Preencha os campos à esquerda:
   - **Produto** — ex: `Assassin's Creed Syndicate`
   - **Plataforma** — ex: `Ubisoft Connect`
   - **Preço** — ex: `R$ 5,90`
   - **Inclui** — ex: `Jogo completo`
   - **Entrega** — ex: `Imediata`
3. Clique em **✨ Gerar Anúncios**.
4. Nas abas à direita (**Modelo 1, 2 e 3**) você verá 3 versões prontas do
   anúncio, cada uma com título, descrição, características, informações
   importantes e observações — em ordem e palavras diferentes.
5. Use **📋 Copiar** para colar direto onde for anunciar (Discord, WhatsApp,
   Mercado Livre, grupos, etc.) ou **💾 Salvar .txt** para guardar o texto.
6. **Salvar todos os modelos** (rodapé) salva os 3 arquivos de uma vez numa
   pasta escolhida por você.

---

## 📁 Estrutura do projeto

```
GeradorAnuncios/
├── gerador_anuncios.py         → código-fonte do programa (Python + Tkinter)
├── assets/
│   └── icon.ico                → ícone do aplicativo/instalador
├── build.bat                   → (Opção B) gera o .exe e instalador localmente
├── installer.nsi               → script do instalador (NSIS)
├── .github/workflows/build.yml → (Opção A) build automático na nuvem
└── README.md                   → este arquivo
```

---

## 🛠️ Personalizando

- **Editar os textos dos 3 modelos**: abra `gerador_anuncios.py` e procure
  pelas funções `gerar_modelo_1`, `gerar_modelo_2` e `gerar_modelo_3`. Você
  pode reescrever livremente frases, emojis e ordem das seções.
- **Adicionar um 4º modelo**: crie uma nova função `gerar_modelo_4(dados)`
  seguindo o mesmo padrão e adicione uma entrada na lista `MODELOS` no topo
  do arquivo.
- **Trocar cores/tema**: edite o dicionário `COLORS` no início do arquivo.
- **Trocar o ícone**: substitua `assets/icon.ico` por outro arquivo `.ico`
  (mantenha o mesmo nome) antes de rodar `build.bat`.

---

## ❓ Problemas comuns

- **"Python não encontrado"** ao rodar `build.bat` → reinstale o Python
  marcando "Add python.exe to PATH", ou reinicie o computador após instalar.
- **"makensis não encontrado"** → o `.exe` do programa já foi gerado
  normalmente (`dist\GeradorDeAnuncios.exe`); só falta instalar o NSIS para
  também gerar o instalador com atalhos.
- **Antivírus alerta o instalador** → é comum com `.exe` gerados por
  PyInstaller/NSIS sem certificado digital (falso positivo). Você pode
  assinar digitalmente o executável se for distribuir publicamente.

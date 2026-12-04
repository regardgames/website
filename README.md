# Regard Games

Site institucional da Regard Games, estúdio de jogos e aplicativos lúdicos de Picos, Piauí, Brasil. Apresenta o estúdio e leva aos sites do Pontinhos e do VozViva. Estático (HTML, um CSS e um JavaScript pequeno e opcional), em português, inglês e espanhol, publicado pelo GitHub Pages a partir da raiz da `main`, no domínio `regardgames.com`.

O repositório é público apenas para a publicação do site. Não é um projeto de código aberto: veja [`LICENSE`](LICENSE). Como tudo o que está aqui fica acessível, não versione dados pessoais, rascunhos ou documentos internos.

## Ver localmente

```sh
python3 -m http.server 8000
```

Abra `http://localhost:8000/`. Os links internos são relativos, então as páginas também funcionam fora da raiz do domínio. Esse servidor não usa o `404.html` automaticamente: abra `/404.html` para conferir. No GitHub Pages ele é servido em qualquer endereço inexistente, por isso usa caminhos a partir de `/` e tem o CSS embutido.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `index.html`, `en/`, `es/` | Home (estúdio, produtos, valores, contato) em PT, EN e ES |
| `contato/`, `en/contact/`, `es/contacto/` | Contato (só e-mail, sem formulário) |
| `privacidade/`, `en/privacy/`, `es/privacidad/` | Política de privacidade do site |
| `aviso-legal/`, `en/legal-notice/`, `es/aviso-legal/` | Aviso legal |
| `404.html` | Página não encontrada (única, trilíngue, autocontida) |
| `style.css` | Design system e estilos de todas as páginas |
| `script.js` | Fecha o menu de idioma com Esc ou clique fora (o site funciona sem ele) |
| `assets/marca/` | Logotipo, símbolo e favicons (SVG e PNG) |
| `assets/produtos/` | Ícones e captura de tela dos produtos (WebP) |
| `assets/og/` | Imagem de compartilhamento (1200 × 630) |
| `apple-touch-icon.png` | Ícone para a tela inicial do iOS (180 × 180) |
| `partials/` | Partes compartilhadas por idioma: `head`, `header`, `footer` |
| `tools/build.py` | Copia as partes compartilhadas para as páginas |
| `robots.txt`, `.well-known/tdmrep.json` | Reserva de mineração de dados |
| `sitemap.xml` | Páginas indexáveis, com as alternativas de idioma |
| `CNAME`, `.nojekyll` | Configuração do GitHub Pages |

O português fica na raiz; inglês e espanhol em `/en/` e `/es/`, com endereços traduzidos. Cada página é um `index.html` numa pasta, e os links apontam para a pasta com barra final (`../contato/`), nunca para `index.html`. Não há redirecionamento por idioma do navegador: o seletor de idioma leva à página equivalente.

## Cabeçalho, rodapé e `<head>`

As partes repetidas ficam em `partials/<parte>.<idioma>.html`:

- `head`: canonical, `hreflang` (PT, EN, ES e `x-default`), Open Graph, Twitter, favicons, CSS, JS e a meta `tdm-reservation`;
- `header`: link de pular, logotipo, navegação e seletor de idioma;
- `footer`: rodapé com produtos, links do estúdio, idiomas e linha legal.

Edite o arquivo em `partials/` (nunca direto nas páginas) e rode:

```sh
python3 tools/build.py
```

O script substitui o que estiver entre `<!-- head:start -->` e `<!-- head:end -->` (e o mesmo para `header` e `footer`) e preenche os marcadores `{{...}}`: caminhos relativos (`{{root}}`, `{{home}}`, `{{contato}}`, `{{privacidade}}`, `{{aviso}}`), a página equivalente em cada idioma (`{{pt}}`, `{{en}}`, `{{es}}`), o idioma atual (`{{cur_pt}}`...), as URLs absolutas (`{{url}}`, `{{url_pt}}`...) e a versão dos arquivos (`{{v}}`). O título, a descrição e o `og:title`/`og:description` de cada página ficam na própria página, antes do bloco `head`.

No início do `tools/build.py`:

- `BASE` é o domínio usado nas URLs absolutas (canonical, `hreflang`, Open Graph). Se mudar, atualize também o `sitemap.xml`, o `robots.txt`, o `.well-known/tdmrep.json`, o `CNAME` e o JSON-LD das três homes.
- `VERSION` é o número do `?v=` do CSS e do JS. **Ao alterar `style.css` ou `script.js`, aumente `VERSION` e rode o script**, para ninguém receber a página nova com o arquivo antigo em cache. O `404.html` tem o CSS embutido: ao mudar tokens ou componentes usados nele, atualize o bloco `<style>` dele também.
- `PAGES` é o mapa de páginas por idioma. Página nova: crie o `index.html` com os seis marcadores (copie uma página parecida), acrescente a página em `PAGES`, rode o script e inclua as três URLs no `sitemap.xml`.

## Design system

Tema claro por padrão e tema escuro automático (`prefers-color-scheme`), sem botão de troca; um único `style.css`, sem framework e sem fontes, scripts, imagens ou rastreadores externos. A marca é a grade de pontos ligados: o R traçado ponto a ponto, o traço redondo e o ponto amarelo.

### Tokens

Os tokens ficam no início do `style.css`, com o bloco do tema escuro logo depois. Componentes usam tokens, não cores, tamanhos ou raios literais (exceções: medidas de ilustração e larguras máximas pontuais).

| Grupo | Prefixo | Uso |
|---|---|---|
| Marca | `--brand-*` | Violeta, Tinta, Sol, Lilás e Coral (iguais nos dois temas) |
| Cor | `--color-*` | Superfícies, texto, ação, bordas; mudam no tema escuro |
| Tom de produto | `--product-*` | Só dentro de `[data-product="pontinhos"]` e `[data-product="vozviva"]` |
| Tipografia | `--font-*`, `--text-*`, `--weight-*`, `--leading-*`, `--tracking-*` | Só fontes do sistema |
| Espaço | `--space-1` a `--space-9`, `--space-grid`, `--space-section` | Base de 4px |
| Larguras e alvos | `--gutter`, `--width-*`, `--size-target*` | Alvos de 44px (24px no rodapé e na trilha) |
| Forma e sombra | `--radius-*`, `--border-*`, `--shadow-*` | Sombra sólida curta nos cartões ("peça de tabuleiro") |
| Foco, movimento, camadas | `--focus-*`, `--duration`, `--ease`, `--lift`, `--z-*` | |

### Organização do `style.css`

Tokens (e tema escuro), base, utilitários, componentes, tons de produto, media queries e movimento reduzido. É mobile-first, com três pontos de quebra em `em` (reagem ao texto ampliado): `40em` (sm, 640px), `56em` (md, 896px) e `72em` (lg, 1152px), um bloco por ponto no fim do arquivo. Não crie outros sem documentar aqui.

### Componentes

| Componente | Classes principais | Observações |
|---|---|---|
| Utilitários | `.wrap`, `.sr-only`, `.skip`, `.dot-grid`, `.on-inverse` | `.skip` é o primeiro elemento do `body`. Fundo escuro recebe `.on-inverse` (foco amarelo) |
| Cabeçalho | `.site-header`, `.brand`, `.nav` | Logotipo em `<picture>`: versão negativa no tema escuro |
| Seletor de idioma | `details.lang-menu` | Sem JavaScript; atual com `aria-current` e ponto `●`; sem bandeiras |
| Botão | `.button` com `.button-primary`, `.button-secondary` ou `.button-on-inverse` | Um primário por área. Seta `→`/`↗` com `aria-hidden` |
| Introdução de seção | `.kicker`, `.section-intro`, `.lead` | O kicker não é título |
| Hero | `.hero`, `.hero-copy`, `.hero-visual` | Visual decorativo (`aria-hidden`) |
| Cartão de produto | `.product-card[data-product]`, `.product-head`, `.product-icon`, `.product-kind`, `.product-note`, `.product-links`, `.product-shot`, `.product-visual` | No desktop, o 2º cartão inverte o lado da mídia. `.has-visual` (sem captura) mostra o ícone grande no lugar da mídia |
| Selo | `ul.badges > li.badge` | Texto, não link; símbolo geométrico decorativo |
| Valores | `section.band`, `ul.values` | Até 5 itens; ícones SVG inline monolineares |
| Cartão de contato | `.contact-card.on-inverse` | Um por página |
| Página de contato | `.page-intro`, `.channels`, `.channel`, `.channel-email`, `.contact-note` | Só `mailto:` |
| Trilha | `nav.crumbs` | Último item com `aria-current="page"` |
| Texto legal | `.legal`, `.legal-updated`, `.legal-language`, `.legal-summary`, `.legal-toc`, `dl.data-list` | Âncoras (`id`) iguais nos três idiomas |
| Rodapé | `.site-footer`, `.footer-cols`, `.footer-brand`, `.footer-col`, `.footer-legal` | Editado em `partials/` |

### Regras de uso

- Um `h1` por página, sem pular níveis. Nada de `<br>` para compor títulos.
- Todo texto precisa caber com 40% a mais de comprimento: sem `nowrap` (exceto `.sr-only`), larguras fixas ou reticências.
- Contraste: 4,5:1 para texto normal, 3:1 para texto grande e elementos gráficos, nos dois temas. Sol (`--color-highlight`) e Coral nunca como texto sobre fundo claro.
- Foco sempre visível. Movimento só em resposta a hover ou foco, e desligado com `prefers-reduced-motion`.
- Enfeites (pontos, setas, símbolos dos selos, ícones) com `aria-hidden`. Nenhuma informação só por cor ou forma.
- Imagens com `width`, `height` e `alt`; `loading="lazy"` fora da primeira tela. Ícones e capturas dos produtos com as cores originais.
- Nomes de produto com `translate="no"`. Links para os sites dos produtos abrem na mesma aba e levam `?lang=en`/`?lang=es` nas páginas em inglês e espanhol.
- Componente novo é descrito neste README antes de entrar no CSS.

Antes de publicar uma mudança visual, confira em 320px, 640px, 896px, 1152px e 1440px, nos temas claro e escuro, com texto a 200%, só pelo teclado e sem JavaScript.

## Proteção contra mineração de dados

`robots.txt` bloqueia os robôs de treinamento listados nele (os de busca continuam liberados); `.well-known/tdmrep.json` e a meta `tdm-reservation` sinalizam a reserva de direitos (Diretiva (UE) 2019/790, art. 4º, nº 3). Toda página nova leva a meta (ela vem do `partials/head.*.html`; no `404.html`, está escrita nele).

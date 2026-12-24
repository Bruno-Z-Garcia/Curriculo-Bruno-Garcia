# Currículo de Bruno Garcia

O currículo em português, inglês e espanhol: **https://zarcia.com.br/curriculo-bruno-garcia**
([English](https://zarcia.com.br/en/curriculo-bruno-garcia), [Español](https://zarcia.com.br/es/curriculo-bruno-garcia)).

Aqui fica o conteúdo. A página é do site da ZARCIA; este repositório gera os PDFs e entrega a ela o texto, a foto, as
logos e os certificados.

## O que tem na pasta

| Arquivo | Para que serve |
|---|---|
| `curriculo.yaml` | todo o conteúdo, nos três idiomas: é só aqui que se edita |
| `gerar_pdf.py` | gera os três PDFs em `assets/` |
| `publicar.py` | gera os PDFs e copia tudo para a pasta do portal |
| `assets/Certificados/` | os certificados em PDF |
| `assets/Clientes/` | as logos |
| `assets/Telas/` | as telas do portal e dos robôs, só com dados inventados |
| `assets/Foto_perfil.jpg` | a foto |
| `assets/banner-linkedin.png` | a capa do perfil no LinkedIn |
| `index*.html`, `style.css` | o endereço antigo, no GitHub Pages: só leva para a página nova |

## Preparar (uma vez em cada máquina)

```
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

## Mudar alguma coisa

1. Editar o `curriculo.yaml`. Texto que muda com o idioma vai em `pt`, `en` e `es`; o que é igual nos três vai direto.
2. Rodar `.venv\Scripts\python publicar.py`. O portal é procurado na pasta ao lado (`..\ZARCIA`); em outro lugar, passar
   o caminho: `publicar.py <pasta>`.
3. Conferir a página no portal e subir a versão dele. O `publicar.py` não põe nada no ar.

**Certificado novo**: pôr o PDF em `assets/Certificados` e acrescentar a entrada em `certificados` (nome, arquivo, data,
carga horária e a credencial). O `publicar.py` faz as duas imagens dele: a da lista e a `-grande`, que abre no clique com o botão
de baixar o PDF. **Logo nova**: a versão branca, com fundo transparente, em `assets/Clientes`, e a entrada em
`clientes`.

O cartão que aparece quando o endereço é colado numa conversa (`static/curriculo/cartao.jpg`, no portal) é uma foto da
abertura da página: se mudar o nome, o cargo ou a frase, precisa ser refeito.

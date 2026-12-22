# Site de Rosangela Gomes

Site institucional de uma página. Hipnoterapeuta e Terapeuta Integrativa em Araraquara/SP.

## Pastas

- `site/`: o que vai para a hospedagem. `index.html` já traz CSS, JavaScript e fotos dentro dele.
- `fonte/`: o que serve para editar.
  - `template.html`: o modelo com todo o texto e o visual.
  - `build.py`: os dados da profissional no topo (WhatsApp, Instagram, cidade, endereço, domínio) e os textos do método, temas e dúvidas.
  - `fotos/`: as fotos usadas no site. Os originais ficam em `fotos/originais/`.
  - `gerar_imagens.py`: gera a imagem de compartilhamento (`og-image.jpg`) e os ícones.
  - `fontes-locais/`: Fraunces e Public Sans, usadas só para gerar as imagens.

## Como atualizar

1. Abra `fonte/build.py` e mude o que precisar no bloco "DADOS DA PROFISSIONAL".
   - Endereço: preencha `RUA` (ex.: `"R. Exemplo, 2236, Centro"`) e `CEP`. O cartão do consultório, o link "Ver no mapa", o rodapé e os dados para o Google mudam sozinhos.
   - Domínio: troque `DOMINIO` pelo endereço final do site (sem barra no fim).
2. Para trocar uma foto, substitua o arquivo em `fonte/fotos/` com o mesmo nome (até 1000px de largura).
3. Se mudar o nome, a foto do topo ou a frase, rode `python3 fonte/gerar_imagens.py` e aumente `OG_V` em `build.py`.
4. Rode `python3 fonte/build.py`. O arquivo `site/index.html` é gerado de novo.

## Publicar na Vercel

O `vercel.json` já manda publicar a pasta `site/` sem build. Depois do primeiro deploy:

1. Copie o endereço final que a Vercel mostrar e coloque em `DOMINIO`, no `build.py`.
2. Rode o build, suba de novo e confira se a imagem de compartilhamento aparece no WhatsApp.
3. O WhatsApp guarda a prévia em cache. Para testar, mande o link com `?v=2` no fim.

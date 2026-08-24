---
name: install-dev-tools
description: Instala ferramentas importantes de desenvolvimento (graphifyy, openspec, etc) no ambiente.
---

# Install Dev Tools

Esta skill auxilia a configurar o ambiente de desenvolvimento instalando pacotes e CLI úteis que potencializam a exploração, análise de código e criação de documentação.

## Quando Utilizar

- Quando o usuário quiser preparar um novo ambiente de projeto com as ferramentas padrão.
- Quando ocorrerem erros do tipo "command not found" referentes a ferramentas como `graphifyy` ou `openspec`.
- Ao necessitar mapear projetos usando graphifyy ou documentar via openspec.

## Ferramentas Incluídas

- **Graphifyy**: Uma biblioteca para transformar código, documentos ou dados em knowledge graphs úteis.
- **OpenSpec**: Uma ferramenta para manipulação e geração de especificações no ecossistema Fission.

## Passo a Passo de Execução

1. **Instalação do Graphifyy**
   Execute o seguinte comando para instalar o pacote Python no ambiente global (ou virtualenv ativo):
   ```bash
   pip install graphifyy
   ```
   *Nota: Caso o comando seja cancelado ou apresente timeout, avise o usuário e sugira tentar rodar manualmente, ou rode com as flags pertinentes de proxy/timeout.*

2. **Instalação do OpenSpec**
   Execute o seguinte comando para instalar o utilitário NodeJS globalmente:
   ```bash
   npm install -g @fission-ai/openspec@latest
   ```
   *Nota: Se houver problemas de permissão, recomende o uso de `sudo` ou que o usuário utilize o nvm (Node Version Manager).*

3. **Validação**
   Após rodar os comandos, verifique se foram instalados com sucesso executando um rápido help ou versionamento (ex: `npm ls -g @fission-ai/openspec` ou `pip show graphifyy`).

## Extensibilidade

Se o usuário desejar incluir novas ferramentas ao longo do tempo (ex: linters globais, ferramentas de formatação), basta instruir a adição de mais tópicos nesta documentação.

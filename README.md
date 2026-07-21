# 🔄 Renomeador de Arquivos LPM

> Este guia rápido explica como utilizar o **Renomeador de Arquivos** de forma correta, segura e eficiente diretamente da rede da empresa.

---

## 📂 1. Estrutura e Acesso

O programa está instalado na pasta da rede. Para facilitar o uso, você pode criar um atalho do arquivo principal executável na sua Área de Trabalho:
`Clique com o botão direito -> Enviar para -> Área de Trabalho`

> ⚠️ **IMPORTANTE:** Nunca separe o arquivo executável da pasta `Sistema` que está ao lado dele, caso contrário o programa não irá abrir.

---

## 🛠️ 2. Passo a Passo para Renomear

Siga rigorosamente a ordem dos botões na tela do aplicativo:

### Passo 1: Selecionar a Pasta
* Clique no botão **"Buscar"** no topo da tela.
* Selecione a pasta onde estão guardados os arquivos que você deseja renomear.

### Passo 2: Gerar a Planilha Temporária
* Clique no botão **"1. GERAR LISTA NO EXCEL"**.
* O programa vai ler todos os arquivos da pasta em ordem alfabética natural (a mesma do Windows Explorer) e abrirá automaticamente uma planilha temporária com duas abas no seu Excel.

### Passo 3: Utilizar a Aba "Modelo" *(Opcional, para ajudar)*
* Na planilha aberta, mude para a segunda aba chamada **Modelo**.
* Esta aba serve para você montar o novo nome juntando partes.
  * **Coluna A (Nome Base):** Digite ou cole o texto fixo do arquivo.
  * **Coluna B (Numeração):** Digite a numeração (Ex: `001`, `002`). Ela já está configurada para *NÃO* apagar os zeros à esquerda.
  * **Coluna C (Extensão):** Digite a extensão do arquivo (Ex: `.dwg`, `.pdf`).
  * **Coluna D (Concatenado):** Esta coluna gerará o nome final completo automaticamente usando as colunas A, B e C.

### Passo 4: Preencher a Aba "Arquivos" *(Obrigatório)*
* Volte para a primeira aba da planilha chamada **Arquivos**.
* A coluna **"Nome Atual"** mostra os nomes como estão hoje na pasta.
* A coluna **"Novo Nome"** estará totalmente vazia.
* Copie os nomes finais desejados (que você gerou na aba Modelo ou trouxe de outra listagem) e cole-os na coluna **"Novo Nome"**, alinhando exatamente com o seu respectivo "Nome Atual".

### Passo 5: Salvar e Fechar o Excel *(CRÍTICO)*
* Após preencher a coluna "Novo Nome", **SALVE** a planilha.
* Em seguida, **FECHE o Excel por completo**. 
* *Se você deixar o Excel aberto, o Windows bloqueará o arquivo e o programa não conseguirá aplicar as alterações.*

### Passo 6: Executar a Renomeação
* Volte para a tela do programa e clique no botão **"2. EXECUTAR RENOMEAÇÃO AGORA"**.
* O programa processará a alteração de todos os arquivos de uma vez.
* Ao final, uma mensagem avisará a quantidade de Sucessos e Erros.
* A planilha temporária será apagada da pasta automaticamente para não deixar lixo.

---

## 🚨 3. Regras de Ouro e Cuidados

* 🛑 **ERRO "#REF!":** Se você copiar os arquivos da coluna "Concatenado" e colar normalmente na coluna "Novo Nome", pode aparecer o erro `#REF!` nas células. Isso acontece por se tratar de uma fórmula. Para evitar, cole apertando com o botão direito do mouse e selecionando a opção **"Colar Valores"**.
* ❌ **FECHE O EXCEL:** O erro mais comum é clicar no botão 2 com a planilha ainda aberta no computador. Lembre-se sempre de salvar e fechar.
* ⚠️ **NÃO ALTERE AS ABAS:** Não mude os nomes das abas (*Arquivos* e *Modelo*) e não altere os títulos das colunas na primeira aba, pois o robô lê exatamente esses nomes para trabalhar.
* ⚪ **LINHAS EM BRANCO:** Se você deixar a célula da coluna "Novo Nome" em branco, o programa simplesmente ignorará aquele arquivo e ele continuará com o nome antigo, sem gerar erros para o restante da lista.
* 🔐 **PERMISSÕES DE REDE:** Certifique-se de que você possui permissão para editar e excluir arquivos na pasta selecionada para a renomeação.

---

<div align="center">
  <em>Developed by LPM</em>
</div>
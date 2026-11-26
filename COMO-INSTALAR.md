# Acompanhamento PPAP – servidor compartilhado

## 1. Escolher o computador
Use um PC ou servidor que **fique sempre ligado** e esteja na rede da empresa, com **Python 3** instalado
(marque "Add Python to PATH" ao instalar).

## 2. Copiar a pasta
Copie para ele estes arquivos, juntos na mesma pasta:
- `Acompanhamento PPAP.html`
- `servidor.py`
- `iniciar-servidor.bat`
- `dados-iniciais.js` (opcional, **não está no GitHub** porque tem dados reais; copie à mão)

## 3. Iniciar
Dê dois cliques em `iniciar-servidor.bat`. A janela precisa ficar aberta.
Na primeira vez, o Windows pergunta sobre o firewall: permita em **Redes privadas/de domínio**.
Se isso não aparecer, peça para a TI liberar a **porta TCP 8080**.

## 4. Acessar
Descubra o nome do PC (`hostname`) ou o IP (`ipconfig`). Depois todos acessam no navegador:

    http://NOME-DO-PC:8080

**Importante:** abra sempre por esse endereço, não pelo arquivo .html, senão os dados não são compartilhados.

## 5. Primeira carga dos dados
O servidor começa vazio. A primeira pessoa que abrir o endereço e salvar qualquer alteração
envia os dados que tem no navegador para o servidor. Faça isso com quem tem a versão mais
atualizada. Depois disso, todos passam a ver os mesmos dados.

## Onde ficam os dados
- `dados\dados.json`: os dados atuais
- `dados\backup\`: uma cópia antes de cada gravação (guarda as 200 últimas)

Para restaurar, pare o servidor, copie um backup por cima do `dados.json` e inicie de novo.

## Iniciar automaticamente com o Windows (opcional)
Crie uma tarefa no **Agendador de Tarefas** com o gatilho "Ao iniciar o computador",
rodando o `iniciar-servidor.bat`. Ou coloque um atalho dele em `shell:startup`.

## Limitação
Se duas pessoas editarem ao mesmo tempo, vale a última gravação. A versão anterior fica no backup.

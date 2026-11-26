# Acompanhamento PPAP

Painel web para acompanhar os marcos de desenvolvimento e aprovação PPAP de cada peça
(Tec Review, Kickoff, checklists das fases 1 a 4, submissão e aprovação PPAP), separado por cliente e por líder.

Todos os usuários acessam o mesmo endereço na rede e veem os **mesmos dados**, que ficam gravados no servidor.

## Como funciona

```
Navegadores ──► servidor.py (Python, porta 8080) ──► dados/dados.json
                    │                                  └─ dados/backup/ (cópia a cada gravação)
                    └─ entrega a página Acompanhamento PPAP.html
```

- **`Acompanhamento PPAP.html`**: a página. Lê os dados em `GET /api/dados` e grava em `PUT /api/dados`.
- **`servidor.py`**: servidor HTTP. Usa só a biblioteca padrão do Python, então não precisa instalar nada.
- **`iniciar-servidor.bat`**: inicia o servidor com dois cliques.
- **`dados-iniciais.js`** *(não versionado)*: lista inicial de projetos, usada só enquanto o servidor ainda não tem dados.

## Requisitos

- Windows com **Python 3.8+** no PATH
- Porta **8080/TCP** liberada no firewall da rede interna

## Instalação no servidor

```powershell
git clone https://github.com/rodrigofaxina26-lang/PPAP.git C:\PPAP
cd C:\PPAP
.\iniciar-servidor.bat
```

Acesse `http://NOME-DO-SERVIDOR:8080`. Para usar outra porta, rode `python servidor.py 9000`.

O passo a passo completo (firewall, primeira carga dos dados, início automático e restauração de backup)
está em [COMO-INSTALAR.md](COMO-INSTALAR.md).

## Atualizar

```powershell
git -C C:\PPAP pull
```

Depois reinicie o servidor. A pasta `dados/` não é afetada.

## Desenvolvimento

1. Edite `Acompanhamento PPAP.html` e teste localmente com `python servidor.py`, acessando `http://localhost:8080`.
2. Faça commit e push.
3. No servidor, rode `git pull`.

## Segurança dos dados

Dados reais (clientes, códigos de peças, responsáveis) **nunca** vão para o repositório.
O `.gitignore` exclui `dados/`, `dados-iniciais.js`, backups e `.zip`.

O sistema não tem login: use-o apenas na rede interna e não exponha a porta à internet.

## Limitações

- Se duas pessoas salvarem ao mesmo tempo, vale a última gravação. A versão anterior fica em `dados/backup/`, que guarda as 200 últimas.

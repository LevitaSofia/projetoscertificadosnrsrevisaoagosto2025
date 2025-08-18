# DOCUMENTAÇÃO DO SISTEMA - NRSCERTIFICADOS

Este documento descreve o funcionamento do sistema, componentes principais, rotas, modelos, fluxos e instruções de uso.

Gerado em 18/08/2025.

## Visão Geral

- `app.py`: aplicação Flask principal (rotas, modelos, lógica de geração de certificados, importação, vídeos e autenticação).
- `requirements.txt`: dependências do projeto.
- `templates/`: templates Jinja2 usados para renderizar as páginas.
- `static/`: arquivos estáticos (vídeos, imagens, uploads temporários, css, js).
- `modelos_nr/`: pasta esperada com arquivos `.pptx` que servem como modelos de certificado.
- `certificados.db`: banco SQLite (gerado em execução).

## Modelos de dados (resumo)

- `Funcionario`: usuários/funcionários com campos como `nome`, `cpf`, `senha_hash`, `funcao`, `admin`, etc.
- `CertificadoGerado`: registro dos certificados gerados.
- `ModeloNR`: mapeia `tipo_nr` para arquivos pptx de modelo.
- `Cargo`, `Treinamento`, `ProgressoTreinamento`, `Avaliacao` e entidades relacionadas: gerenciam treinamentos e avaliações.

## Rotas e comportamento principal

- `/` - Página inicial
- `/funcionarios` - Lista de funcionários
- `/cadastrar_funcionario` - Cadastro (validação de CPF)
- `/editar_funcionario/<id>` - Editar
- `/excluir_funcionario/<id>` - Excluir (verifica certificados existentes)
- `/gerar_unitario` e `/processar_certificado_unitario` - Geração unitária de certificado a partir de PPTX
- `/gerar_lote` e `/processar_certificados_lote` - Geração em lote
- `/configuracoes` e endpoints relacionados - Gerenciamento de modelos e cargos
- `/treinamentos/*` - Gestão e reprodução de treinamentos em vídeo
- `/admin/upload_funcionarios` - Upload de CSV com backup antes do processamento
- `/importar_funcionarios` - Importação programática com backup e transação
- `/video/<filename>` - Servir vídeo com suporte a Range requests
- `/debug/videos` - Endpoint debug que lista vídeos e treinamentos
- Autenticação: `/login`, `/logout`, `/alterar-senha`, `/perfil`, `/admin/criar-usuario`, `/admin/reset-senha/<id>`

## Fluxo de geração de certificados (detalhado)

1. Seleção do funcionário e dados na interface.
2. `processar_certificado_unitario` chama `gerar_certificado`.
3. `gerar_certificado` carrega o `ModeloNR` correspondente.
4. Substitui chaves do tipo `{{NOME}}`, `{{CPF}}`, `{{DATA}}` usando `python-pptx`.
5. Salva um PPTX temporário em `certificados/<funcionario>/...`.
6. Tenta converter para PDF usando COM (`comtypes`) ou `win32com` ou PowerShell. Em caso de falha mantém o PPTX.
7. Registra `CertificadoGerado` no banco.

Observação: a conversão COM requer PowerPoint no servidor Windows.

## Importação CSV e backup

- Antes de processar uploads ou importações em lote, o código cria um backup de `certificados.db` em `backups/`.
- A operação de importação é feita em transação; em caso de erro, a sessão é revertida e o arquivo de backup é restaurado.

## Dependências e ambiente

- Python 3.11+ recomendado
- Instalar com: `pip install -r requirements.txt`
- Para conversão de PPTX para PDF via COM: Windows + PowerPoint

## Tarefas recomendadas e próximos passos

- Substituir `funcionario_id = 1` temporário por `current_user.id` nas rotas de progresso e avaliações.
- Adicionar logs estruturados e rotação de logs.
- Testes unitários para `gerar_certificado`, validação de CPF e importação CSV.
- Considerar geração via HTML+WeasyPrint para reduzir dependência do PowerPoint.

---

Arquivo criado automaticamente pela ferramenta de documentação.

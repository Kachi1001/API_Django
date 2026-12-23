# API Django

API REST de um sistema interno para uma empresa de engenharia, feita entre 2024 e 2025. As telas ficam no [Site Django](https://github.com/Kachi1001/Site_Django).

> **Projeto encerrado.** Não está mais em uso e fica aqui como registro da minha evolução. O histórico foi reescrito para retirar configurações e arquivos internos.

## Como foi feito

- **Django REST Framework** com login por JWT e filtros.
- **Um banco PostgreSQL por módulo**, escolhido por um roteador próprio (`Site_django/routers.py`).
- **Planilhas** com openpyxl e pandas.
- **Avisos por WhatsApp**, enviados em segundo plano.

Os módulos cobrem almoxarifado, currículos, departamento pessoal, lançamentos de obra, reservas, financeiro e TI.

## Configuração

Copie `.env.example` para `.env`, preencha os valores e instale o `requirements.txt`. O sistema dependia de bancos internos que não acompanham o repositório, então ele serve para leitura do código, não como demonstração pronta.

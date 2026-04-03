from __future__ import annotations


def build_categorize_prompt(description: str) -> str:
    """
    Retorna o prompt que envia SOMENTE a descrição para a IA.
    O modelo deve devolver apenas o nome da categoria (uma linha).
    """

    return f""" Continuar o desenvolvimento do sistema dentro da pasta ProjetoFinanceiro,
mantendo a mesma arquitetura baseada no ProjetoExemplo.
Adicionar funcionalidade de categorização de despesas usando IA (Gemini).
A categorização deve usar o campo Descrição para extrair informações.
A IA deve classificar automaticamente a despesa.
Categorias sugeridas (apenas como referência, não limitadas a estas):
•	Alimentação
•	Transporte
•	Moradia
•	Lazer
•	Saúde
•	Assinaturas
•	Receita
Se a informação for insuficiente ou ambígua:
•	Marcar como "não identificado"
•	Permitir que o usuário escolha ou digite manualmente a categoria posteriormente
A função deve:
1.	Ler o Google Sheets
2.	Encontrar linhas onde a coluna Categoria está vazia
3.	Enviar a Descrição para a API Gemini
4.	Receber a categoria gerada pela IA (retornar apenas o nome da categoria)
5.	Atualizar a coluna Categoria no Google Sheets
Criar uma rota no Flask:
POST /categorizar
Quando essa rota for chamada, o sistema deve categorizar todas as linhas sem categoria.
Seguir boas práticas de desenvolvimento backend:
•	Separar as rotas da API da lógica de negócio
•	Criar módulos de serviços para regras de negócio
•	Isolar a integração com a IA (Gemini) em um módulo específico
•	Criar um módulo específico para integração com Google Sheets
•	Centralizar validação de dados de entrada
•	Manter a lógica da aplicação modularizada
•	Evitar colocar toda a lógica em um único arquivo
•	Organizar o backend em pastas como routes, services, utils e config



Descrição:
{description}
"""
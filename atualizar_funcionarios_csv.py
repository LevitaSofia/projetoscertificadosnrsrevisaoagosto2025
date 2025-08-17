import csv
import re
from datetime import datetime


def limpar_cpf(cpf):
    """Remove formatação do CPF mantendo apenas números"""
    return ''.join(filter(str.isdigit, str(cpf)))


def converter_data(data_str):
    if not data_str or data_str.strip() == '' or data_str.strip() == '-':
        return None
    for fmt in ('%d/%m/%Y', '%d/%m/%y', '%Y-%m-%d'):
        try:
            return datetime.strptime(data_str.strip(), fmt).date()
        except Exception:
            continue
    return None


def atualizar_funcionarios_csv(caminho_csv, app, db, Funcionario, validar_cpf):
    with open(caminho_csv, encoding='utf-8') as f:
        linhas = list(csv.reader(f))
        # Encontrar a linha de cabeçalho correta
        header_idx = None
        for i, linha in enumerate(linhas):
            if 'NOME DOS COLABORADORES' in linha:
                header_idx = i
                break
        if header_idx is None:
            print('Cabeçalho correto não encontrado!')
            return
        header = linhas[header_idx]
        print('Cabeçalho usado:', header)
        # Processar dados a partir da próxima linha
        dados = linhas[header_idx+1:]
        print('Primeiras 3 linhas de dados:')
        for i, linha in enumerate(dados[:3]):
            print(linha)
        with app.app_context():
            atualizados = 0
            novos = 0
            for linha in dados:
                row = dict(zip(header, linha))
                cpf = limpar_cpf(row.get('CPF', ''))
                nome = row.get('NOME DOS COLABORADORES', '').strip()
                if not cpf or not nome or not validar_cpf(cpf):
                    continue
                funcionario = Funcionario.query.filter_by(cpf=cpf).first()
                # Atualiza todos os campos, inclusive apagando se vier vazio

                def campo(row, chave):
                    valor = row.get(chave, '').strip()
                    return valor if valor != '' and valor != '-' else None
                if funcionario:
                    funcionario.nome = nome
                    funcionario.data_nascimento = converter_data(
                        row.get('DATA DE NASCIMENTO', ''))
                    funcionario.funcao = campo(row, 'FUNÇÃO')
                    funcionario.data_admissao = converter_data(
                        row.get('DATA DE ADMISSÃO', ''))
                    funcionario.termino_contrato = converter_data(row.get(
                        'TÉRMINO  DO CONTRATO DE TRABALHO', '')) if hasattr(funcionario, 'termino_contrato') else None
                    funcionario.ficha_registro = campo(
                        row, 'FICHA DE REGISTRO - ASSSINADA E COM FOTO') if hasattr(funcionario, 'ficha_registro') else None
                    funcionario.esocial = campo(row, 'ESOCIAL') if hasattr(
                        funcionario, 'esocial') else None
                    funcionario.contrato_trabalho = campo(
                        row, 'CONTRATO DE TRABALHO E/OU EXPERIÊNCIA') if hasattr(funcionario, 'contrato_trabalho') else None
                    funcionario.aso = campo(
                        row, 'ASO - VAL: 1 ANO') if hasattr(funcionario, 'aso') else None
                    funcionario.ficha_epi = campo(
                        row, 'FICHA DE EPI - VAL: MENSAL') if hasattr(funcionario, 'ficha_epi') else None
                    funcionario.carteira_trabalho = campo(row, 'CARTEIRA DE TRABALHO') if hasattr(
                        funcionario, 'carteira_trabalho') else None
                    funcionario.nr06 = campo(
                        row, 'NR06 - VAL: 1 ANO') if hasattr(funcionario, 'nr06') else None
                    funcionario.nr12 = campo(
                        row, 'NR12 - VAL: 1 ANO') if hasattr(funcionario, 'nr12') else None
                    funcionario.nr18 = campo(
                        row, 'NR18 - VAL: 1 ANO') if hasattr(funcionario, 'nr18') else None
                    funcionario.nr35 = campo(
                        row, 'NR35 - VAL: 2 ANOS') if hasattr(funcionario, 'nr35') else None
                    db.session.commit()
                    atualizados += 1
                else:
                    novo_func = Funcionario(
                        nome=nome,
                        cpf=cpf,
                        data_nascimento=converter_data(
                            row.get('DATA DE NASCIMENTO', '')),
                        funcao=campo(row, 'FUNÇÃO'),
                        data_admissao=converter_data(
                            row.get('DATA DE ADMISSÃO', '')),
                        termino_contrato=converter_data(row.get(
                            'TÉRMINO  DO CONTRATO DE TRABALHO', '')) if 'termino_contrato' in Funcionario.__table__.columns else None,
                        ficha_registro=campo(
                            row, 'FICHA DE REGISTRO - ASSSINADA E COM FOTO') if 'ficha_registro' in Funcionario.__table__.columns else None,
                        esocial=campo(
                            row, 'ESOCIAL') if 'esocial' in Funcionario.__table__.columns else None,
                        contrato_trabalho=campo(
                            row, 'CONTRATO DE TRABALHO E/OU EXPERIÊNCIA') if 'contrato_trabalho' in Funcionario.__table__.columns else None,
                        aso=campo(
                            row, 'ASO - VAL: 1 ANO') if 'aso' in Funcionario.__table__.columns else None,
                        ficha_epi=campo(
                            row, 'FICHA DE EPI - VAL: MENSAL') if 'ficha_epi' in Funcionario.__table__.columns else None,
                        carteira_trabalho=campo(
                            row, 'CARTEIRA DE TRABALHO') if 'carteira_trabalho' in Funcionario.__table__.columns else None,
                        nr06=campo(
                            row, 'NR06 - VAL: 1 ANO') if 'nr06' in Funcionario.__table__.columns else None,
                        nr12=campo(
                            row, 'NR12 - VAL: 1 ANO') if 'nr12' in Funcionario.__table__.columns else None,
                        nr18=campo(
                            row, 'NR18 - VAL: 1 ANO') if 'nr18' in Funcionario.__table__.columns else None,
                        nr35=campo(
                            row, 'NR35 - VAL: 2 ANOS') if 'nr35' in Funcionario.__table__.columns else None
                    )
                    db.session.add(novo_func)
                    db.session.commit()
                    novos += 1
            print(f"Funcionários atualizados: {atualizados}")
            print(f"Funcionários novos: {novos}")


if __name__ == "__main__":
    caminho = "c:/Users/tatia/Desktop/CONTROLE DE FUNCIONÁRIOS - CONTROLE DE FUNCIONÁRIOS.csv"
    atualizar_funcionarios_csv(caminho)

from app import app, criar_tabelas
with app.app_context():
    criar_tabelas()
    print('Modelos NR seedados (criar_tabelas executado).')

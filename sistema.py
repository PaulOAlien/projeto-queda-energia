import os
import json
from datetime import datetime

def carregar_usuarios():
    with open('usuario.json', 'r', encoding='utf-8') as arquivo:
        return json.load(arquivo)

def carregar_eventos():
    with open('evento.json', 'r', encoding='utf-8') as arquivo:
        return json.load(arquivo)

def filtrar_por_bairro(usuarios, bairro):
    return [usuario for usuario in usuarios if usuario["bairro"].lower() == bairro.lower()]

def registro_log(texto):
    os.makedirs('logs', exist_ok=True)
    with open('logs/eventos.log', 'a', encoding='utf-8') as log:
        log.write(texto + '\n')
        
def notificar_usuarios():
    usuario = carregar_usuarios()
    eventos = carregar_eventos()
    
    afetados = filtrar_por_bairro(usuario, eventos[0]["bairro_afetado"])
    
    for usuario in afetados:
        mensagem = (f"Olá {usuario['nome']}, informamos que haverá uma interrupção de energia em "
                    f"seu bairro ({usuario['bairro']}) devido ao seguinte motivo: "
                    f"{eventos[0]['descricao']}.")
        print(f"Enviando SMS para {usuario['telefone']}: {mensagem}")
        registro_log(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Notificação enviada para {usuario['nome']} ({usuario['telefone']}): {mensagem}")

if __name__ == "__main__":
    notificar_usuarios()